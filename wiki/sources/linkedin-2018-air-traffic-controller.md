---
type: "source"
company: "LinkedIn"
year: 2018
year_note: "Tháng 3/2018 theo URL (/blog/2018/03/)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.linkedin.com/blog/2018/03/air-traffic-controller--member-first-notifications-at-linkedin"
tags: "Notification, Samza, RocksDB, Aggregation, Partitioning, Relevance"
concepts: ["notification-platform", "stream-processing"]
fulltext: true
---
# Air Traffic Controller: một cổng quyết định mọi thông báo của LinkedIn (LinkedIn, 2018)

**[[linkedin]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.linkedin.com/blog/2018/03/air-traffic-controller--member-first-notifications-at-linkedin)

> Theo LinkedIn, 2018.

## Bối cảnh
Trước đây mỗi team ở LinkedIn tự quyết khi nào gửi thông báo cho member. Không ai nhìn thấy tổng số, nên member nhận quá nhiều và phàn nàn.

## Thay đổi chính
Gần như mọi thông báo đi qua **ATC**, nơi quyết định gửi hay không, qua kênh nào, lúc nào. ATC không tự gửi email hay push.

Một yêu cầu đi qua:
1. ATC gắn thêm lịch sử thông báo, thiết bị và cài đặt của member.
2. Filter bỏ bản trùng, nội dung hết hạn, thứ member đã xem trên site; upstream gửi quá nhiều bị rate limit.
3. Model và rule chọn kênh: bỏ, chỉ hiện trong app, hoặc kèm push.
4. Aggregation giữ lại các thông báo cùng loại để gửi chung.
5. ATC chọn giờ gửi theo locale và thói quen của member.

ATC chạy trên Samza, input **partition theo member nhận**. Lịch sử, cài đặt và điểm relevance của member nằm trong RocksDB trên cùng máy; key bắt đầu bằng member ID nên một range query lấy đủ.

## Vì sao
- **Dữ liệu tại chỗ:** đọc RocksDB mất vài mili giây, gọi service khác mất 10–100 mili giây.
- **Hai loại tải trái ngược:** bản tin hằng ngày là 100 triệu request một lô, trễ vài giờ được; tin nhắn cần dưới một giây. Tin nhắn đi topic Kafka ưu tiên cao, bản tin được rải theo thời gian.
- **Gọi ra ngoài song song** đưa p90 của push tin nhắn từ khoảng 12 giây xuống 1,5 giây.

Năm 2018 ATC xử lý hơn một tỉ request mỗi ngày; theo LinkedIn, số phàn nàn giảm một nửa.

## Cái giá
Xử lý song song làm request có thể sai thứ tự, và job restart trước checkpoint sẽ xử lý lại. ATC bỏ bản trùng và chấp nhận sai thứ tự nhẹ.

## Bài học cho SWE
- Khi nhiều team cùng gửi cho một người thì đặt một nơi quyết định chung, partition theo người nhận (vì chỉ nơi thấy đủ mọi thông báo mới biết member đã nhận quá nhiều).
- Khi một platform phục vụ cả batch lẫn realtime thì tách đường ưu tiên và rải batch ra (vì một lô 100 triệu sẽ chặn tin cần gửi ngay).

## Liên quan
- [[notification-platform]] · [[stream-processing]]
- [[linkedin-2018-concourse-notifications]] (hệ sinh ứng viên phía trước ATC) · [[linkedin-2016-toi-uu-luong-email]]
