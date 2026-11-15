---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-04-01 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/04/01/core-infra/linkbench-a-database-benchmark-for-the-social-graph/"
tags: "LinkBench, Benchmark, MySQL, Social graph, Power-law, Edge range scan, Workload trace, Flash"
concepts: ["load-test-va-capacity", "chon-database-theo-workload"]
fulltext: true
---
# LinkBench: A database benchmark for the social graph (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/04/01/core-infra/linkbench-a-database-benchmark-for-the-social-graph/)

> Số liệu là theo Facebook, 2013. Workload này về sau chuyển sang MyRocks: [[meta-2016-myrocks]].

## Bối cảnh
- MySQL lưu social graph: object (node) như người, post, page nối bằng association (cạnh có hướng, có loại).
- NoSQL/NewSQL, flash và CPU nhiều nhân mở ra cơ hội giảm năng lượng và phần cứng; team database tìm thay thế cho MySQL nhưng benchmark chung không chạy hệ thống giống workload production.

## Thay đổi chính
- **LinkBench**, benchmark graph-serving (query và update realtime, không phải phân tích graph), tái tạo data model, cấu trúc graph và tỉ lệ request của MySQL production; open source.
- Tham số rút từ phân tích dữ liệu và trace:
  - Phân phối out-degree theo power-law.
  - MySQL chỉ nhận mọi write và phần nhỏ read miss cache, nhưng read miss vẫn nhiều hơn write.
  - Workload nặng về thao tác cạnh và read, nhất là range scan cạnh ("mọi comment của post, mới nhất trước").
  - Truy cập cũng theo power-law (ít row nóng, nhiều row lạnh); cạnh của node bậc cao được đọc ghi nhiều hơn.
- Driver Java chạy hai phase: load graph hàng loạt, rồi nhiều thread gửi hỗn hợp request và ghi latency, throughput. Cấu hình bằng file; adapter cho backend mới; chạy được tập con loại cạnh (ví dụ tách loại ghi nhiều sang backend khác).

## Vì sao
- Theo bài, chuẩn vàng là đo trên workload thật vì benchmark tổng hợp không tác động lên hệ thống theo cùng cách.
- Chạy thử MySQL 5.1.53 + patch Facebook: 1,2 tỉ node, 4,9 tỉ cạnh, khoảng 1,4 TB InnoDB; 100 thread đạt 11.029 request/giây, median latency vẫn thấp. CPU user khoảng 50%, nên không bị giới hạn bởi compute; MySQL tận dụng được I/O của flash. Throughput dao động lúc warm up: buffer pool đầy dần nhưng dirty page phải flush nhiều hơn.

## Bài học cho SWE
- Khi chọn database cho workload đã chạy production, dựng benchmark từ trace thật (phân phối bậc, tỉ lệ thao tác, độ nóng) thay vì benchmark chung, vì lựa chọn phụ thuộc đúng các tính chất đó.

## Liên quan
- [[load-test-va-capacity]] · [[chon-database-theo-workload]]
- [[meta-2013-tao]] · [[meta-2016-myrocks]] · [[meta-2013-flashcache]]
