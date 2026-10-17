"""Chèn mốc vào mục "Diễn tiến theo thời gian" của concept, đúng thứ tự năm bắt đầu, và thêm nguồn vào `sources:`.
Input: file JSON dạng [[concept_slug, năm_bắt_đầu, "- **YYYY · Công ty:** ... [[source]]", ["source-slug", ...]], ...]
Chạy: python3 tools/insert_concept_entries.py entries.json
Lưu ý: dấu " trong chuỗi phải escape thành \\" (đã gặp lỗi JSON vì quên).
Nhớ: source tương ứng cũng phải có concept trong frontmatter `concepts:` (xem tools/tag_concept.py)."""
import pathlib, re, sys, json
C = pathlib.Path(__file__).resolve().parent.parent / "wiki" / "concepts"
def ins(fn, year, line, srcs):
    p = C / (fn + ".md"); L = p.read_text().split("\n")
    start = next(k for k, l in enumerate(L) if l.startswith("## Diễn tiến"))
    end = next(k for k, l in enumerate(L) if k > start and l.startswith("## "))
    pos = end
    for k in range(start + 1, end):
        m = re.match(r'^- \*\*~?(\d{4})', L[k])
        if m and int(m.group(1)) > year: pos = k; break
    if pos == end:
        while L[pos - 1].strip() == "": pos -= 1
    L.insert(pos, line); s = "\n".join(L)
    m = re.search(r'^sources: \[(.*)\]', s, re.M); cur = [x.strip() for x in m.group(1).split(",")]
    cur += [x for x in srcs if x not in cur]
    s = s[:m.start()] + "sources: [" + ", ".join(cur) + "]" + s[m.end():]
    p.write_text(s); print("ok", fn, year)
for fn, year, line, srcs in json.load(open(sys.argv[1])): ins(fn, year, line, srcs)
