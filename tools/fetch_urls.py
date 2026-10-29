"""Tải toàn văn cho bài KHÔNG có trong sheet (phần tiếp của series) hoặc khi không muốn chạy crawl.py
(crawl.py --mapped thử lại mọi bài lỗi cũ nên chạy rất lâu, >10 phút).
Thử URL gốc rồi bản Wayback; ghi raw/<slug>.md đúng format của crawl.py và thêm url_slug vào mapping.json.
Input: file JSON [[url, slug, công_ty, năm_hoặc_null, tiêu_đề], ...]
Chạy: .venv/bin/python tools/fetch_urls.py items.json   (bài gốc ngắn: MIN_CHARS=1500 .venv/bin/python tools/fetch_urls.py items.json)

Hai điểm đã sửa (đợt 56): (1) trafilatura.fetch_url trả None trong một số môi trường, nên có đường lùi bằng curl;
(2) với nhiều trang (nextjs.org) trafilatura (favor_recall) trích nội dung LẶP HAI LẦN, nên extract() đi qua undouble()
rồi mới ghi raw. Khối mã nguồn có thể không nằm trong bản trích; ghi `fulltext_note` vào frontmatter raw khi biết điều đó."""
import json, os, re, sys, pathlib, subprocess, trafilatura
MIN_CHARS = int(os.environ.get("MIN_CHARS", 2500))  # ngưỡng độ dài toàn văn; hạ xuống cho bài gốc ngắn, ví dụ MIN_CHARS=1500
def fetch_html(u):
    h = None
    try: h = trafilatura.fetch_url(u)
    except Exception: h = None
    if not h:
        r = subprocess.run(["curl", "-sSL", "-m", "40", "-A", "Mozilla/5.0", u], capture_output=True)
        h = r.stdout.decode("utf8", "ignore") or None
    return h

def _paras(t): return [p for p in re.split(r"\n\s*\n", t.strip()) if p.strip()]
def _is_plain(p): return len(p) >= 80 and not re.match(r"[#>\-\*\[!|`]", p.lstrip())
def _norm(p): return re.sub(r"\W+", "", p)[:60]

def undouble(t):
    """trafilatura (favor_recall) trên nextjs.org/vercel.com hay trả bài HAI LẦN liền nhau: một bản phẳng (không có
    dấu # của mục), một bản có cấu trúc, và bản nào cũng có thể thiếu vài đoạn. Cách làm: tìm đoạn dài đầu tiên
    xuất hiện lại (đoạn neo, lần đầu ở vị trí i, lần hai ở vị trí j), độ lệch d = j - i chia văn bản thành hai bản
    A = ps[:d], B = ps[d:]; chỉ chấp nhận khi một bản chứa >= 50% đoạn dài của bản kia. Chọn bản có nhiều dòng
    tiêu đề (#) hơn; bằng nhau thì bản SAU (B). Không thấy lặp thì trả nguyên văn.
    Đã kiểm trên 17 bài Vercel (đợt 56): 14 bài trùng khớp raw đã dedupe tay; ba bài (turbopack-dev-stable,
    nextjs-across-platforms, cve-2025-66478) lúc đó được chọn tay bản khác, nội dung tương đương."""
    ps = _paras(t)
    nps = [_norm(p) for p in ps]
    for i, p in enumerate(ps):
        if not _is_plain(p): continue
        j = next((j for j in range(i + 1, len(ps)) if nps[j] == nps[i]), None)
        if j is None: continue
        d = j - i
        A, B = ps[:d], ps[d:]
        na = {_norm(p) for p in A if _is_plain(p)}; nb = {_norm(p) for p in B if _is_plain(p)}
        if not nb or len(B) < 5: continue
        if len(na & nb) / len(nb) >= 0.5 or len(na & nb) / max(1, len(na)) >= 0.5:
            h = lambda L: sum(1 for p in L if p.startswith("#"))
            pick = B if h(B) >= h(A) else A
            return "\n\n".join(pick) + "\n"
        break
    return t

def extract(h):
    t = trafilatura.extract(h, output_format="markdown", include_links=True, favor_recall=True)
    return undouble(t) if t else t

ROOT = pathlib.Path(__file__).resolve().parent.parent
mp = ROOT / "tools" / "mapping.json"; m = json.loads(mp.read_text())
for url, slug, co, yr, title in json.load(open(sys.argv[1])):
    t = None
    for u in (url, f"https://web.archive.org/web/2026id_/{url}", f"https://web.archive.org/web/2023id_/{url}"):
        try: t = extract(fetch_html(u))
        except Exception: t = None
        if t and len(t) >= MIN_CHARS: break
    if t and len(t) >= MIN_CHARS:
        m["url_slug"][url] = slug
        (ROOT / "raw" / f"{slug}.md").write_text(f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\ncompany: {json.dumps(co, ensure_ascii=False)}\nyear: {yr or ''}\nurl: {url}\nfulltext: true\n---\n{t}\n")
        print("ok", slug, len(t), u)
    else: print("FAIL", slug, len(t or ""))
mp.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n")
