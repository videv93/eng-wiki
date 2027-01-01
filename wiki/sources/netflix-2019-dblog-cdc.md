---
type: "source"
company: "Netflix"
year: 2019
year_note: "Ngày trên trang: Dec 17, 2019. Đọc qua trình duyệt (Medium chặn crawler, Wayback chỉ có bản rỗng). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://netflixtechblog.com/dblog-a-generic-change-data-capture-framework-69351fb9099b"
tags: "CDC, change data capture, MySQL binlog, PostgreSQL replication slot, wal2json, dump theo chunk, watermark, Zookeeper, Delta, dual write"
concepts: ["pipeline-du-lieu-va-analytics", "giao-dich-phan-tan", "event-driven-va-message-queue", "cdc-va-lakehouse"]
fulltext: false
read_via: browser
---
# DBLog: A Generic Change-Data-Capture Framework

**[[netflix]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://netflixtechblog.com/dblog-a-generic-change-data-capture-framework-69351fb9099b)

## Bối cảnh
- Nền tảng Delta của Netflix giữ nhiều kho dữ liệu sync: một kho là source of truth (MySQL), các kho khác dẫn xuất (Elasticsearch). CDC thay cho dual write và transaction phân tán.
- Transaction log có thời hạn lưu nên cần thêm **dump** để có toàn bộ trạng thái. Các công cụ open source (Maxwell, SpinalTap, MySQL Streamer của Yelp, Debezium) có ít nhất một hạn chế: dừng xử lý log khi đang dump, không dump theo yêu cầu được, table lock (chặn ghi), hoặc dùng tính năng riêng của một DB.

## Thay đổi chính
- **DBLog** (Java): xử lý log theo thứ tự commit, và dump bất cứ lúc nào qua API (cả DB, một bảng, hoặc một số primary key), để bootstrap kho dẫn xuất mới hoặc sửa dữ liệu hỏng.
- Dump chia **chunk** theo primary key tăng dần (`pk > pk cuối của chunk trước` + limit), **xen kẽ** với event log để event realtime không bị dừng lâu; chỉnh được kích thước chunk và latency giữa các chunk lúc đang chạy; tạm dừng và chạy tiếp từ chunk cuối.
- **Watermark** để chunk không ghi đè lịch sử mới hơn: một bảng một dòng trong namespace riêng. Các bước: tạm dừng xử lý log ngắn → cập nhật watermark thấp → `SELECT` chunk giữ trong bộ nhớ → cập nhật watermark cao → chạy tiếp log; mọi primary key xuất hiện trong log giữa hai watermark bị loại khỏi kết quả chunk; gặp watermark cao thì xuất phần còn lại của chunk trước khi xử lý log tiếp.
- Chỉ yêu cầu DB có change log tuyến tính và "non-stale read"; không khoá bảng. MySQL qua binlog connector, PostgreSQL qua replication slot + wal2json; phần dump dùng chung SQL/JDBC.
- Output cắm được bất kỳ đâu (stream, DB, API). **Active-passive** với leader election bằng lease trên Zookeeper, một instance mỗi AZ.
- Nền của connector MySQL/PostgreSQL trong Delta, chạy production từ 2018 cho ứng dụng studio.

## Vì sao
- Kho dẫn xuất cần cả trạng thái đầy đủ lẫn thay đổi realtime, và cần sửa lại được bất kỳ lúc nào mà không làm dừng luồng realtime hay chặn ghi của DB nguồn.

## Bài học cho SWE
- Ghi một dấu mốc vào chính change log (watermark) để biết `SELECT` chạy ở vị trí nào khi DB không cho biết.
- Dump/backfill nên là thao tác thường ngày chạy theo yêu cầu, không chỉ một lần lúc khởi tạo.
- Tránh table lock và tính năng riêng của một DB để dùng lại được nhiều nơi.

## Liên quan
- [[cdc-va-lakehouse]]
- [[pipeline-du-lieu-va-analytics]] · [[giao-dich-phan-tan]] · [[event-driven-va-message-queue]]
- Nền tảng dữ liệu Netflix về sau: [[netflix-2022-data-mesh-platform]]; CDC sang warehouse: [[clickhouse-2025-cdc-timescale]]
