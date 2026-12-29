---
type: "source"
company: "Grab"
year: 2024
year_note: "Ngày 12/12/2024 theo metadata của trang."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://engineering.grab.com/turbocharging-grabunlimited-with-temporal"
tags: "Temporal, SQS, State machine, Idempotency, Redis lock"
concepts: ["job-queue-va-workflow", "idempotency-va-dedup", "cron-va-scheduling"]
fulltext: true
---
# Gói hội viên: từ SQS, cron và Redis lock sang Temporal (Grab, 2024)

**[[grab]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/turbocharging-grabunlimited-with-temporal)

> Số liệu là theo Grab, 2024. Phần 1; migration được hẹn ở phần 2.

## Bối cảnh
GrabUnlimited là gói hội viên trả tiền theo tháng. Hệ đầu tiên làm cho một thử nghiệm vài trăm nghìn người. Từ 1/2022 tới 6/2023, số hội viên tăng hơn 1.000%.

Mua gói là một state machine: tạo, thu tiền, trao quyền lợi, kích hoạt. Mỗi trạng thái là một message SQS. Một Redis lock năm phút giữ cho không ai làm trùng. Mỗi ngày một cron job quét database tìm gói cần gia hạn.

Mỗi tuần một engineer phải dành trọn thời gian để chữa tay cho khách.

## Bốn chỗ gãy
- **Cron:** mỗi lần chạy là một cú dội vào database. Chia lô không đủ, chỉ còn cách mua máy lớn hơn.
- **Lock hết hạn:** gia hạn lâu hơn năm phút thì lock nhả ra, lệnh huỷ chen vào. Gói vừa bị huỷ vừa được gia hạn.
- **Retry không có backoff:** service phía sau vừa hồi đã bị dội tiếp.
- **Không idempotent:** một bước trao hai quyền lợi. Lần hai lỗi thì cả bước chạy lại, sinh idempotency key **mới**, và quyền lợi thứ nhất được trao lần nữa.

Có thể tách nhỏ state machine, nhưng sẽ thành hàng trăm trạng thái.

## Thay đổi chính
Mỗi gói hội viên thành một workflow Temporal chạy mãi.

1. Workflow ngủ bằng **timer** tới đúng giờ gia hạn của người đó. Hết cần quét database, và tải rải đều cả ngày.
2. Huỷ và gia hạn dùng **cùng workflow ID**, nên không bao giờ chạy cùng lúc.
3. Mỗi quyền lợi là một bước riêng. Key được sinh một lần và nằm trong state của workflow, nên retry dùng lại đúng key cũ.
4. Temporal lo retry với backoff.

## Kết quả và cái giá
Số incident đang mở trên production giảm 80%. Đổi lại, team phải học lại cách nghĩ: code của workflow phải deterministic, và phân biệt workflow với activity. Grab nói thẳng Temporal **không tự giải quyết idempotency**; nó chỉ làm cho việc tách bước đủ rẻ để làm đúng.

## Bài học cho SWE
- Khi retry một bước có nhiều side effect thì tách mỗi cái một bước và lưu key trước khi gọi (vì key mới là một yêu cầu mới).
- Khi dùng lock có hạn để chặn hai luồng thì hỏi chuyện gì xảy ra lúc nó hết hạn giữa chừng (vì cả hai sẽ cùng chạy).

## Liên quan
- [[job-queue-va-workflow]] · [[idempotency-va-dedup]] · [[cron-va-scheduling]]
- [[airbnb-2026-skipper-workflow-engine]] (chọn thư viện thay vì cluster riêng) · [[coinbase-2026-temporal-cloud]]
