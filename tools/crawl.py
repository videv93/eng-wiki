"""Tải toàn văn bài blog vào raw/ (chạy trên máy/cluster có internet).

    pip install trafilatura openpyxl
    python tools/crawl.py engineering_blog_timeline.xlsx --sheet "Bài chọn lọc"
    python tools/crawl.py engineering_blog_timeline.xlsx --sheet "Roadmap đọc" --limit 200

- Bài đã có trong tools/mapping.json giữ slug cũ, bài mới thì slug = cong-ty-nam-tieu-de.
- Bài tải lỗi hoặc dính paywall thì thử lại qua bản lưu trên archive.org; bản rác (banner, Cloudflare,
  quá ngắn) bị loại và KHÔNG ghi đè file cũ — chỉ ghi vào crawl_errors.tsv.
- Site chặn bot (Medium, uber.com, blog.twitter.com): lấy thủ công qua trình duyệt rồi lưu vào raw/.
- Tải lại vài bài: --only slug1,slug2 --force
- Giới hạn 1 request/giây cho mỗi domain. Lỗi ghi vào tools/crawl_errors.tsv.
"""
import argparse, json, pathlib, re, time, unicodedata, collections, urllib.parse
import openpyxl, trafilatura

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"; RAW.mkdir(exist_ok=True)
mp = ROOT / "tools/mapping.json"

def slugify(*parts):
    s = "-".join(str(p) for p in parts if p)
    s = unicodedata.normalize("NFKD", s.replace("đ", "d").replace("Đ", "D")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:80]

JUNK = ("Wayback Machine", "Loading...", "Just a moment", "Enable JavaScript", "Access Denied")

def ok(text, min_len=1500):
    """Loại trang rác: banner archive.org, Cloudflare, bài bị cắt quá ngắn."""
    return bool(text) and len(text) >= min_len and not any(j in text[:400] for j in JUNK)

def extract(html):
    if not html: return None
    return trafilatura.extract(html, output_format="markdown", include_links=True, favor_recall=True)

# Domain cũ / bị redirect hỏng → URL hiện tại (kiểm tra 2026-10)
REWRITE = [
    ("https://www.uber.com/blog/", "https://www.uber.com/us/en/blog/"),  # redirect theo geo-IP ra 404
    ("https://eng.uber.com/", "https://www.uber.com/us/en/blog/"),
    ("https://blog.twitter.com/", "https://blog.x.com/"),                 # chặn bot, cần trình duyệt
    ("https://instagram-engineering.com/", "https://medium.com/instagram-engineering/"),  # Medium chặn bot
    ("https://medium.com/netflix-techblog/", "https://netflixtechblog.com/"),
]

def rewrite(url):
    for old, new in REWRITE:
        if url.startswith(old): return new + url[len(old):]
    return url

def fetch(url, min_len):
    """Thử bản gốc rồi bản archive (id_ = HTML gốc, không có toolbar); giữ bản dài nhất hợp lệ."""
    cands = []
    for u in dict.fromkeys((rewrite(url), url, f"https://web.archive.org/web/2023id_/{url}")):
        t = extract(trafilatura.fetch_url(u))
        if ok(t, min_len): cands.append(t)
        if cands and len(cands[0]) >= 4000: break  # bản gốc đủ tốt, khỏi gọi archive
    return max(cands, key=len) if cands else None

ap = argparse.ArgumentParser()
ap.add_argument("xlsx"); ap.add_argument("--sheet", default="Bài chọn lọc"); ap.add_argument("--limit", type=int)
ap.add_argument("--only", help="danh sách slug, cách nhau dấu phẩy")
ap.add_argument("--force", action="store_true", help="tải lại cả bài đã có fulltext")
ap.add_argument("--min-len", type=int, default=1500)
ap.add_argument("--mapped", action="store_true", help="chỉ tải bài có slug trong mapping.json")
a = ap.parse_args()

ws = openpyxl.load_workbook(a.xlsx, read_only=True)[a.sheet]
rows = list(ws.iter_rows(values_only=True)); hdr = rows[0]
by_url = {}
if mp.exists():
    sel = json.load(open(ROOT / "selected.json")) if (ROOT / "selected.json").exists() else []
    slugs = json.load(open(mp))["slug"]
    by_url = {d["Link"]: slugs[str(d["STT"])] for d in sel}
    by_url.update(json.load(open(mp)).get("url_slug", {}))  # slug ngắn chọn tay cho bài mới

last = collections.defaultdict(float); n = 0
errs = open(ROOT / "tools/crawl_errors.tsv", "a")
for r in rows[1:]:
    d = dict(zip(hdr, r)); url = d.get("Link")
    if not url: continue
    title = d.get("Tiêu đề bài"); co = d.get("Công ty"); yr = d.get("Năm") or str(d.get("Ngày đăng") or "")[:4]
    if a.mapped and url not in by_url: continue
    slug = by_url.get(url) or slugify(co, yr, title)
    if a.only and slug not in a.only.split(","): continue
    out = RAW / f"{slug}.md"
    if not a.force and out.exists() and "fulltext: true" in out.read_text(): continue
    host = urllib.parse.urlparse(url).netloc
    time.sleep(max(0, 1 - (time.time() - last[host]))); last[host] = time.time()
    try:
        text = fetch(url, a.min_len)
    except Exception as e:
        text = None; print("ERR", url, e)
    if not text:
        errs.write(f"{url}\t{slug}\n"); continue
    out.write_text(f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\ncompany: {json.dumps(co, ensure_ascii=False)}\n"
                   f"year: {yr}\nurl: {url}\nfulltext: true\n---\n{text}\n")
    n += 1; print("ok", slug)
    if a.limit and n >= a.limit: break
print("done", n)
