---
type: concept
name: Webhook và giao event ra ngoài
sources: [shopify-2017-hai-domain-model-amazon, segment-2018-centrifuge, gusto-2025-retry-storm-webhook, atlassian-2026-events-rail-webhook, upstash-2026-qstash-tin-cay]
---
# Webhook và giao event ra ngoài

## Bài toán
Giao event cho hệ của người khác khác với giao trong nội bộ: bên gửi không sửa được đích, không biết đích sống hay chết, và mỗi khách là một đích riêng. Lúc nào cũng có vài đích đang hỏng. Câu hỏi là làm sao đích hỏng chỉ ảnh hưởng chính nó mà event vẫn tới.

Trang này nói về phía **gửi**, thêm một nguồn về phía nhận. Queue nội bộ nằm ở [[event-driven-va-message-queue]].

## Diễn tiến theo thời gian
- **2017 · Shopify (phía nhận):** webhook fulfillment tới trước khi bước phụ thuộc hoàn tất, app phải giữ lại. [[shopify-2017-hai-domain-model-amazon]]
- **2018 · Segment:** một queue chung thì một đích chậm chặn tất cả; queue theo đích thì khách lớn chặn khách nhỏ; lời giải là queue ảo theo cặp (nguồn, đích) trên MySQL. Khoảng 1,5% dữ liệu chỉ giao được nhờ retry. [[segment-2018-centrifuge]]
- **2025 · Gusto:** môi trường Demo có hơn 90% lượt gửi thất bại vì endpoint bỏ hoang; đếm lỗi theo subscription rồi tự ngừng gửi, retry sang queue riêng. [[gusto-2025-retry-storm-webhook]]
- **2026 · Atlassian:** hơn 10 tỉ event/tháng; tách matching khỏi delivery; rate limit theo app và tenant, thêm giới hạn concurrency theo recipient; hoãn thay vì bỏ. [[atlassian-2026-events-rail-webhook]]
- **2026 · Upstash (nhà cung cấp):** endpoint treo thì cả host bị chặn tạm thời, thời gian chặn tăng dần. [[upstash-2026-qstash-tin-cay]]

## Các lựa chọn và đánh đổi
| Đích hỏng thì | Được | Mất | Nguồn |
|---|---|---|---|
| Retry với backoff | Cứu được lỗi ngắn | Đích chết vẫn tốn worker cho mỗi event | [[segment-2018-centrifuge]], [[gusto-2025-retry-storm-webhook]] |
| Chặn tạm, chờ lâu dần | Tự hồi khi đích sống lại | Event dồn lại trong lúc chờ | [[upstash-2026-qstash-tin-cay]] |
| Ngừng hẳn subscription | Hết tải vô ích | Tắt nhầm thì khách mất event | [[gusto-2025-retry-storm-webhook]] |
| Giới hạn số request đang bay theo đích | Bắt được đích chậm mà rate limit bỏ sót | Cần counter chung toàn cluster | [[atlassian-2026-events-rail-webhook]] |

Các cách này đi theo thời gian hỏng của đích (tổng hợp của wiki): giây thì retry, phút tới giờ thì chặn tạm, ngày trở lên thì ngừng.

## Quy tắc rút ra
1. **Cô lập theo đích, và theo khách trong từng đích,** vì cả đích hỏng lẫn khách lớn đều chặn được người khác. [[segment-2018-centrifuge]]
2. **Tính chi phí của một lần thất bại bằng timeout,** vì đích treo giữ worker lâu hơn đích trả lỗi ngay. [[gusto-2025-retry-storm-webhook]] [[atlassian-2026-events-rail-webhook]]
3. **Tách lần gửi đầu khỏi retry** để backlog của đích hỏng không làm chậm đích khoẻ. [[gusto-2025-retry-storm-webhook]]
4. **Gắn ID ổn định qua các lần retry,** vì giao at-least-once buộc bên nhận phải tự loại trùng. [[atlassian-2026-events-rail-webhook]]
5. **Bên nhận không giả định thứ tự;** event phụ thuộc phải giữ lại tới khi bước trước xong. [[shopify-2017-hai-domain-model-amazon]]

## Câu hỏi mở
- Chưa có nguồn mô tả **bảo mật** webhook: ký payload, chống replay, chặn URL trỏ vào network nội bộ của bên gửi.
- Gusto không nói event bỏ lỡ trong lúc ngừng có gửi bù không; chưa có nguồn so sánh gửi bù với để khách tự gọi API lấy lại.
- Chưa có nguồn nào hứa giao **đúng thứ tự** cho webhook, hay kể cái giá của việc đó.
- Liên hệ: [[load-shedding-va-backpressure]], [[multi-tenancy-va-co-lap-tenant]], [[notification-platform]] (giao tới người thay vì tới hệ khác).
