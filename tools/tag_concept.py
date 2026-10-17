"""Gắn một concept vào nhiều source: thêm vào `concepts:` của frontmatter và vào mục "## Liên quan".
Mặc định lấy danh sách source từ `sources:` của chính concept.
Chạy: python3 tools/tag_concept.py <concept-slug> [source-slug ...]"""
import re, json, pathlib, sys
W = pathlib.Path(__file__).resolve().parent.parent / "wiki"
C = sys.argv[1]
srcs = sys.argv[2:] or [x.strip() for x in re.search(r'^sources: \[(.*)\]', (W / "concepts" / f"{C}.md").read_text(), re.M).group(1).split(",")]
for sl in srcs:
    p = W / "sources" / f"{sl}.md"; t = p.read_text()
    mm = re.search(r'^concepts: (\[.*\])', t, re.M); cs = json.loads(mm.group(1))
    if C not in cs: cs.append(C)
    t = t[:mm.start()] + "concepts: " + json.dumps(cs, ensure_ascii=False) + t[mm.end():]
    i = t.index("## Liên quan\n") + len("## Liên quan\n")
    if f"[[{C}]]" not in t[i:]:
        lines = t[i:].split("\n"); k = 0
        while k < len(lines) and re.match(r'^- \[\[[a-z0-9-]+\]\]$', lines[k]): k += 1
        lines.insert(k, f"- [[{C}]]"); t = t[:i] + "\n".join(lines)
    p.write_text(t); print("ok", sl)
