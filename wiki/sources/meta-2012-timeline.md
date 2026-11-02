---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-01-05 (trong URL); dự án bắt đầu từ hackathon cuối 2010, đội đầy đủ từ đầu 2011. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2012/01/05/web/building-timeline-scaling-up-to-hold-your-life-story/"
tags: "Timeline, Denormalization, MySQL/InnoDB, Multifeed, Aggregator, Flashcache, Query cache, Data migration, Parallel prototyping"
concepts: ["migration-khong-downtime", "cache-va-invalidation", "chon-database-theo-workload"]
fulltext: true
---
# Building Timeline: Scaling up to hold your life story (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2012/01/05/web/building-timeline-scaling-up-to-hold-your-life-story/)

> Số liệu là "theo Facebook", năm 2012.

## Bối cảnh
- Timeline phải quét, gộp và rank hoạt động của nhiều năm, không chỉ vài tuần như profile cũ. Lịch rất gấp, nên ưu tiên giảm rủi ro: chỉ dùng công nghệ nội bộ đã chứng minh (MySQL/InnoDB, Multifeed của News Feed để rank, Thrift, memcached) để dự đoán capacity.
- Dữ liệu cũ normalize cao: nhiều round trip, cache miss thành random IO, và để rank thì phải giữ cả dữ liệu ít giá trị trong cache.

## Thay đổi chính
- **Denormalize:** mỗi row chứa hành động cùng đủ metadata để rank, sắp theo (user, time) trên đĩa; một range query theo primary key là InnoDB stream dữ liệu ra.
- Migration khó vì hàng chục định dạng cũ (một ngôn ngữ riêng cho luật chuyển đổi), dữ liệu cũ trên network storage chậm (hàng trăm server copy ra trong vài tuần) và join lớn (gom vào một tier database toàn flash, có proxy query song song).
- **Aggregator chạy ngay trên mỗi máy database:** không gửi qua network dữ liệu không hiện lên trang; story generator viết bằng C++.
- **Cache:** kết quả query lớn (ví dụ rank cả năm 2010) nhỏ và hầu như không đổi, cache lâu trong memcached; Recent Activity đổi nhiều nên dựa vào row cache, buffer pool InnoDB và Flashcache.
- **Làm song song:** UI, frontend, backend và migration đều chạy trên bản giả lập hoặc mẫu của phần kia, kèm load test giả lập; sáu tháng tới load test 100% backend.

## Vì sao
- Theo Facebook, giữ toàn bộ dữ liệu trong cache để rank là không thực tế; denormalize để vài request IO hiệu quả lấy đủ dữ liệu, tức là đặt dữ liệu theo đúng cách query đọc.

## Bài học cho SWE
- Dự án gấp thì chọn công nghệ quen để giảm rủi ro.
- Đưa tính toán tới chỗ dữ liệu khi kết quả nhỏ hơn đầu vào nhiều.

## Liên quan
- [[migration-khong-downtime]] · [[cache-va-invalidation]] · [[chon-database-theo-workload]]
- [[meta-2010-bigpipe]] · [[meta-2011-project-triforce]]
