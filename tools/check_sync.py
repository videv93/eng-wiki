"""Kiểm tra đồng bộ source↔concept, raw/ có đủ, mọi source có trong timeline company.
Chạy: python3 tools/check_sync.py  (thêm --fix-mapping để ghi concepts của mọi source vào tools/mapping.json)
Cuối cùng chạy thêm tools/check_terms.py (thuật ngữ tiếng Anh bị dịch sang tiếng Việt, xem CLAUDE.md). Backlog đã về 0 nên TERMS_STRICT = True:
vi phạm thuật ngữ làm check_sync thất bại (exit 1, in "CÓ LỖI"). Đặt lại False nếu cần tạm thời chỉ cảnh báo."""
import re, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_terms
TERMS_STRICT = True  # True: vi phạm thuật ngữ làm check_sync trả "CÓ LỖI" (exit 1); False: chỉ cảnh báo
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
_terms_fail = False
import subprocess  # trang company là file sinh: output của build_companies.py phải khớp bản đã commit
_bc = subprocess.run([sys.executable, str(ROOT / "tools" / "build_companies.py"), "--check"], capture_output=True, text=True)
if _bc.returncode:
    ok = False; _terms_fail = True; print(_bc.stdout.strip() or _bc.stderr.strip())
_ts = check_terms.summarize(check_terms.run(check_terms.wiki_files()))
if _ts["violations"]:
    _strict = TERMS_STRICT or "--strict-terms" in sys.argv
    print(("LỖI" if _strict else "CẢNH BÁO") + f" thuật ngữ: {_ts['violations']} chỗ ({_ts['auto_fixable']} tự sửa được, {_ts['manual']} cần đọc) trong {_ts['files']} file; chi tiết: python3 tools/check_terms.py; sửa: --fix")
    if _strict: ok = False; _terms_fail = True
else:
    print("check_terms: sạch (0 vi phạm thuật ngữ)")
print("OK" if ok else "CÓ LỖI", "|", len(src), "sources")
if _terms_fail: sys.exit(1)  # khi có vi phạm thuật ngữ (TERMS_STRICT/--strict-terms) hoặc trang company lệch build_companies; các lỗi khác giữ hành vi cũ (exit 0)
