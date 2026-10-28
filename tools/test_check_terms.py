"""Self-test cho check_terms.py. Chạy: python3 tools/test_check_terms.py"""
import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_terms as ct

RULES = ct.build_rules(ct.load_glossary())


def hits(text, review=False):
    return [(h["text"], h["term"], h["fix"]) for h in ct.scan_text(text, RULES, review)]


def fixed(text):
    return ct.fix_text(text, RULES)[0]


class TruePositives(unittest.TestCase):
    def test_kiwi_terms(self):
        for bad, term in [("hàng đợi", "queue"), ("độ trễ", "latency"), ("băng thông", "bandwidth"), ("cân bằng tải", "load balancing"),
                          ("bộ nhớ đệm", "cache"), ("thông lượng", "throughput")]:
            self.assertEqual([(bad, term)], [(h[0], h[1]) for h in hits(f"Vấn đề là {bad} của hệ thống.")], bad)

    def test_loose_coupling_variants(self):
        for v in ["liên kết lỏng", "kết nối lỏng", "ghép nối lỏng lẻo", "liên kết chặt chẽ"]:
            self.assertTrue(hits(f"Thiết kế dùng {v} giữa các service."), v)

    def test_case_and_tone_variants(self):
        self.assertEqual("Queue dài làm tăng latency.", fixed("Hàng đợi dài làm tăng độ trễ."))
        self.assertEqual(1, len(hits("cần xoay khóa định kỳ")))  # khóa/khoá cùng một mục
        self.assertEqual(1, len(hits("cần xoay khoá định kỳ")))

    def test_unaccented_whole_line(self):
        self.assertEqual(1, len(hits("Toi muon giam do tre cua he thong nay xuong nua")))

    def test_compound_longest_match(self):
        self.assertEqual("Dùng merge queue thay cho job queue.", fixed("Dùng hàng đợi merge thay cho hàng đợi job."))
        self.assertEqual("đo replication lag", fixed("đo độ trễ replication"))

    def test_gloss_dedupe(self):
        self.assertEqual("giảm latency của API", fixed("giảm độ trễ (latency) của API"))
        self.assertEqual("giảm latency của API", fixed("giảm latency (độ trễ) của API"))

    def test_grammar_default(self):
        self.assertEqual("xếp vào queue rồi retry", fixed("xếp vào hàng đợi rồi thử lại"))


class FalsePositives(unittest.TestCase):
    def test_code_url_links_skipped(self):
        txt = "Dùng `hàng đợi` trong code.\nXem https://example.com/hang-doi-do-tre và [[do-tre-thap]] cùng [x](http://a.b/độ-trễ).\n"
        self.assertEqual([], hits(txt))

    def test_fenced_code_skipped(self):
        self.assertEqual([], hits("```\nhàng đợi độ trễ\n```\nxong\n~~~\nbăng thông\n~~~\n"))

    def test_wikilink_alias_text_is_scanned_but_target_not(self):
        self.assertEqual(["hàng đợi"], [h[0] for h in hits("[[queue-slug|hàng đợi]]")])

    def test_inline_code_does_not_bridge(self):
        self.assertEqual([], hits("thử `destroy` lại"))

    def test_frontmatter_keys_skipped(self):
        fm = "---\nurl: \"https://x/do-tre\"\nconcepts: [\"hang-doi\"]\ntags: \"độ trễ, Kafka\"\n---\nbody\n"
        self.assertEqual(["độ trễ"], [h[0] for h in hits(fm)])

    def test_review_terms_not_violations(self):
        for s in ["máy chủ web", "cơ sở dữ liệu", "bộ nhớ", "tệp cấu hình", "tính nhất quán"]:
            self.assertEqual([], hits(f"Dùng {s} này."), s)
        self.assertTrue(hits("Dùng máy chủ web.", review=True))

    def test_not_inside_other_words(self):
        self.assertEqual([], hits("Công ty Hàng đợi Xanh?"[:0] + "cache trung gian giữa hai tầng"))  # không dấu ≠ 'cache trúng'
        self.assertEqual([], hits("Lãnh đạo ký sau sự cố."))
        self.assertEqual([], hits("không tin cậy được nguồn này"))

    def test_flag_only_not_autofixed(self):
        rules = ct.build_rules([{"term": "agent", "status": "keep_english", "bad_vi": ["?tác nhân"], "note": ""}])
        txt = "Tác nhân gây lỗi chết."
        self.assertEqual([("Tác nhân", "agent", None)], [(h["text"], h["term"], h["fix"]) for h in ct.scan_text(txt, rules)])
        self.assertEqual(txt, ct.fix_text(txt, rules)[0])

    def test_review_phrase_shadows_shorter_fix(self):
        txt = "ghi độ trễ cố ý 75 giây vào RAM"
        self.assertEqual(txt, fixed(txt))  # "độ trễ cố ý" là delay, không phải latency
        self.assertEqual("đo latency ở đây", fixed("đo độ trễ ở đây"))

    def test_ambiguous_phrases_are_review_only(self):
        for s in ["Tác nhân gây lỗi chết.", "SDK nguyên khối", "độ trễ cố ý 75 giây"[:0] + "giao ít nhất một lần"]:
            self.assertEqual([], hits(s), s)


if __name__ == "__main__":
    unittest.main(verbosity=1)
