---
type: "source"
company: "Pinterest"
year: 2019
year_note: "Ngày đăng 2019-07-16 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/@Pinterest_Engineering/presto-at-pinterest-a8bda7515e52"
tags: "Presto, Hive, S3, Kubernetes, Coordinator, Graceful shutdown"
concepts: ["olap-va-query-engine", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Presto đứng hình vì một worker chậm (Pinterest, 2019)

**[[pinterest]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/@Pinterest_Engineering/presto-at-pinterest-a8bda7515e52)

> Số liệu là theo Pinterest, 2019.

## Bối cảnh
Năm 2016 Presto thay data warehouse cũ ở Pinterest. Tới 2019 có 450 máy, hơn 1.000 người dùng mỗi tháng và khoảng 400.000 query mỗi tháng, trên hàng trăm PB ở S3.

Query người gõ tay và query chạy theo lịch nằm ở **hai cluster riêng**, để loại sau giữ được SLA. Những ngày đầu, coordinator hay sập, hoặc cluster đứng với gần như không worker nào làm việc.

## Coordinator hết RAM vì schema
Coordinator gửi kèm schema của bảng trong mỗi task. Pinterest có schema Thrift sâu 41 cấp, viết ra chuỗi là hơn **282 MB**. Họ cài sẵn file định nghĩa Thrift trên mọi worker, và chỉ gửi **tên class**.

## Một worker chậm kéo cả cluster
Một worker giữ task của nhiều query. Task nhanh được ưu tiên, task chậm dồn lại; S3 hãm request cũng làm task chậm. Worker khác chờ dữ liệu từ nó nên chậm theo.

Giới hạn RAM cho mỗi query đỡ nhiều nhưng chưa đủ. Một service riêng, Presto Controller, coi worker là hỏng khi một dấu hiệu kéo dài:

- CPU **thấp hơn** hẳn trung bình cluster;
- nhiều query lỗi khi nói chuyện với nó;
- quá nhiều file descriptor đang mở.

Nó tắt worker nhẹ nhàng trước; vài lần không được thì giết máy hoặc pod.

## Dời máy thay vì dời query
Mỗi cluster chỉnh cho một kiểu query, nên họ không đẩy query sang cluster đang rảnh. Họ thêm bớt worker trên Kubernetes: dưới một phút khi còn chỗ, so với khoảng mười phút để cấp lại máy EC2. P90 của query dưới năm phút, nên mười phút là quá lâu.

## Restart mỗi đêm
Cluster restart hằng đêm để nạp schema mới. Presto không có graceful shutdown cho cả cluster, nên họ thêm vào coordinator: ngừng nhận query, chờ query đang chạy xong, và báo rõ cho client retry sau. Một số client vẫn không đi qua gateway nên còn bị ảnh hưởng.

Bài không nêu số incident trước và sau các thay đổi.

## Bài học cho SWE
- Khi tìm worker kẹt thì nhìn cả CPU thấp bất thường (vì máy chờ I/O trông như máy rảnh).
- Khi một node điều phối phát cùng metadata cho mọi task thì cài sẵn metadata và chỉ gửi tên (vì nó là single point of failure).

## Liên quan
- [[olap-va-query-engine]]
- [[tu-dong-hoa-van-hanh]]
- [[lyft-2019-presto-infrastructure]] (nơi gateway bắt đầu) · [[netflix-2014-presto-tren-aws]]
