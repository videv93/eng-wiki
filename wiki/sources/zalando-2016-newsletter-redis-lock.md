---
type: "source"
company: "Zalando"
year: 2016
year_note: "Ngày đăng 2016-05-11 (datePublished)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.zalando.com/posts/2016/05/personalised-newsletter-emails-aws.html"
tags: "Email, Redis, Lock, Request coalescing, Load balancer, Sticky session"
concepts: ["notification-platform", "cache-va-invalidation"]
fulltext: true
---
# Email cá nhân hoá của Zalando: tính một lần khi mười ảnh cùng tải (Zalando, 2016)

**[[zalando]] · 2016 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.zalando.com/posts/2016/05/personalised-newsletter-emails-aws.html)

> Theo Zalando, 2016. Lệnh Redis và giới hạn của AWS ELB là của năm 2016.

## Bối cảnh
Email newsletter của Zalando có 4–10 sản phẩm gợi ý. Lúc gửi, email chỉ chứa placeholder; sản phẩm được chọn **khi email mở lần đầu**. Mở email làm các ảnh tải cùng lúc, mỗi ảnh là một request độc lập, cách nhau vài mili giây.

Nếu mỗi request tự chọn danh sách, kho hàng đổi giữa chừng có thể làm một sản phẩm xuất hiện hai lần trong cùng email.

## Thay đổi chính
**Trong data center:** load balancer layer 7 dồn các request cùng email về một máy theo header, nên cache trong RAM là đủ.

**Trên AWS:** ELB chỉ giữ sticky bằng cookie. Cookie chỉ có sau response đầu tiên, còn các request này bắn ra đồng thời, nên không dùng được. Zalando bỏ sticky và phối hợp qua Redis:
1. Mọi request thử đặt lock cho email đó bằng `HSETNX`; chỉ một request thắng.
2. Request thắng tính danh sách và ghi vào Redis.
3. Các request còn lại chờ bằng `BRPOPLPUSH` trên một list một phần tử. Lệnh này đọc xong trả phần tử về chỗ cũ, nên ai cũng đọc được.
4. Mỗi request lấy sản phẩm ở vị trí của mình.

Lock hết hạn trước danh sách. Hệ phục vụ 800–1.000 request/giây trong chiến dịch mà chưa chạm trần.

## Vì sao
Tính gợi ý tốn CPU, nên tính một lần vừa hết trùng vừa đỡ tải. Zalando định tự viết một service điều phối, rồi chọn Redis vì đã có sẵn các lệnh cần thiết.

## Cái giá
Redis chậm hoặc timeout thì có sản phẩm không hiện trong email. Bài không nêu điều gì xảy ra khi request giữ lock chết giữa chừng, ngoài việc lock có hạn.

## Bài học cho SWE
- Khi nhiều request đồng thời cần cùng một kết quả đắt thì cho một request tính, số còn lại chờ (vì cache thường không giúp khi tất cả cùng miss).
- Khi chuyển từ hạ tầng tự quản lên cloud thì liệt kê các hành vi của load balancer mà thiết kế đang dựa vào (vì sticky theo cookie không thay được sticky theo header).

## Liên quan
- [[notification-platform]] · [[cache-va-invalidation]]
- [[medium-2020-email-digest]] (dựng nội dung trước khi gửi)
