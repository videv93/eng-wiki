"""Sinh wiki/index.md từ frontmatter + chạy lint wikilink. Chạy lại sau mỗi lần ingest."""
import pathlib, re, sys, collections

W = pathlib.Path(__file__).resolve().parent.parent / "wiki"

def meta(p):
    t = p.read_text()
    m = dict(re.findall(r'^(\w+): "?(.*?)"?$', t.split("---")[1], re.M)) if t.startswith("---") else {}
    h = re.search(r"^# (.+)$", t, re.M)
    m["title"] = h.group(1) if h else p.stem
    return m

pages = {p.stem: p for p in W.rglob("*.md") if p.name not in ("index.md", "log.md")}
out = ["# Index", "", "Mục lục wiki. Đọc file này đầu tiên khi query.", "", "- [[overview]]: lộ trình tổng", ""]
for kind, folder in [("Concepts", "concepts"), ("Deep-dives", "deep-dives"), ("Companies", "companies")]:
    out.append(f"## {kind}")
    for p in sorted((W / folder).glob("*.md")):
        m = meta(p); extra = m.get("years", "")
        if folder == "deep-dives":  # index nằm phía miễn phí: chỉ tiêu đề, không mô tả hay kết luận
            out.append(f"- [[{p.stem}]]: {m['title']} (trả phí)"); continue
        out.append(f"- [[{p.stem}]]: {m['title']}" + (f" ({extra}, {m.get('sources')} nguồn)" if extra else ""))
    out.append("")
out.append("## Sources (theo năm)")
srcs = sorted((W / "sources").glob("*.md"), key=lambda p: (meta(p).get("year", ""), p.stem))
for p in srcs:
    m = meta(p)
    out.append(f"- {m.get('year')} · [[{p.stem}]]: {m['title']}")
(W / "index.md").write_text("\n".join(out) + "\n")

# lint
inbound = collections.Counter(); broken = []
for p in W.rglob("*.md"):
    for l in re.findall(r"\[\[([^\]|#]+)", p.read_text()):
        if l not in pages and l not in ("index", "log"): broken.append((p.relative_to(W), l))
        if p.stem != l: inbound[l] += 1
orphans = [s for s in pages if inbound[s] == 0 and s != "overview"]
print(f"{len(pages)} pages | broken links: {len(broken)} | orphans: {len(orphans)}")
for b in broken: print("  BROKEN", *b)
for o in orphans: print("  ORPHAN", o)
sys.exit(1 if broken else 0)
