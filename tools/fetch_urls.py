"""Tải toàn văn cho bài KHÔNG có trong sheet (phần tiếp của series) hoặc khi không muốn chạy crawl.py
(crawl.py --mapped thử lại mọi bài lỗi cũ nên chạy rất lâu, >10 phút).
Thử URL gốc rồi bản Wayback; ghi raw/<slug>.md đúng format của crawl.py và thêm url_slug vào mapping.json.
Input: file JSON [[url, slug, công_ty, năm_hoặc_null, tiêu_đề], ...]
Chạy: .venv/bin/python tools/fetch_urls.py items.json"""
import json, sys, pathlib, trafilatura
ROOT = pathlib.Path(__file__).resolve().parent.parent
mp = ROOT / "tools" / "mapping.json"; m = json.loads(mp.read_text())
for url, slug, co, yr, title in json.load(open(sys.argv[1])):
    t = None
    for u in (url, f"https://web.archive.org/web/2026id_/{url}", f"https://web.archive.org/web/2023id_/{url}"):
        try: t = trafilatura.extract(trafilatura.fetch_url(u), output_format="markdown", include_links=True, favor_recall=True)
        except Exception: t = None
        if t and len(t) >= 2500: break
    m["url_slug"][url] = slug
    if t and len(t) >= 2500:
        (ROOT / "raw" / f"{slug}.md").write_text(f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\ncompany: {json.dumps(co, ensure_ascii=False)}\nyear: {yr or ''}\nurl: {url}\nfulltext: true\n---\n{t}\n")
        print("ok", slug, len(t), u)
    else: print("FAIL", slug)
mp.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n")
