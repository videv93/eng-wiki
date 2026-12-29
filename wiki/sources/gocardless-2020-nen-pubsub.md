---
type: "source"
company: "GoCardless"
year: 2020
year_note: "Đăng lần đầu 2020-12-29 (ghi cuối bài)."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/gocardless-tech/how-we-compress-pub-sub-messages-and-more-saving-a-load-of-money-694b64c3458a"
tags: "Pub/Sub, Elasticsearch, Cloud cost, WAL compression, btrfs"
concepts: ["compression", "chi-phi-ha-tang"]
fulltext: true
---
# GoCardless nén tin Pub/Sub: tính tiền trước, viết code sau (GoCardless, 2020)

**[[gocardless]] · 2020 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://medium.com/gocardless-tech/how-we-compress-pub-sub-messages-and-more-saving-a-load-of-money-694b64c3458a)

> Theo GoCardless, 2020. Số tiền là ước tính theo bảng giá lúc đó.

## Bối cảnh
GoCardless chuyển 10 tỉ dòng log, khoảng **60 TB JSON**, giữa hai cluster Elasticsearch qua Google Pub/Sub. Pub/Sub giữ lại tin để import hỏng thì chạy lại được. Nhưng nó tính tiền theo dung lượng, cả lúc gửi, lúc nhận và lúc giữ: ít nhất 12.900 USD.

## Thay đổi chính
Công cụ export nén từng tin ngay sau khi serialize, trước khi gửi. Phần thêm vào rất ít, chủ yếu là metric tỉ lệ nén.

Log JSON lặp tên trường và giá trị rất nhiều, nên trung bình chỉ còn **12%** kích thước. Hoá đơn ước tính còn khoảng 1.550 USD.

Sau đó họ áp cùng cách cho pipeline log chạy hằng ngày, tiết kiệm vài nghìn mỗi tháng.

## Nén ở chỗ khác
- **Bản sao database để load test:** bật nén ở filesystem btrfs, giảm khoảng 70% dung lượng SSD.
- **Postgres WAL:** backfill lớn hay tạo index sinh ra nhiều WAL, replica đứng lại để ghi đĩa và gây gián đoạn ngắn. Bật nén WAL thì replica theo kịp.

## Vì sao
Nén là đổi CPU lấy một thứ khác đang đắt hơn: tiền theo byte, đĩa, hay I/O. Trường hợp WAL cho thấy thứ được lợi không phải lúc nào cũng là tiền.

## Cái giá
Bài không nêu CPU tốn thêm.

## Bài học cho SWE
- Khi dịch vụ tính tiền theo byte thì nhân thử giá trước (vì vài phút tính cho biết có đáng viết code không).
- Khi nén thì đo tỉ lệ trên dữ liệu thật và giữ thành metric (vì tiền tiết kiệm đi thẳng theo con số đó).

## Liên quan
- [[compression]] · [[chi-phi-ha-tang]]
- [[uber-2016-nen-json-schemaless]]
