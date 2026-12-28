---
type: "source"
company: "Reddit"
year: 2017
year_note: "Ngày 2017-05-24 trong URL gốc trên redditblog.com."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.redditinc.com/blog/view-counting-at-reddit"
tags: "HyperLogLog, Redis, Kafka, Cassandra, Deduplication"
concepts: ["counter-va-aggregation-gan-dung", "stream-processing"]
fulltext: true
---
# Reddit đếm lượt xem: 12 KB thay cho 8 MB mỗi bài (Reddit, 2017)

**[[reddit]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.redditinc.com/blog/view-counting-at-reddit)

> Theo Reddit, 2017. Bài không nêu throughput hay incident.

## Bối cảnh
Reddit muốn hiện số lượt xem của từng bài, gần realtime, mỗi người chỉ tính một lần trong một khoảng ngắn. Đếm đúng tuyệt đối thì phải nhớ ai đã xem. Bài một triệu người xem cần **8 MB** chỉ cho danh sách ID, và mỗi lượt xem mới lại phải tra danh sách đó.

## Thay đổi chính
Yêu cầu chỉ là lệch vài phần trăm, nên Reddit dùng **HyperLogLog**: hơn một triệu ID vẫn chỉ tốn khoảng 12 KB. Bài ít người xem thì các bản HLL thường dùng một cách đếm khác, chính xác hơn, rồi mới chuyển khi tập lớn lên.

Họ chọn HLL có sẵn trong Redis thay vì library Java hay Scala, một phần để đẩy việc tốn CPU và RAM ra server riêng.

## Đường đi của một lượt xem
1. Server thu event gom lại rồi ghi vào Kafka.
2. Consumer **Nazar** áp luật chống gian lận và lượt xem lặp, gắn cờ có tính hay không, rồi ghi lại vào Kafka.
3. Consumer **Abacus** đọc cờ và thêm người xem vào HLL trong Redis.
4. HLL không còn trong Redis thì Abacus nạp lại từ Cassandra trước.
5. Mỗi 10 giây một lần cho mỗi bài, Abacus ghi HLL và con số xuống Cassandra.

## Vì sao tách hai consumer
Luật "lượt này có đáng tính không" nằm riêng một chỗ, phần đếm chỉ đọc cờ. Redis giữ bài đang có người xem; Cassandra giữ phần còn lại.

## Cái giá
Con số hiện ra có thể lệch vài phần trăm so với thật.

## Bài học cho SWE
- Khi đếm người khác nhau thì hỏi sai số chấp nhận được trước (vì vài phần trăm giảm bộ nhớ hàng trăm lần).
- Khi giữ bản đếm trong RAM thì lưu cả cấu trúc đếm, đừng chỉ lưu con số (vì chỉ có số thì không đếm tiếp được).

## Liên quan
- [[counter-va-aggregation-gan-dung]] · [[stream-processing]]
- [[meta-2018-hyperloglog-presto]] (cách HLL hoạt động)
