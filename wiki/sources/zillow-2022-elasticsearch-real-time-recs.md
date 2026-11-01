---
type: "source"
company: "Zillow"
year: 2022
year_note: "datePublished 2022-08-15 trên trang zillow.com/news/ (bản gốc zillow.com/tech/optimizing-elasticsearch/, Wayback sớm nhất 2022-08-18 nhưng không có nội dung). Blog zillow.com/tech/ đã chuyển sang zillow.com/news/, site chặn crawler (PerimeterX) và Wayback không có bản đọc được; đọc toàn văn qua trình duyệt 2026-10-21."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.zillow.com/news/optimizing-elasticsearch/"
tags: "Real-time recommendations, Elasticsearch candidate generation, Redis cache, user profile service, Hystrix timeouts, query vs fetch phase, doc values vs _source, query cache, bulk indexing, refresh interval"
concepts: ["ha-tang-tim-kiem", "cache-va-invalidation", "batching-va-round-trip"]
fulltext: false
read_via: browser
---
# Optimizing Elasticsearch for Low Latency, Real-Time Recommendations

**[[zillow]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.zillow.com/news/optimizing-elasticsearch/)

## Bối cảnh
- Gợi ý xuất hiện trong kết quả tìm kiếm, module gợi ý ở trang chi tiết nhà, các collection cá nhân hoá. Trước đây phần lớn (ngoài kết quả tìm kiếm) tính **batch**; năm 2022 chuyển phần lớn sang **realtime** để bắt kịp listing mới và sở thích mới nhất.

## Thay đổi chính
- Service **rt-recs** (Java + Python): kiểm cache **Redis** → lấy hồ sơ người dùng (cập nhật gần realtime) → **Elasticsearch** sinh tối đa 100 ứng viên từ khoảng **1,3 triệu listing** với điểm liên quan từ một mô hình tuyến tính theo hồ sơ → service Python chấm điểm, thường trả dưới 10 kết quả → ghi cache. Mỗi bước có **timeout Hystrix**. Sinh ứng viên là phần tốn thời gian nhất và hay timeout.
- Đo bằng `_stats/search`: thời gian chia **40/60 giữa phase query và fetch**, nghĩa là fetch đáng tối ưu.
- Đổi cách lấy trường từ `_source` (đọc cả JSON gốc rồi lọc) sang **doc values** (lưu theo cột, lấy đúng trường cần). A/B 50% rồi rollout: CPU rt-recs **−38,7%**, dropout Elasticsearch **−54,7%**, latency **−11,5% p50, −22,2% p95, −25,6% p99**, giảm phí truyền dữ liệu AWS.
- Cache: không dùng request cache của ES (đã có Redis cho cả response); **query cache** đạt **63% hit** nhờ UI có các khoảng giá/diện tích gợi ý sẵn.
- Ưu tiên latency đọc hơn freshness: cập nhật từ streaming được **rate limit và gom bulk** (kích thước bulk tìm bằng load test); **tăng refresh interval** (mặc định 1 s) để query cache sống lâu hơn, chấp nhận dữ liệu cũ một chút.

## Vì sao
- Elasticsearch được chọn vì cần sắp xếp theo điểm liên quan tuỳ biến cho từng request ([[ha-tang-tim-kiem]]).
- Mỗi lần refresh làm mất query cache, nên đổi freshness lấy hit rate ([[cache-va-invalidation]]); gom ghi thành bulk để bớt áp lực lên cluster phục vụ đọc ([[batching-va-round-trip]]).

## Bài học cho SWE
- Đo thời gian theo từng phase trước khi tối ưu; ở đây phase fetch, không phải query, là chỗ đáng sửa.
- Chỉ lấy đúng trường cần từ store dạng cột thay vì lấy cả document.
- Ghi rõ đánh đổi freshness/latency và tinh chỉnh bằng load test.

## Liên quan
- [[zillow-2018-event-logging-race-condition]] · [[zillow-2025-user-memory]] · [[zillow-2024-next-best-action]]
- [[ha-tang-tim-kiem]] · [[cache-va-invalidation]] · [[batching-va-round-trip]]
