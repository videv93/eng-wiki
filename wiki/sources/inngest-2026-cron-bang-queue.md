---
type: "source"
company: "Inngest"
year: 2026
year_note: "Ngày đăng 2026-03-20 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.inngest.com/blog/how-we-used-inngest-queues-to-build-inngest-native-cron-scheduler"
tags: "Cron, Durable queue, Delayed job, Idempotency, Self-healing"
concepts: ["cron-va-scheduling", "migration-khong-downtime"]
fulltext: true
---
# Inngest bỏ polling: mỗi cron tự đặt lịch lần sau vào queue (Inngest, 2026)

**[[inngest]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.inngest.com/blog/how-we-used-inngest-queues-to-build-inngest-native-cron-scheduler)

> Theo Inngest, 2026 (nhà cung cấp; kể về hệ nội bộ của họ).

## Bối cảnh
Cron service cũ nạp mọi function có lịch từ database mỗi 60 giây rồi giữ lịch **trong bộ nhớ**. Càng nhiều function thì query càng nặng; database chậm là lỡ giờ; process chết là mất lịch. Hai replica làm cùng một việc và dựa vào idempotency để không chạy trùng, nên thêm replica thứ ba không tăng được sức chịu tải.

## Thay đổi chính
Mỗi cron luôn có đúng **một job đang chờ** trong queue bền, là lần chạy kế tiếp:
1. Function được đăng ký thì API đặt job đầu tiên.
2. Job tới trước giờ vài giây, handler kiểm function còn hoạt động và lịch chưa đổi.
3. Handler đặt lần chạy vào queue của user, đúng giờ dự kiến.
4. Handler đặt job cho lần kế tiếp. Function bị dừng thì bỏ bước 3 và 4, chuỗi tự kết thúc.

## Vì sao
Không còn quét toàn bộ database, nên chi phí chia đều theo từng cron. Lịch nằm trong queue nên process chết không mất gì, và đọc queue là biết cron nào sắp chạy.

## Cái giá
**Chuỗi có thể đứt:** một lần không đặt được job kế tiếp là cron im lặng mãi. Inngest thêm một job định kỳ tìm function đáng lẽ có job chờ mà không có, rồi đặt lại.

## Chuyển đổi
Hệ mới sinh ID của lần chạy giống hệt hệ cũ, nên chạy song song mà không trùng. Mở dần theo account bằng feature flag, xong mới tắt hệ cũ.

## Bài học cho SWE
- Khi việc tự đặt việc kế tiếp thì thêm một bộ kiểm tìm chuỗi đứt (vì lỗi này không tạo ra lỗi nào để cảnh báo).
- Khi thay một scheduler thì giữ nguyên cách sinh ID (vì idempotency cho phép hai hệ cùng chạy lúc chuyển).

## Liên quan
- [[cron-va-scheduling]] · [[migration-khong-downtime]]
- [[monzo-2024-cron-service]] (vẫn polling, ở quy mô của một công ty)
