---
type: "source"
company: "Allegro"
year: 2021
year_note: "Tháng 12/2021 theo URL."
stage: "1. Khởi đầu"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.allegro.tech/2021/12/performance-evaluation-of-timeseries.html"
tags: "MongoDB, Time series collection, Benchmark, Index, Aggregation"
concepts: ["time-series-storage", "chon-database-theo-workload"]
fulltext: true
---
# Đo time series collection của MongoDB 5.0 (Allegro, 2021)

**[[allegro]] · 2021 · 1. Khởi đầu · Độ khó: Dễ** — [bài gốc](https://blog.allegro.tech/2021/12/performance-evaluation-of-timeseries.html)

> Theo Allegro, 2021. Thí nghiệm trên laptop, MongoDB 5.0.3, 10 triệu document hai trường; giới hạn kể ra là của phiên bản này.

## Bối cảnh
Khi chuyển hệ đánh giá người bán sang MongoDB, tác giả mất nhiều công cho một loại query: điểm trung bình trong một khoảng thời gian. MongoDB 5.0 có **time series collection**, tự gom document thành bucket, việc trước đây phải làm tay. Tác giả thử xem nó có đáng không.

## Đo được gì

| | Collection thường | Time series |
|---|---|---|
| Nạp 10 triệu document | 4 phút 39 | 3 phút 30 |
| Tổng dung lượng kèm index | 408 MB | 119 MB |
| 1 triệu lần tìm theo thời điểm | 16,9 giây | 16,0 giây |
| 100.000 lần tính trung bình 6 giờ | 4 phút 33 | 2 phút 21 |

## Vì sao
Phần lớn dung lượng giảm được là nhờ **không có index riêng**: index của collection thường chiếm 233 MB. Dữ liệu được ghi tuần tự theo thời gian nên đọc theo khoảng nhanh hơn; đây là giải thích tác giả cho là khả dĩ.

## Cái giá
- Tìm theo `_id` phải quét cả collection.
- Sắp theo thời gian trên cả collection lỗi vì vượt giới hạn bộ nhớ; index nội bộ không giúp sắp xếp.
- Thêm index để bù thì mất dần lợi thế dung lượng và tốc độ ghi.
- Document không sửa, không xoá được; chỉ có drop hoặc hết hạn tự động.

## Bài học cho SWE
- Khi cân nhắc kho time series thì liệt kê cả query không theo thời gian (vì mỗi index thêm vào lấy lại phần đã tiết kiệm).
- Khi dữ liệu còn phải sửa thì đừng chọn kho chỉ ghi thêm, dù benchmark nhanh hơn (vì giới hạn đó không tinh chỉnh được).

## Liên quan
- [[time-series-storage]] · [[chon-database-theo-workload]]
- [[allegro-2021-data-model-mongodb-size]] (cùng cách đo bằng dữ liệu synthetic)
