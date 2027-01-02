---
type: "source"
company: "Gusto"
year: 2025
year_note: "Trang không ghi ngày trong bản đọc được; năm theo bản Wayback sớm nhất (2025-05-12)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://embedded.gusto.com/blog/retry-storms-webhook-queue-latency/"
tags: "Webhook, Retry storm, Sidekiq, Queue latency, Rate limiter"
concepts: ["webhook-va-event-delivery", "load-shedding-va-backpressure", "timeout-va-tail-latency"]
fulltext: true
---
# Retry storm trong webhook của Gusto: ngừng gửi tới endpoint đã chết (Gusto, 2025)

**[[gusto]] · 2025 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://embedded.gusto.com/blog/retry-storms-webhook-queue-latency/)

> Theo Gusto, 2025. Vấn đề xảy ra ở môi trường Demo cho đối tác thử nghiệm; production khi đó vẫn đạt SLO.

## Bối cảnh
Service webhook của Gusto nhận event từ Kafka, lưu vào PostgreSQL rồi giao cho đối tác bằng job Sidekiq. Trong nhiều tháng, queue giao ở môi trường Demo liên tục vượt ngưỡng latency 60 giây.

## Nguyên nhân
1. Log cho thấy phần lớn job lỗi sau đúng 10 giây, bằng timeout của HTTP request ra ngoài.
2. Team tắt thử vài subscription bị nghi, và latency giảm trong vài phút.
3. Số liệu cho thấy **hơn 90%** lượt gửi ở Demo thất bại. Nhiều URL là ngrok hoặc server tạm, bỏ hoang sau một buổi test nhưng event vẫn sinh ra.

Mỗi event tới endpoint chết được retry nhiều lần, lần nào cũng giữ worker đủ 10 giây.

## Thay đổi chính
- **Tự tắt subscription hỏng:** Redis đếm số lần lỗi của từng subscription trong sliding window khoảng năm phút; vượt ngưỡng thì ngừng gửi.
- **Chạy chế độ chỉ ghi log trước:** khi dữ liệu cho thấy các subscription bị đánh dấu đúng là đã chết, team mới bật phần tắt thật.
- **Queue ưu tiên thấp cho retry:** lần gửi đầu ở lại queue chính, job đã lỗi sang queue riêng.

Sau đó queue không vượt 60 giây nữa, tỉ lệ gửi lỗi giảm gần 20 lần.

## Vì sao
Tăng gấp đôi worker có đỡ nhưng không hết, vì tải là công việc chắc chắn thất bại. Autoscaling cũng bị loại: phát hiện và khởi động mất vài phút, còn cơn retry dâng nhanh hơn thế.

## Cái giá
Tắt nhầm sẽ cắt event của một đối tác đang sống. Bài không nêu cách báo cho đối tác, cách bật lại hay event bỏ lỡ có được gửi bù không.

## Bài học cho SWE
- Khi giao event ra ngoài thì đếm lỗi theo từng đích và ngừng gửi khi vượt ngưỡng (vì một đích chết tốn worker bằng cả timeout cho mỗi lần thử).
- Khi tự động tắt thứ gì của khách thì chạy chế độ chỉ ghi log trước (vì ngưỡng sai gây hại lớn hơn queue chậm).

## Liên quan
- [[timeout-va-tail-latency]]
- [[webhook-va-event-delivery]] · [[load-shedding-va-backpressure]]
- [[upstash-2026-qstash-tin-cay]] (chặn theo host) · [[atlassian-2026-events-rail-webhook]] (giới hạn theo recipient)
