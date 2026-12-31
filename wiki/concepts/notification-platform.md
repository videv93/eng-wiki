---
type: concept
name: Notification platform (push, email, thông báo trong app)
sources: [linkedin-2016-toi-uu-luong-email, zalando-2016-newsletter-redis-lock, swiggy-2017-kabootar-communication-platform, linkedin-2018-air-traffic-controller, linkedin-2018-concourse-notifications, medium-2020-email-digest, uber-2020-ramen-push-platform, netflix-2022-rapid-event-notification, uber-2022-push-platform-grpc, slack-2026-xay-lai-notifications, slack-2023-trace-thong-bao]
---
# Notification platform (push, email, thông báo trong app)

## Bài toán
Khi mỗi team tự gửi thông báo, không ai thấy tổng số mà một người nhận được. Notification platform gom việc đó lại và phải trả lời bốn câu:
1. **Có nên gửi không,** và gửi lúc nào, qua kênh nào?
2. Tin gấp và tin hàng loạt **chung một đường** thì cái nào đi trước?
3. Trùng, cũ, hoặc thiết bị đang tắt thì sao?
4. Làm sao biết đã **tới nơi**?

Giữ kết nối và fan-out cho nội dung realtime nằm ở [[realtime-va-fan-out]].

## Diễn tiến theo thời gian
- **2015→2020 · Uber:** RAMEN thay polling (từng chiếm 80% request tới gateway): tách ba phần quyết định khi nào, dựng nội dung, giao; mỗi message khai priority, TTL và dedup; hơn 250.000 message/giây. [[uber-2020-ramen-push-platform]]
- **2016 · LinkedIn:** bỏ ngẫu nhiên khoảng nửa số email trong một tuần: xem trang giảm 2,6%, còn nhóm nhận đủ phản hồi tiêu cực nhiều hơn 45%; từ đó dựng bộ quyết định gửi hay bỏ từng email. [[linkedin-2016-toi-uu-luong-email]]
- **2016 · Zalando:** nội dung email được chọn lúc mở; lock trên Redis cho một request tính, các request còn lại chờ. [[zalando-2016-newsletter-redis-lock]]
- **2017 · Swiggy:** nền tảng chung cho push, SMS, email; kế hoạch retry và fallback nằm ngay trong message. [[swiggy-2017-kabootar-communication-platform]]
- **2018 · LinkedIn:** Air Traffic Controller quyết định mọi thông báo, state theo member nằm cạnh code; hơn một tỉ request mỗi ngày. [[linkedin-2018-air-traffic-controller]]
- **2018 · LinkedIn:** Concourse sinh ứng viên thông báo gần realtime thay cho job Hadoop trễ 6–10 giờ. [[linkedin-2018-concourse-notifications]]
- **2019→2020 · Medium:** queue email digest ứ vì 3/4 event không thành email; bỏ việc vô ích, rải tải bằng delay ngẫu nhiên. [[medium-2020-email-digest]]
- **2022 · Netflix:** push kết hợp pull vì TV hay tắt; queue và cluster riêng theo priority; bỏ event quá cũ trước tiên; khoảng 150.000 event/giây. [[netflix-2022-rapid-event-notification]]
- **2022 · Uber:** RAMEN lên gRPC để có ack ngay, vì ack 30 giây một lần là quá muộn cho offer chỉ sống 30 giây. [[uber-2022-push-platform-grpc]]
- **2023 · Slack:** trace trọn đường đi của mọi thông báo, từ lúc quyết định gửi tới lúc mở; thời gian phân loại ticket giảm 30%. [[slack-2023-trace-thong-bao]]
- **2026 · Slack:** tách "nhận về cái gì" khỏi "nhận bằng cách nào" trong cài đặt; đổi nghĩa dữ liệu cũ lúc đọc thay vì sửa tại chỗ. [[slack-2026-xay-lai-notifications]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Đánh đổi |
|---|---|---|
| Ai quyết định gửi | Từng team, hay một cổng chung ([[linkedin-2018-air-traffic-controller]]) | Cổng chung thấy đủ để giới hạn, nhưng mọi thông báo phụ thuộc vào nó |
| Tách ưu tiên ở đâu | Queue và cluster riêng ([[netflix-2022-rapid-event-notification]]), hay thứ tự trong một kết nối ([[uber-2020-ramen-push-platform]]) | Tách cluster cô lập tốt hơn; thứ tự trong kết nối cần thiết khi bandwidth của máy nhận là giới hạn |
| Thiết bị không online | Giữ tới hết TTL (Uber), hay lưu để thiết bị tự hỏi lại (Netflix) | TTL hợp tin chỉ có giá trị tức thời; lưu lại hợp state cần đúng về sau |
| Khi nào dựng nội dung | Trước khi gửi (Medium), hay lúc mở (Zalando) | Dựng lúc mở luôn mới nhưng tải tới đồng loạt |

## Quy tắc rút ra
1. **Đặt một nơi quyết định, partition theo người nhận,** vì tần suất là thuộc tính của người nhận, không phải của team gửi. [[linkedin-2018-air-traffic-controller]]
2. **Bắt mỗi loại message khai báo priority, hạn dùng và cách dedup.** [[uber-2020-ramen-push-platform]]
3. **Lọc bản cũ và bản trùng ở đầu pipeline,** trước khi chúng chiếm chỗ trong queue. [[netflix-2022-rapid-event-notification]] [[medium-2020-email-digest]]
4. **Rải tải hàng loạt theo thời gian;** tin gấp đi đường khác. [[linkedin-2018-air-traffic-controller]] [[medium-2020-email-digest]]
5. **Ack phải nhanh hơn hạn dùng của tin,** nếu không retry là vô nghĩa. [[uber-2022-push-platform-grpc]]
6. **Đo cái hại của việc gửi thừa,** không chỉ lượt click. [[linkedin-2016-toi-uu-luong-email]]

## Câu hỏi mở
- Chưa có nguồn đo tỉ lệ push **tới được thiết bị** qua APNS hay FCM, chỉ có tỉ lệ tới dịch vụ push hoặc tới app đang mở.
- Chưa có nguồn kể incident gửi nhầm hàng loạt, và cách chặn khi nó đang diễn ra.
- Cổng chung như ATC hỏng thì tin gấp (mã đăng nhập, cảnh báo bảo mật) đi đường nào?
- Liên hệ: [[stream-processing]] (state theo member), [[webhook-va-event-delivery]], [[load-shedding-va-backpressure]].
