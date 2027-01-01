---
type: "source"
company: "Cloudflare"
year: 2022
year_note: "Ngày đăng 2022-05-25 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://blog.cloudflare.com/dns-build-improvement/"
tags: "DNS, Kafka, PostgreSQL, Quicksilver, DNSSEC"
concepts: ["dns-va-network", "event-driven-va-message-queue"]
fulltext: true
---
# Đổi một record thì chỉ đẩy một record (Cloudflare, 2022)

**[[cloudflare]] · 2022 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.cloudflare.com/dns-build-improvement/)

> Số liệu là theo Cloudflare, 2022; bài của vendor. Mức 4.000 lần đo trên một zone thử có một triệu record.

## Bối cảnh
Khách đổi record DNS thì thay đổi đi qua database, Kafka, rồi **Zone Builder**, và được đẩy vào kho key-value Quicksilver có mặt ở mọi nơi.

Zone Builder cũ đọc lại **cả zone** mỗi lần có thay đổi, so với Quicksilver rồi sửa chỗ khác. Cách này rất chắc: mười thay đổi liền nhau chỉ cần dựng một lần. Nhưng zone một triệu record mất tới 35 giây, và số thay đổi đã tăng từ 5–10 lên 250 mỗi giây.

## Thay đổi chính
Đẩy riêng record vừa đổi thì nghe hiển nhiên, nhưng phải sửa nhiều chỗ:

- Event trước đây chỉ nói "zone này đã đổi". Nay phải mang nội dung record.
- Event từng record không gộp được, nên cần scheduler mới xử lý theo đúng thứ tự.
- Hai kiểu dựng phải **lock** lẫn nhau. Nếu không, lần dựng cả zone có thể ghi đè dữ liệu cũ lên record mới.

Nó cũng dựa vào một lựa chọn cũ: cách Cloudflare trả lời "không có record" trong DNSSEC không cần sắp thứ tự cả zone. Làm theo cách thường thì thêm một record vẫn phải đọc hết.

## Bug đã gặp
Khách **đổi tên** một record thì tên cũ vẫn còn sống. Event chỉ có dữ liệu mới, nên Zone Builder không biết phải xoá tên nào. Họ đổi event sửa tên thành một cặp: xoá cái cũ, tạo cái mới.

## Kết quả
| | Cả zone | Từng record |
|---|---|---|
| Zone một triệu record | khoảng 34 giây | tối đa 8 ms |
| Trung bình | | nhanh hơn 150 lần |

Khoảng 13% lần dựng vẫn phải đọc cả zone, khi khách đổi thiết lập như DNSSEC.

## Bài học cho SWE
- Khi chuyển từ tính lại toàn bộ sang từng phần thì cho event mang cả giá trị cũ (vì cách cũ tự dọn rác, cách mới thì không).
- Khi hai cách ghi cùng chạy thì lock theo từng đối tượng (vì bản đầy đủ đọc từ trước có thể đè lên bản mới).

## Liên quan
- [[dns-va-network]]
- [[event-driven-va-message-queue]]
- [[cloudflare-2024-migrate-dns-db]] (phần database của cùng hệ) · [[cloudflare-2026-dnssec-de-tld]]
