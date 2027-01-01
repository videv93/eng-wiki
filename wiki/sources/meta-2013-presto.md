---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-11-06 (trong URL), lúc open source; Presto bắt đầu mùa thu 2012 và triển khai toàn công ty mùa xuân 2013. Bài ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/11/06/core-infra/presto-interacting-with-petabytes-of-data-at-facebook/"
tags: "Presto, Hive, MapReduce, Interactive query, Pipelined execution, Coordinator, Connector, Data warehouse, 300 PB"
concepts: ["pipeline-du-lieu-va-analytics", "olap-va-query-engine"]
fulltext: true
---
# Presto: interacting with petabytes of data at Facebook (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/11/06/core-infra/presto-interacting-with-petabytes-of-data-at-facebook/)

> Số liệu 2013 và nhận định ghi "theo Facebook".

## Bối cảnh
- Data warehouse hơn **300 PB** nằm trên vài cluster Hadoop/HDFS. Hive và MapReduce tối ưu throughput cho tính toán lớn và bền, nhưng analyst cần query tương tác với latency thấp. Dự án bên ngoài lúc đó chưa đủ trưởng thành.

## Thay đổi chính
- **Query engine mới (từ mùa thu 2012):** ANSI SQL phân tán, coordinator phân tích và lập kế hoạch, scheduler giao việc cho node gần dữ liệu. Khác MapReduce: mỗi stage không ghi kết quả trung gian ra đĩa mà xử lý trong bộ nhớ và **pipeline qua network** giữa các stage, nên nhiều stage chạy cùng lúc, dữ liệu chảy sang stage sau ngay khi có.
- **Java, compile động:** một phần kế hoạch query compile thành bytecode; tránh vấn đề cấp phát và GC bằng cách dùng cẩn thận cấu trúc dữ liệu.
- **Connector:** storage được trừu tượng hoá, một connector chỉ cần cung cấp metadata, vị trí dữ liệu và đường truy cập dữ liệu; ngoài Hive/HDFS còn có HBase, Scribe và hệ tuỳ biến (như backend News Feed).
- **Kết quả theo Facebook (2013):** production đầu 2013, cả công ty dùng từ xuân; một cluster tới 1.000 node; hơn một nghìn người dùng chạy hơn 30.000 query, xử lý khoảng 1 PB mỗi ngày; tốt hơn Hive/MapReduce khoảng 10 lần về CPU và latency với phần lớn query. Hạn chế lúc đó: kích thước bảng join và cardinality bị giới hạn, chưa ghi kết quả ngược vào bảng.

## Vì sao
- Công cụ batch tối ưu throughput không đủ cho phân tích tương tác; thay vì tăng tốc MapReduce, bỏ hẳn mô hình nhiều stage ghi đĩa.

## Bài học cho SWE
- Cùng một kho dữ liệu có thể cần hai engine với mục tiêu khác nhau (throughput batch và latency tương tác); abstraction connector cho phép query nhiều nguồn mà không di chuyển dữ liệu.

## Liên quan
- [[pipeline-du-lieu-va-analytics]]
- [[olap-va-query-engine]]
- [[meta-2013-wormhole-pubsub]] (đẩy dữ liệu giao dịch vào warehouse thời gian thực)
