"""Kiểm tra đồng bộ source↔concept, raw/ có đủ, mọi source có trong timeline company.
Chạy: python3 tools/check_sync.py  (thêm --fix-mapping để ghi concepts của mọi source vào tools/mapping.json)"""
import re, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "wiki"
src = {p.stem: json.loads(re.search(r'^concepts: (\[.*\])', p.read_text(), re.M).group(1)) for p in (W / "sources").glob("*.md")}
ok = True
for c in (W / "concepts").glob("*.md"):
    listed = {s.strip() for s in re.search(r'^sources: \[(.*)\]', c.read_text(), re.M).group(1).split(",")}
    tagged = {s for s, cs in src.items() if c.stem in cs}
    if listed != tagged: ok = False; print("MISMATCH", c.stem, "thiếu trong concept:", tagged - listed, "thừa:", listed - tagged)
if (ROOT / "raw").is_dir():  # raw/ không nằm trong Git: checkout sạch không có thì bỏ qua bước này
    for s in src:
        if not (ROOT / "raw" / f"{s}.md").exists(): ok = False; print("NO RAW", s)
else:
    print("raw/ không có (checkout sạch, raw/ đã ra khỏi Git): bỏ qua kiểm tra NO RAW")
co = " ".join(p.read_text() for p in (W / "companies").glob("*.md"))
miss = [s for s in src if f"[[{s}]]" not in co]
if miss: ok = False; print("không có trong timeline company:", miss)
if "--fix-mapping" in sys.argv:
    mp = ROOT / "tools" / "mapping.json"; m = json.loads(mp.read_text()); m["concepts"].update(src)
    mp.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n"); print("mapping.json: đã cập nhật concepts")
print("OK" if ok else "CÓ LỖI", "|", len(src), "sources")
