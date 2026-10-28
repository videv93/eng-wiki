#!/usr/bin/env python3
"""Kiểm tra thuật ngữ kỹ thuật bị dịch sang tiếng Việt trong wiki/ (không đụng raw/).

Nguồn sự thật: tools/glossary.yml (term, status, bad_vi, note). Quy tắc: CLAUDE.md, mục "Thuật ngữ kỹ thuật".

  python3 tools/check_terms.py                    # báo cáo từng file/thuật ngữ/dòng + tổng kết (luôn exit 0)
  python3 tools/check_terms.py --strict           # exit 1 nếu còn vi phạm keep_english
  python3 tools/check_terms.py --json             # JSON (violations + summary)
  python3 tools/check_terms.py --files a.md b.md  # chỉ quét các file này
  python3 tools/check_terms.py --summary          # chỉ tổng kết
  python3 tools/check_terms.py --review-report    # thống kê các thuật ngữ status=review (số lần, ví dụ câu)
  python3 tools/check_terms.py --fix [--dry-run]  # tự sửa các mục "x" / "x -> y" (bỏ qua "?x" và review)

Bỏ qua: khối code rào (``` / ~~~), inline code, URL, đích của link markdown và wikilink [[đích|chữ]],
các key frontmatter không phải văn xuôi (url, concepts, sources, ...). So khớp không phân biệt dấu/hoa thường,
theo ranh giới từ (không khớp giữa một từ khác). Chỉ dùng thư viện chuẩn.
"""
import re, sys, json, pathlib, unicodedata, argparse, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
GLOSSARY = pathlib.Path(__file__).resolve().parent / "glossary.yml"
SKIP_FM_KEYS = {"url", "concepts", "sources", "type", "slug", "fulltext", "read_via", "assessed_by", "roadmap", "company", "year", "stage", "difficulty"}


# ---------- glossary (tập con YAML: danh sách mục, "key: value", flow list với chuỗi trong nháy kép) ----------
def _unq(s):
    s = s.strip()
    if len(s) >= 2 and s[0] == '"' and s[-1] == '"':
        return s[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    return s


def _flow(s):
    s = s.strip()
    assert s.startswith("[") and s.endswith("]"), s
    return [m.replace('\\"', '"') for m in re.findall(r'"((?:[^"\\]|\\.)*)"', s[1:-1])]


def load_glossary(path=GLOSSARY):
    entries, cur = [], None
    for raw in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("- "):
            cur = {"bad_vi": [], "note": ""}
            entries.append(cur)
            line = "  " + line[2:]
        k, _, v = line.strip().partition(":")
        v = v.strip()
        cur[k] = _flow(v) if k == "bad_vi" else _unq(v)
    for e in entries:
        assert e.get("term") and e.get("status") in ("keep_english", "review"), e
    return entries


_TONE = {"òa": "oà", "óa": "oá", "ỏa": "oả", "õa": "oã", "ọa": "oạ", "òe": "oè", "óe": "oé", "ỏe": "oẻ", "õe": "oẽ", "ọe": "oẹ",
         "ùy": "uỳ", "úy": "uý", "ủy": "uỷ", "ũy": "uỹ", "ụy": "uỵ"}


def norm(s):
    """NFC + chữ thường + đưa dấu thanh về một kiểu (khoá/khóa, thuỷ/thủy), giữ nguyên độ dài."""
    s = unicodedata.normalize("NFC", s).lower()
    for k, v in _TONE.items():
        if k in s:
            s = s.replace(k, v)
    return s


def fold(s):
    """Bỏ dấu + hạ chữ thường, giữ nguyên độ dài (mỗi ký tự -> 1 ký tự)."""
    out = []
    for ch in unicodedata.normalize("NFC", s):
        if ch in "đĐ":
            out.append("d")
            continue
        out.append(unicodedata.normalize("NFD", ch)[0].lower())
    return "".join(out)


class Rule:
    __slots__ = ("term", "status", "bad", "fix", "pe", "pa", "note")

    def __init__(self, term, status, bad, fix, note):
        self.term, self.status, self.bad, self.fix, self.note = term, status, bad, fix, note
        # pe: khớp đúng dấu (sau norm); pa: khớp không dấu, chỉ chấp nhận nếu văn bản gốc cũng không có dấu
        self.pe = re.compile(r"\s+".join(re.escape(w) for w in norm(bad).split()) + r"(?!\w)")
        self.pa = re.compile(r"\s+".join(re.escape(w) for w in fold(bad).split()) + r"(?![a-z0-9_])")


def build_rules(entries):
    rules, seen = [], set()
    for e in entries:
        for item in e["bad_vi"]:
            fix = e["term"]
            if item.startswith("?"):
                bad, fix = item[1:].strip(), None
            elif "->" in item:
                bad, fix = [x.strip() for x in item.split("->", 1)]
            else:
                bad = item.strip()
            key = (e["term"], norm(bad))
            if key in seen:  # khoá/khóa... cùng một cụm sau chuẩn hoá dấu thanh
                continue
            seen.add(key)
            rules.append(Rule(e["term"], e["status"], bad, fix if e["status"] == "keep_english" else None, e["note"]))
    return rules


# ---------- che phần không được quét ----------
FENCE = re.compile(r"^\s*(```+|~~~+)")
INLINE = re.compile(r"(`+)(.+?)\1")
URL = re.compile(r"https?://[^\s)>\]]+|<https?://[^>]+>")
LINKTARGET = re.compile(r"\]\([^)]*\)")
WIKI = re.compile(r"\[\[([^\]|#]*)([#|]?)")  # che phần đích; giữ phần alias hiển thị
HTMLC = re.compile(r"<!--.*?-->")


def mask_line(line):
    m = list(line)

    def blank(a, b):
        for i in range(a, b):
            m[i] = "\x00"  # không phải khoảng trắng: cụm từ không khớp xuyên qua đoạn bị che

    for rx in (INLINE, URL, LINKTARGET, HTMLC):
        for x in rx.finditer(line):
            blank(*x.span())
    for x in WIKI.finditer(line):
        blank(x.start(1), x.end(1))
    return "".join(m)


def iter_scannable(text):
    """Yield (lineno0, line, masked_line) cho các dòng cần quét."""
    in_fence, fence_ch = False, ""
    lines = text.split("\n")
    fm_end = -1
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                fm_end = i
                break
    for i, line in enumerate(lines):
        if i <= fm_end:
            if i == 0 or i == fm_end:
                continue
            key = line.split(":", 1)[0].strip()
            if key in SKIP_FM_KEYS or line.startswith((" ", "-")):
                continue
            yield i, line, mask_line(line)
            continue
        f = FENCE.match(line)
        if f:
            ch = f.group(1)[0]
            if not in_fence:
                in_fence, fence_ch = True, ch
            elif ch == fence_ch:
                in_fence = False
            continue
        if in_fence:
            continue
        yield i, line, mask_line(line)


WORD = re.compile(r"[a-z0-9_]+")


def _index(rules):
    idx = getattr(_index, "_c", None)
    if idx is None or idx[0] is not rules:
        by = collections.defaultdict(list)
        for r in rules:
            by[WORD.search(fold(r.bad)).group()].append(r)
        for v in by.values():
            v.sort(key=lambda r: -len(r.bad))
        idx = (rules, by)
        _index._c = idx
    return idx[1]


def find_matches(line, masked, rules, include_review=False):
    nt, ft = norm(masked), fold(masked)
    # Khớp không dấu chỉ khi cả dòng không có dấu tiếng Việt (văn bản gõ không dấu), tránh "cache trung gian" ~ "cache trúng"
    ascii_line = len(masked.strip()) >= 25 and nt == ft
    by = _index(rules)
    cands = []
    for w in WORD.finditer(ft):
        rs = by.get(w.group())
        if not rs:
            continue
        best = None
        for r in rs:
            # review-rule vẫn tham gia chọn cụm dài nhất (che cụm ngắn hơn, vd "độ trễ cố ý" che "độ trễ") nhưng không bị báo/sửa
            x = r.pe.match(nt, w.start())
            if not x and ascii_line:
                x = r.pa.match(ft, w.start())
            if x and (best is None or x.end() - x.start() > best[1] - best[0]):
                best = (x.start(), x.end(), r)
        if best:
            cands.append(best)
    chosen, end = [], -1
    for s, e, r in cands:
        if s >= end:
            chosen.append((s, e, r))
            end = e
    return [c for c in chosen if include_review or c[2].status != "review"]


def case_like(orig, repl):
    if orig[:1].isupper() and repl[:1].islower() and not orig.isupper():
        return repl[:1].upper() + repl[1:]
    return repl


def _dedupe_gloss(line, s, e, repl):
    """Sau khi thay bằng `repl`, bỏ chú thích thừa: 'latency (độ trễ)' hoặc 'độ trễ (latency)'. Trả (start,end,newtext) trên line gốc."""
    after = line[e:]
    m = re.match(r"\s*\(\s*([^()]{1,60}?)\s*\)", after)
    if m and fold(m.group(1)) == fold(repl):
        return s, e + m.end(), repl
    before = line[:s]
    m = re.search(r"([^\s(]+(?:[ ][^\s(]+){0,2})\s*\(\s*$", before)
    if m and line[e:e + 1] == ")":
        words = m.group(1).split(" ")
        for n in range(1, len(words) + 1):
            cand = " ".join(words[-n:])
            if fold(cand) == fold(repl):
                return m.end(1) - len(cand), e + 1, cand
    return s, e, repl


def scan_text(text, rules, include_review=False):
    out = []
    for i, line, masked in iter_scannable(text):
        for s, e, r in find_matches(line, masked, rules, include_review):
            out.append({"line": i + 1, "col": s + 1, "text": line[s:e], "term": r.term, "bad": r.bad,
                        "fix": r.fix, "status": r.status, "context": line.strip()})
    return out


def fix_text(text, rules):
    """Trả (text_mới, số_lần_sửa). Chỉ sửa mục có fix và status keep_english."""
    lines = text.split("\n")
    changed = 0
    for i, line, masked in iter_scannable(text):
        if unicodedata.normalize("NFC", line) != line:
            continue  # không đụng dòng không ở dạng NFC
        ms = [x for x in find_matches(line, masked, rules) if x[2].fix]
        if not ms:
            continue
        new, pos = line, 0
        # áp dụng từ phải sang trái để offset còn đúng
        for s, e, r in sorted(ms, key=lambda x: -x[0]):
            repl = case_like(line[s:e], r.fix)
            s2, e2, repl = _dedupe_gloss(new, s, e, repl)
            new = new[:s2] + repl + new[e2:]
            changed += 1
        lines[i] = new
    return "\n".join(lines), changed


def wiki_files():
    return sorted((ROOT / "wiki").rglob("*.md"))


def run(files, include_review=False):
    rules = build_rules(load_glossary())
    res = collections.OrderedDict()
    for f in files:
        f = pathlib.Path(f)
        if "raw" in f.resolve().relative_to(ROOT).parts[:1]:
            continue  # không bao giờ quét raw/
        hits = scan_text(f.read_text(encoding="utf-8"), rules, include_review)
        if hits:
            res[str(f.resolve().relative_to(ROOT))] = hits
    return res


def summarize(res):
    viol = [h for hs in res.values() for h in hs if h["status"] == "keep_english"]
    by_term = collections.Counter(h["term"] for h in viol)
    return {
        "files": len({f for f, hs in res.items() if any(h["status"] == "keep_english" for h in hs)}),
        "violations": len(viol),
        "auto_fixable": sum(1 for h in viol if h["fix"]),
        "manual": sum(1 for h in viol if not h["fix"]),
        "by_term": dict(by_term.most_common()),
    }


def per_file_report(res):
    lines = []
    for f, hs in res.items():
        hs = [h for h in hs if h["status"] == "keep_english"]
        if not hs:
            continue
        lines.append(f"{f}: {len(hs)}")
        grouped = collections.OrderedDict()
        for h in hs:
            grouped.setdefault((h["term"], h["bad"]), []).append(h["line"])
        for (term, bad), ls in grouped.items():
            lines.append(f"  {term} ← «{bad}»: {len(ls)} (dòng {', '.join(map(str, ls))})")
    return lines


def review_report(files):
    entries = load_glossary()
    rules = [r for r in build_rules(entries) if r.status == "review"]
    stat = {}
    for f in files:
        f = pathlib.Path(f)
        for i, line, masked in iter_scannable(f.read_text(encoding="utf-8")):
            nt = norm(masked)
            for r in rules:
                for x in r.pe.finditer(nt):
                    d = stat.setdefault((r.term, r.bad), {"files": set(), "n": 0, "ex": [], "note": r.note})
                    d["files"].add(str(f.resolve().relative_to(ROOT)))
                    d["n"] += 1
                    if len(d["ex"]) < 3 and len(line) < 700 and f.stem not in {e[0] for e in d["ex"]}:
                        a0 = max(0, line.rfind(". ", 0, x.start()) + 1)
                        b0 = line.find(". ", x.end())
                        sent = line[a0: b0 + 1 if b0 != -1 else len(line)].strip(" -*|")
                        if 40 <= len(sent) <= 220 and "[[" not in sent[:3]:
                            d["ex"].append((str(f.stem), sent))
    return stat


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--files", nargs="*")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--review-report", action="store_true")
    ap.add_argument("--fix", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    files = [pathlib.Path(f) for f in a.files] if a.files else wiki_files()
    if a.review_report:
        stat = review_report(files)
        rows = sorted(stat.items(), key=lambda kv: -kv[1]["n"])
        if a.json:
            print(json.dumps([{"term": k[0], "vi": k[1], "occurrences": v["n"], "files": len(v["files"]), "note": v["note"], "examples": v["ex"]} for k, v in rows], ensure_ascii=False, indent=1))
        else:
            print("| term (EN) | tiếng Việt | lần | file | ví dụ |\n|---|---|---|---|---|")
            for (t, vi), v in rows:
                ex = " / ".join(f"[{s}] …{x}…" for s, x in v["ex"])
                print(f"| {t} | {vi} | {v['n']} | {len(v['files'])} | {ex} |")
        return 0
    if a.fix:
        rules = build_rules(load_glossary())
        total = nfiles = 0
        for f in files:
            if "raw" in f.resolve().relative_to(ROOT).parts[:1]:
                continue
            t = f.read_text(encoding="utf-8")
            new, n = fix_text(t, rules)
            if n:
                nfiles += 1
                total += n
                if not a.dry_run:
                    f.write_text(new, encoding="utf-8")
        print(f"{'(dry-run) ' if a.dry_run else ''}đã sửa {total} chỗ trong {nfiles} file")
        return 0
    res = run(files)
    s = summarize(res)
    if a.json:
        print(json.dumps({"summary": s, "files": {f: [h for h in hs if h["status"] == "keep_english"] for f, hs in res.items()}}, ensure_ascii=False, indent=1))
    else:
        if not a.summary:
            print("\n".join(per_file_report(res)))
        print(f"check_terms: {s['violations']} vi phạm ({s['auto_fixable']} tự sửa được, {s['manual']} cần đọc) trong {s['files']} file")
        if s["by_term"]:
            print("  top: " + ", ".join(f"{t}={n}" for t, n in list(s["by_term"].items())[:12]))
    return 1 if (a.strict and s["violations"]) else 0


if __name__ == "__main__":
    sys.exit(main())
