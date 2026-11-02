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

    def test_bare_slug_skipped(self):
        # Slug không dấu trong mapping.json/tên file không phải văn xuôi: "mang" ở cuối slug không bị đọc là "mạng".
        self.assertEqual([], hits('"twitter-2022-do-tac-dong-latency-mang": ['))
        self.assertEqual([], hits('"https://x.com/a": "twitter-2022-do-tac-dong-latency-mang",'))
        self.assertEqual([], hits("xem wiki/sources/twitter-2022-do-tac-dong-latency-mang.md"))
        # Văn xuôi vẫn bị quét: chữ có dấu nối gạch ngang không phải slug; từ không dấu đứng riêng cũng không bị che.
        self.assertEqual(["mạng"], [h[0] for h in hits("lỗi mạng-nội-bộ")])
        self.assertEqual(["độ trễ", "mạng"], [h[0] for h in hits("độ trễ-mạng")])
        self.assertEqual(["do tre"], [h[0] for h in hits("Toi muon giam do tre cua he thong nay, xem twitter-2022-do-tac-dong-latency-mang")])

    def test_inline_code_does_not_bridge(self):
        self.assertEqual([], hits("thử `destroy` lại"))

    def test_frontmatter_keys_skipped(self):
        fm = "---\nurl: \"https://x/do-tre\"\nconcepts: [\"hang-doi\"]\ntags: \"độ trễ, Kafka\"\n---\nbody\n"
        self.assertEqual(["độ trễ"], [h[0] for h in hits(fm)])

    def test_review_terms_not_violations(self):
        for s in ["bộ nhớ", "tệp cấu hình", "tính nhất quán", "thư mục gốc", "đĩa cứng"]:
            self.assertEqual([], hits(f"Dùng {s} này."), s)
        self.assertTrue(hits("Dùng bộ nhớ này.", review=True))

    def test_request_coalescing_is_review_only(self):
        # "gộp request" có thể là coalescing hoặc batching: chỉ báo cho người xem (review), không phải vi phạm, --fix không sửa.
        for s in ["Cloudflare gộp request trùng cho một asset.", "data service gộp request", "gộp các yêu cầu lại"]:
            self.assertEqual([], hits(s), s)
            self.assertEqual(s, fixed(s), s)
        rv = hits("data service gộp request đang bay", review=True)
        self.assertEqual([("gộp request đang bay", "request coalescing")], [(h[0], h[1]) for h in rv])
        self.assertEqual([], hits("dùng request coalescing ở CDN", review=True))

    def test_not_inside_other_words(self):
        self.assertEqual([], hits("Công ty Hàng đợi Xanh?"[:0] + "cache trung gian giữa hai tầng"))  # không dấu ≠ 'cache trúng'
        self.assertEqual([], hits("Lãnh đạo ký sau cuộc họp."))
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


class SevenCommonWords(unittest.TestCase):
    """Vị quyết định 28/10: server/database/incident/cluster/network/sync/lock giữ tiếng Anh, có ngữ cảnh cho từ nhiều nghĩa."""

    def test_unambiguous(self):
        self.assertEqual("Chạy trên server vật lý.", fixed("Chạy trên máy chủ vật lý."))
        self.assertEqual("Một web server và một database server.", fixed("Một máy chủ web và một máy chủ cơ sở dữ liệu."))
        self.assertEqual("Dùng relational database.", fixed("Dùng cơ sở dữ liệu quan hệ."))
        self.assertEqual("Postmortem sau incident lớn.", fixed("Postmortem sau sự cố lớn."))
        self.assertEqual("Incident 18/9: retry storm.", fixed("Sự cố 18/9: retry storm."))
        self.assertEqual("network incident ngắn", fixed("sự cố mạng ngắn"))
        self.assertEqual("Hai cluster Kafka và server cluster.", fixed("Hai cụm Kafka và cụm máy chủ."))

    def test_cluster_false_positives(self):
        for s in ["chèn cụm từ phân biệt vào query", "một cụm danh từ", "shard trọn cụm bảng liên quan"]:
            self.assertEqual([], hits(s), s)
            self.assertTrue(hits(s, review=True), s)  # nhưng hiện trong review-report (mơ hồ)
        self.assertEqual("cluster từ 3 tới 72 node", fixed("cụm từ 3 tới 72 node"))
        self.assertEqual("cluster từ xa", fixed("cụm từ xa"))
        self.assertEqual("bài toán clustering", fixed("bài toán phân cụm"))

    def test_network(self):
        self.assertEqual("Mất network 1.435 giây; network latency cao.", fixed("Mất mạng 1.435 giây; độ trễ mạng cao."))
        self.assertEqual("network call qua private network", fixed("gọi mạng qua mạng riêng"))
        self.assertEqual("Dùng neural network và card network.", fixed("Dùng mạng nơ-ron và mạng thẻ."))
        self.assertEqual("lỗi network khi ghi", fixed("lỗi mạng khi ghi"))

    def test_network_false_positives(self):
        for s in ["Hậu quả là mất mạng sống của nhiều người", "đăng nhập bằng mạng xã hội", "mạng lưới của member", "ba nhà mạng Tier 1", "tính mạng con người"]:
            self.assertEqual([], hits(s), s)
        self.assertTrue(hits("đăng nhập bằng mạng xã hội", review=True))

    def test_sync(self):
        self.assertEqual("Sync metadata giữa hai region.", fixed("Đồng bộ metadata giữa hai region."))
        self.assertEqual("Dùng synchronous replication và synchronous write.", fixed("Dùng replication đồng bộ và ghi đồng bộ."))
        self.assertEqual("sync dữ liệu", fixed("đồng bộ hoá dữ liệu"))

    def test_acronym_is_not_sentence_start(self):
        self.assertEqual("dùng synchronous API ở đây", fixed("dùng API đồng bộ ở đây"))
        self.assertEqual("Synchronous replication ở đây", fixed("Replication đồng bộ ở đây"))

    def test_sync_false_positives(self):
        for s in ["gọi bất đồng bộ qua queue", "hàm không đồng bộ", "jitter phá đồng bộ giữa các client", "đồng hồ đồng bộ lỏng"]:
            self.assertEqual([], hits(s), s)

    def test_lock_true(self):
        self.assertEqual("migration chờ lock sau query dài", fixed("migration chờ khoá sau query dài"))
        self.assertEqual("lấy infrastructure lock", fixed("lấy khoá hạ tầng"))
        self.assertEqual("Giữ row lock và exclusive lock.", fixed("Giữ khoá dòng và khoá độc quyền."))
        self.assertEqual("DDL giữ lock suốt transaction", fixed("DDL giữ khoá suốt transaction"))  # "giữ" chỉ là lock khi cùng dòng có tín hiệu lock (DDL, transaction...)
        self.assertEqual("tranh chấp lock trong BEAM", fixed("tranh chấp khoá trong BEAM"))
        self.assertEqual("lock `ACCESS EXCLUSIVE` trên bảng", fixed("khoá `ACCESS EXCLUSIVE` trên bảng"))

    def test_lock_false_positives_keys_and_course(self):
        for s in ["Chọn khoá shard theo workspace", "khoá chính của bảng", "khoá cache của build", "khoá công khai của thiết bị", "HSM giữ khoá người dùng",
                  "Đăng ký khoá học SRE", "tìm theo từ khoá", "đổi khoá ký định kỳ", "mở khoá tài khoản"]:
            self.assertEqual([], hits(s), s)
        self.assertTrue(hits("khoá chính của bảng", review=True))

    def test_distributed_lock_and_key_rotation_still_phrases(self):
        self.assertEqual("distributed lock", fixed("khoá phân tán"))
        self.assertEqual("key rotation", fixed("xoay khoá"))


class LayersPathsAndCalques(unittest.TestCase):
    """Vị quyết định 28/10 (vòng 2): lớp/tầng X = X layer, đường nóng/găng/đọc/ghi = hot/critical/read/write path và các calque khác."""

    def test_durable_and_serving_layer(self):
        self.assertEqual("Tách durable layer khỏi read serving layer.", fixed("Tách lớp bền khỏi lớp phục vụ đọc."))
        self.assertEqual("durable layer (object storage) và serving layer", fixed("lớp bền (object storage) và tầng phục vụ"))
        self.assertEqual("Durable layer đắt mỗi lần gọi.", fixed("Lớp bền đắt mỗi lần gọi."))
        self.assertEqual("ở durable layer", fixed("ở tầng lưu trữ bền"))

    def test_other_layers(self):
        self.assertEqual("Sharding ở application layer, cache layer và DB layer.", fixed("Sharding ở tầng ứng dụng, tầng cache và tầng DB."))
        self.assertEqual("Một abstraction layer và indirection layer.", fixed("Một lớp trừu tượng và lớp gián tiếp."))
        self.assertEqual("Application layer: routing", fixed("Tầng ứng dụng: routing"))  # đầu câu viết hoa

    def test_ha_tang_is_not_a_layer(self):
        for s in ["hạ tầng phục vụ LLM", "hạ tầng ứng dụng agent", "hạ tầng dữ liệu của Grab", "đặt lên hạ tầng bền sẵn có", "hạ tầng cache dùng chung"]:
            self.assertEqual([], hits(s), s)
            self.assertTrue(hits(s, review=True), s)  # hiện trong review-report (mơ hồ)

    def test_phan_tang_is_tiering_not_layer(self):
        for s in ["phân tầng dữ liệu theo độ nóng", "phân tầng lưu trữ theo giá", "đa tầng cache"]:
            self.assertEqual([], hits(s), s)

    def test_storage_tier_is_left(self):
        for s in ["Tầng lưu trữ rẻ hơn mà vẫn đạt SLA", "chuyển tầng lưu trữ S3 theo độ nóng"]:
            self.assertEqual([], hits(s), s)

    def test_paths(self):
        self.assertEqual("Telemetry không được đè lên hot path.", fixed("Telemetry không được đè lên đường nóng."))
        self.assertEqual("Hot path sạch", fixed("Đường nóng sạch"))
        self.assertEqual("Thu nhỏ critical path của push", fixed("Thu nhỏ đường găng của push"))
        self.assertEqual("Tách write path khỏi read path.", fixed("Tách đường ghi khỏi đường đọc."))
        self.assertEqual("Mimir tách read/write path qua Kafka", fixed("Mimir tách đường đọc/ghi qua Kafka"))
        self.assertEqual("ngoài request path", fixed("ngoài đường request"))
        self.assertEqual("Một slow path quét lại", fixed("Một đường chậm quét lại"))

    def test_path_false_positives(self):
        for s in ["đường dẫn tới file", "đường cong chi phí", "đường lùi về primary", "đường dự phòng cùng nhà cung cấp",
                  "API sẵn có là đường nhanh nhất để có tool", "đường ray cũ", "đường tắt không ai thấy"]:
            self.assertEqual([], hits(s), s)
        self.assertTrue(hits("đường lùi về primary", review=True))
        self.assertEqual("Giữ fast path cho thao tác chỉ đọc", fixed("Giữ đường nhanh cho thao tác chỉ đọc"))

    def test_calques(self):
        self.assertEqual("deploy thành bottleneck; ba bottleneck cùng lúc; gỡ bottleneck", fixed("deploy thành nút cổ chai; ba nút thắt cùng lúc; gỡ điểm nghẽn"))
        self.assertEqual("S3 là source of truth", fixed("S3 là nguồn sự thật"))
        self.assertEqual("shared point of failure và single point of failure", fixed("điểm hỏng chung và điểm hỏng đơn"))
        self.assertEqual("chuỗi cascading failure", fixed("chuỗi lỗi dây chuyền"))
        self.assertEqual("hot row, hot data, cold data, cold cache", fixed("dòng nóng, dữ liệu nóng, dữ liệu lạnh, cache lạnh"))
        self.assertEqual("chạy ở shadow mode, dual read, cutover", fixed("chạy ở chế độ bóng, đọc kép, cắt chuyển"))
        self.assertEqual("sliding window 12 giờ", fixed("cửa sổ trượt 12 giờ"))

    def test_review_only_calques(self):
        for s in ["thêm một điểm hỏng", "mặt phẳng trải nghiệm", "mẫu hình để dễ bảo trì", "khả năng chịu lỗi", "lớp bọc Gin", "tầng giữa", "lớp bảo vệ"]:
            self.assertEqual([], hits(s), s)
            self.assertTrue(hits(s, review=True), s)


class OrphanTerms(unittest.TestCase):
    def test_orphan_true_positives(self):
        self.assertEqual("cùng lắm có orphan record.", fixed("cùng lắm có bản ghi mồ côi."))
        self.assertEqual("để lại orphan record", fixed("để lại bản ghi bị mồ côi"))
        self.assertEqual("xoá orphan file trên S3", fixed("xoá file mồ côi trên S3"))
        self.assertEqual("dọn orphan file", fixed("dọn tệp mồ côi"))
        self.assertEqual("orphan row và orphan object", fixed("dòng mồ côi và object mồ côi"))
        self.assertEqual("0 wikilink hỏng, 0 orphan page", fixed("0 wikilink hỏng, 0 trang mồ côi"))
        self.assertTrue(hits("còn dữ liệu mồ côi"))
        self.assertEqual("còn dữ liệu mồ côi", fixed("còn dữ liệu mồ côi"))  # chỉ flag, không tự sửa

    def test_orphan_false_positives(self):
        for s in ["orphan record và orphan file giữ nguyên", "trẻ mồ côi", "trang chủ mới", "bản ghi mới", "file log", "`delete_orphaned_files`"]:
            self.assertEqual([], hits(s), s)


class ShapeTerms(unittest.TestCase):
    def test_index_shape_true_positives(self):
        self.assertEqual("Plugin AOSC reshape index online", fixed("Plugin AOSC đổi hình index online"))
        self.assertEqual("Shard và index shape là việc của hạ tầng search", fixed("Shard và hình index là việc của hạ tầng search"))
        self.assertEqual("yêu cầu reshape index", fixed("yêu cầu đổi hình dạng index"))
        self.assertEqual("index shape thay đổi", fixed("hình của index thay đổi"))
        self.assertEqual("data shape và schema shape", fixed("hình dữ liệu và hình schema"))

    def test_shape_false_positives(self):
        for s in ["mô hình dữ liệu Cassandra", "đổi mô hình dữ liệu", "mô hình schema", "cấu hình schema registry cho DR", "cấu hình index", "cấu hình dữ liệu", "định hình dữ liệu", "index shape và reshape index", "hình ảnh index", "hình dạng dữ liệu", "đổi hình dạng tải"]:
            self.assertEqual([], hits(s), s)
        self.assertTrue(hits("hình dạng dữ liệu", review=True))
        self.assertTrue(hits("đổi hình dạng tải", review=True))


class FalsePositiveTerms(unittest.TestCase):
    def test_true_positives(self):
        self.assertEqual("bloom filter có false positive nên", fixed("bloom filter có dương tính giả nên"))
        self.assertEqual("chỉnh tỉ lệ false positive của Bloom filter", fixed("chỉnh tỉ lệ dương tính giả của Bloom filter"))
        self.assertEqual("false positive và false negative", fixed("dương tính sai và âm tính giả"))
        self.assertEqual("ít false negative", fixed("ít âm tính sai"))

    def test_false_positives(self):
        for s in ["false positive và false negative giữ nguyên", "ghi lại như một thử nghiệm âm tính", "hệ trung tâm tính tiền", "tâm tính giả vờ"]:
            self.assertEqual([], hits(s), s)


class PositiveRateTerms(unittest.TestCase):
    def test_true_positives(self):
        self.assertEqual("chỉ theo dõi predicted positive rate", fixed("chỉ theo dõi tỉ lệ dự đoán dương tính"))
        self.assertEqual("production chỉ theo dõi positive rate.", fixed("production chỉ theo dõi tỉ lệ dương tính."))
        self.assertEqual("positive rate cao", fixed("tỷ lệ dương tính cao"))

    def test_no_collision_with_false_positive(self):
        self.assertEqual("chỉnh tỉ lệ false positive của Bloom filter", fixed("chỉnh tỉ lệ dương tính giả của Bloom filter"))
        self.assertEqual("tỷ lệ false positive", fixed("tỷ lệ dương tính sai"))
        for s in ["positive rate và predicted positive rate giữ nguyên", "tỉ lệ false positive", "ghi lại như một thử nghiệm âm tính", "tỉ lệ lỗi"]:
            self.assertEqual([], hits(s), s)


class AuditTerms20261101(unittest.TestCase):
    """Audit toàn wiki 1/11: 52 mục high-confidence + người trực/lịch trực."""

    def test_hot_cold_word_order(self):
        self.assertEqual("xử lý hot key, mỗi hot shard", fixed("xử lý key nóng, mỗi shard nóng"))
        self.assertEqual("với vài key hot nhất", fixed("với vài key nóng nhất"))
        self.assertEqual("lập năng lực theo hottest broker", fixed("lập năng lực theo broker nóng nhất"))
        self.assertEqual("Hot cache key làm bão hoà network card", fixed("Key cache nóng làm bão hoà network card"))
        self.assertEqual("singleflight cho hot cache key hết hạn", fixed("singleflight cho khoá cache nóng hết hạn"))
        self.assertEqual("chuyển shard hot → warm → cold liên tục", fixed("chuyển shard nóng → ấm → lạnh liên tục"))
        self.assertEqual("hot shard khác cold shard", fixed("shard nóng khác shard nguội"))
        self.assertEqual("thì có hot broker, và", fixed("thì broker nóng, và"))
        self.assertEqual("rollout làm cache cold", fixed("rollout làm cache nguội"))
        self.assertEqual("tới khi cache warm lại", fixed("tới khi cache ấm lại"))
        self.assertEqual("Cold cache sau restart", fixed("Cache nguội sau restart"))

    def test_hot_cache_predicate_left_alone(self):
        for s in ["giữ đường chạy ổn định để cache nóng", "hai nhánh công bằng (cache nóng như nhau)"]:
            self.assertEqual([], hits(s), s)

    def test_stateful_guards(self):
        self.assertEqual("dịch vụ stateful", fixed("dịch vụ có trạng thái"))
        self.assertEqual("tách thành phần stateful/stateless", fixed("tách thành phần có/không trạng thái"))
        for s in ["chạy trên một máy không có trạng thái phân tán", "đặt điều khiển ở nơi có trạng thái",
                  "mỗi pha có trạng thái, xử lý và chuyển trạng thái"]:
            self.assertEqual([], hits(s), s)

    def test_deterministic_forms(self):
        self.assertEqual("deterministic simulation chạy code thật", fixed("mô phỏng tất định chạy code thật"))
        self.assertEqual("agent non-deterministic", fixed("agent không tất định"))
        self.assertEqual("Determinism là điều kiện thiết kế", fixed("Tính tất định là điều kiện thiết kế"))
        self.assertEqual("Deterministic replay (xuất file)", fixed("Phát lại tất định (xuất file)"))
        # tiêu đề trang kiem-thu-do-tin-cay giữ nguyên
        self.assertEqual([], hits("Kiểm thử độ tin cậy (chaos, fault injection, mô phỏng tất định)"))

    def test_replay_vs_playback(self):
        self.assertEqual("replay WAL tới thời điểm bất kỳ", fixed("phát lại WAL tới thời điểm bất kỳ"))
        self.assertEqual("không cần replay lưu lượng nạp", fixed("không cần phát lại lưu lượng nạp"))
        for s in ["output kèm mốc thời gian để client phát lại đúng nhịp", "output phát lại theo nhịp", "**Phát lại output:** mỗi lần ghi",
                  "đài phát lại video trận chung kết", "kênh phát lại chương trình tối qua"]:
            self.assertEqual([], hits(s), s)

    def test_dedup_vs_disinfect(self):
        self.assertEqual("dedup ở downstream", fixed("khử trùng ở downstream"))
        self.assertEqual("id duy nhất để dedup", fixed("id duy nhất để khử trùng lặp"))
        for s in ["khử trùng dụng cụ y tế", "khử trùng tay trước khi vào", "khử trùng nước uống"]:
            self.assertEqual([], hits(s), s)

    def test_freshness_vs_food(self):
        self.assertEqual("đổi freshness lấy hit rate", fixed("đổi độ tươi lấy tỉ lệ hit"))
        for s in ["độ tươi của rau trong kho", "kiểm độ tươi thực phẩm", "độ tươi trái cây"]:
            self.assertEqual([], hits(s), s)

    def test_verb_phrasings(self):
        self.assertEqual("mỗi service một queue để có fault isolation", fixed("mỗi service một queue để cô lập lỗi"))
        self.assertEqual("khi leader chết phải chạy leader election", fixed("khi leader chết phải bầu leader mới"))
        self.assertEqual("thêm multithreading; Hadoop", fixed("thêm đa luồng; Hadoop"))
        self.assertEqual("không tạo circular dependency", fixed("không phụ thuộc vòng"))
        self.assertEqual("thứ tự serialization giữa giao dịch", fixed("thứ tự tuần tự hoá giữa giao dịch"))
        self.assertEqual("không bị lock-in vào nhà cung cấp", fixed("không phụ thuộc nhà cung cấp"))
        self.assertEqual("báo tác động statistically significant", fixed("báo tác động có ý nghĩa thống kê"))
        self.assertEqual("positive feedback loop sau failover", fixed("vòng phản hồi dương sau failover"))
        self.assertEqual("blocklist/allowlist", fixed("danh sách đen/trắng"))

    def test_serializability_not_eaten(self):
        self.assertEqual("đảm bảo serializability", fixed("đảm bảo khả năng tuần tự hoá"))

    def test_on_call(self):
        self.assertEqual("gọi thẳng on-call engineer payments", fixed("gọi thẳng người trực payments"))
        self.assertEqual("On-call engineer làm ngay", fixed("Người trực làm ngay"))
        self.assertEqual("gộp nhiều team vào một lịch on-call chung", fixed("gộp nhiều team vào một lịch trực chung"))
        self.assertEqual("Lịch on-call tự động", fixed("Lịch trực tự động"))
        # "trực" đơn lẻ không tự sửa
        for s in ["trực theo tuần, ngoài giờ chỉ ticket", "manager trực gửi nhận xét"]:
            self.assertEqual([], hits(s), s)


class OpenSourceTerms(unittest.TestCase):
    """Vị duyệt 1/11: mở mã / mở mã nguồn / mã nguồn mở -> open source."""

    def test_verb(self):
        self.assertEqual("open source CloudWeGo", fixed("mở mã nguồn CloudWeGo"))
        self.assertEqual("codemod được open source.", fixed("codemod được mở mã nguồn."))
        self.assertEqual("tách lõi để open source mà vẫn dùng", fixed("tách lõi để mở mã mà vẫn dùng"))
        self.assertEqual("Open source thành Cloud Inquisitor", fixed("Mở mã thành Cloud Inquisitor"))

    def test_adjective_and_noun(self):
        self.assertEqual("hội tụ về Dubbo3 open source", fixed("hội tụ về Dubbo3 mã nguồn mở"))
        self.assertEqual("tự host phần mềm open source", fixed("tự host phần mềm mã nguồn mở"))
        self.assertEqual("tổng kết một năm open source Kitex", fixed("tổng kết một năm mở mã Kitex"))

    def test_encryption_and_unlock_not_matched(self):
        for s in ["mở mã hoá đầu cuối cho chat", "bật mở mã hóa ổ đĩa", "mo ma hoa du lieu", "quét để mở mã QR", "nhập mở mã khoá cửa",
                  "giải mã và mã hoá", "mã nguồn đóng"]:
            self.assertEqual([], hits(s), s)

    def test_unaccented_open_source(self):
        self.assertEqual(1, len(hits("du an ma nguon mo cua cong ty")))


if __name__ == "__main__":
    unittest.main(verbosity=1)
