---
type: "source"
company: "Pinterest"
year: 2018
year_note: "Trang không ghi ngày trong bản đọc được; năm theo bản Wayback sớm nhất (2018-09-15)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/@Pinterest_Engineering/goku-building-a-scalable-and-high-performant-time-series-database-system-a8ff5758a181"
tags: "Time series, Gorilla, OpenTSDB, Inverted index, Sharding"
concepts: ["time-series-storage", "observability-va-monitoring"]
fulltext: true
---
# Goku: Pinterest thay OpenTSDB bằng TSDB in-memory (Pinterest, 2018)

**[[pinterest]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/@Pinterest_Engineering/goku-building-a-scalable-and-high-performant-time-series-database-system-a8ff5758a181)

> Theo Pinterest, 2018.

## Bối cảnh
Hàng nghìn service của Pinterest sinh hàng triệu điểm dữ liệu mỗi giây. OpenTSDB trên HBase chậm dần, hay gặp GC dài và làm sập HBase.

## Thay đổi chính
Goku viết bằng C++, giữ API tương thích OpenTSDB và chứa **24 giờ gần nhất** trong RAM bằng engine Gorilla. Một query chạy như sau:
1. Proxy (node Goku bất kỳ) chọn nhóm shard theo tên metric.
2. Mỗi node trong nhóm tra inverted index để tìm series khớp tag.
3. Node tự đọc và gộp phần của mình.
4. Proxy gộp lần cuối rồi trả kết quả.

**Shard hai lớp:** hash tên metric ra nhóm, rồi hash tên cùng tag ra shard. Dữ liệu trải đều mà mỗi query chỉ chạm một nhóm.

## Vì sao
- OpenTSDB scan để lọc tag; inverted index bỏ phần scan đó.
- OpenTSDB kéo dữ liệu thô về một máy rồi mới gộp, nên network và GC chịu hết. Goku gộp ở nơi chứa dữ liệu.
- Mỗi điểm 20 byte được nén 12 lần.

## Cái giá
Query dài hơn một ngày chưa có; tầng đĩa với downsampling còn là kế hoạch. Hai cluster được ghi song song để dự phòng, nên ghi lỗi một bên là lệch, và chỉ failover được cả cluster. Bài không nêu số latency.

## Bài học cho SWE
- Khi query gộp nhiều series thì đẩy phép gộp xuống node chứa dữ liệu (vì chuyển dữ liệu thô là phần đắt nhất).
- Khi thay một hệ nhiều người dùng thì giữ API cũ (vì chỉ phải đổi phần phía sau).

## Liên quan
- [[time-series-storage]] · [[observability-va-monitoring]]
- [[meta-2017-beringei-time-series]] (engine Gorilla mà Goku dùng)
