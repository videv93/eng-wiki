---
type: "source"
company: "Uber"
year: 2024
year_note: "Ngày 29/8/2024 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/pinot-for-low-latency/"
tags: "Apache Pinot, Hive, Spark, Segment, Self-serve"
concepts: ["olap-va-query-engine", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Đưa bảng từ data lake vào Pinot để query dưới một giây (Uber, 2024)

**[[uber]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/pinot-for-low-latency/)

> Số liệu là theo Uber, 2024.

## Bối cảnh
Data lake của Uber hơn 100 PB. Presto hợp với vài chục query mỗi giây, mỗi query vài giây. Nhiều nhu cầu lại cần **p99 dưới một giây** với QPS cao hơn, và muốn tài nguyên riêng để khỏi bị hàng xóm làm chậm.

Pinot làm được, nhưng nó chỉ hiểu **segment**: thêm, thay hoặc xoá từng file đã dựng sẵn. Người dùng thì nghĩ theo bảng và theo ngày.

## Thay đổi chính
Uber dựng một luồng tự phục vụ. Người dùng nhập câu SQL, index muốn có và lịch chạy.

1. Spark hoặc Presto chạy câu SQL trên Hive.
2. Job nạp chia kết quả sao cho **mỗi partition Spark thành đúng một segment**.
3. Job dựng segment, đẩy lên storage chung.
4. Job báo cho controller của Pinot; controller bảo các server tải về.
5. Job xoá các segment thừa.

Hai kiểu bảng được dựng trên đó:

- **Ghi đè:** mỗi lượt thay toàn bộ. Số segment giảm thì phải xoá phần dư, nếu không dữ liệu bị đếm hai lần.
- **Nối theo ngày:** tên segment chứa ngày và số thứ tự, nên chạy lại một ngày là thay đúng segment của ngày đó.

Có thể chia thêm theo một cột. Dữ liệu giống nhau nằm cạnh nhau thì nén tốt hơn, có ca nhỏ đi **4 lần**, và query bỏ qua được nhiều segment.

Tới 2024 có hơn 100 nhu cầu và hơn 500 bảng chạy theo cách này.

## Lấy dữ liệu ra
Mỗi query thường chỉ trả tối đa 10.000 dòng. Muốn xuất cả bảng thì dùng connector Spark, đọc thẳng từ server và stream qua gRPC từng khúc. Đường HTTP thường nạp cả kết quả vào RAM trước khi trả.

## Cái giá
Connector không đẩy phép cộng xuống Pinot, nên chỉ hợp để xuất dữ liệu. Đọc hàng loạt cũng đè tải lên server, vì vậy Uber không bật nó trên cluster dùng chung.

## Bài học cho SWE
- Khi job có thể chạy lại thì đặt tên đầu ra theo ngày và số thứ tự (vì lần sau ghi đè đúng chỗ, không sinh bản trùng).
- Khi một hệ dựng cho query nhỏ bị dùng để xuất dữ liệu thì mở đường riêng có stream (vì gom cả kết quả trong RAM sẽ làm hỏng server).

## Liên quan
- [[olap-va-query-engine]]
- [[pipeline-du-lieu-va-analytics]]
- [[uber-2021-pinot-real-time-ingestion]] · [[uber-2024-dem-chuyen-bang-pinot]] · [[uber-2024-pinot-xoa-upsert]]
