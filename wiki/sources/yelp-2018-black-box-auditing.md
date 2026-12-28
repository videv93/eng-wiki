---
type: "source"
company: "Yelp"
year: 2018
year_note: "Ngày đăng 2018-04-12 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineeringblog.yelp.com/2018/04/black-box-auditing.html"
tags: "MinHash, Anti-entropy, MySQL, Redshift, Data auditing"
concepts: ["hardware-failure-va-data-corruption", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Yelp so MySQL với Redshift: giống bao nhiêu, thay vì giống hay không (Yelp, 2018)

**[[yelp]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineeringblog.yelp.com/2018/04/black-box-auditing.html)

> Theo Yelp, 2018. Bài không nêu cỡ bảng hay lỗi thật đã bắt được.

## Bối cảnh
Dữ liệu của Yelp đi từ binlog MySQL qua Kafka, qua một bước biến đổi, rồi vào Redshift. Cả chuỗi chạy bất đồng bộ, nên Redshift luôn trễ một chút. Yelp cần kiểm hai đầu có khớp không mà **không dựa vào hiểu biết** về các bước ở giữa.

## Vì sao cách của Cassandra không dùng được
Anti-entropy repair chia dữ liệu thành partition, hash từng partition rồi so. Nhưng hash chỉ trả lời giống hoặc khác. Không có cách chụp MySQL và Redshift ở cùng một thời điểm, nên chỉ cần mỗi partition có một dòng đến muộn là **mọi** partition đều báo khác.

## Thay đổi chính
Yelp thêm một loại hash thứ hai cho mỗi partition:
1. SQL chụp snapshot ở từng bên và chia dòng theo khoảng ID.
2. SQL cộng hash MD5 của các dòng, ra chữ ký để biết partition có giống hệt không.
3. SQL tính thêm vài giá trị **MinHash**, để ước lượng hai partition giống nhau bao nhiêu phần.
4. Một process so hai bên, ra điểm cho cả bảng kèm cận trên và cận dưới.

Trong ví dụ 32 dòng lệch 2 dòng, so chữ ký kết luận phải sửa 50% dữ liệu, trong khi thực tế chỉ 6%.

## Vì sao viết bằng SQL
Phép tính chạy ngay tại database, chỉ vài con số mỗi partition phải đi qua network. Redshift chạy song song nên mất vài giây.

## Dùng thế nào
Báo cáo hằng ngày cho điểm từng bảng. Dưới ngưỡng thì liệt kê các partition lệch để người điều tra. Tuỳ cách dữ liệu được ghi vào từng bảng, Yelp chọn thuật toán cũ hoặc mới.

## Cái giá
Điểm chỉ là ước lượng. Với bốn giá trị MinHash, sai số tới 0,5; muốn hẹp hơn phải tính nhiều giá trị hơn.

## Bài học cho SWE
- Khi so hai kho lệch nhịp thì đo mức độ giống (vì so bằng nhau sẽ luôn báo động giả).
- Khi kiểm một pipeline nhiều bước thì so thẳng hai đầu (vì kiểm từng bước sẽ bỏ sót chỗ nối).

## Liên quan
- [[hardware-failure-va-data-corruption]] · [[pipeline-du-lieu-va-analytics]]
- [[linkedin-2021-theta-sketch]] (cũng đo độ giống của hai tập bằng sketch)
