---
type: "source"
company: "Stripe"
year: 2024
year_note: "Ngày đăng 2024-02-16 (datePublished)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://stripe.dev/blog/ledger-stripe-system-for-tracking-and-validating-money-movement"
tags: "Ledger, Double-entry, Immutable log, Data quality, State machine"
concepts: ["ledger-va-doi-soat-tien", "event-sourcing-va-cqrs", "giao-dich-phan-tan"]
fulltext: true
---
# Ledger: hệ theo dõi và kiểm chứng dòng tiền của Stripe (Stripe, 2024)

**[[stripe]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://stripe.dev/blog/ledger-stripe-system-for-tracking-and-validating-money-movement)

> Theo Stripe, 2024.

## Bối cảnh
Stripe nối với nhiều ngân hàng và payment network, mỗi bên một định dạng, một nhịp gửi và một định nghĩa "đúng". Cần một cách chung để chứng minh các hệ rời nhau đang ghi nhận tiền đúng, kể cả khi báo cáo của đối tác sai.

## Thay đổi chính
- **Mô hình hoá hệ khác thành state machine:** account là state, event chuyển số dư giữa các account. Ví dụ `charge.creation` đặt tiền vào account chờ, `charge.release` đưa sang số dư của business.
- **Log bất biến:** không sửa, không xoá; mọi số dư đều tính lại được từ event. Sửa sai là đảo event cũ rồi xử lý lại, qua công cụ có báo cáo tác động và hai bước duyệt.
- **Bút toán kép làm phép kiểm:** khi flow xong, account trung gian phải về 0. Event thiếu, muộn hoặc sai ID để lại số dư khác 0, tìm được bằng một query.
- **Ba phép đo cho mỗi flow:** *clearing* (đã về 0 chưa), *timeliness* (đến Ledger đúng hạn không), *completeness* (mỗi ID ở hệ nguồn có event tương ứng không, cộng model dự đoán lúc dữ liệu phải tới).

Quy mô: 5 tỉ event mỗi ngày; 99,99% giá trị tiền được nạp và kiểm xong trong bốn ngày.

## Vì sao
Các event độc lập với nhau và có thể đến sai thứ tự; chúng khớp nhau qua ID chứ không qua thứ tự, nên không cần phối hợp giữa các hệ nguồn. Cùng cách này áp được cho cả thứ không phải dòng tiền thật, như đổi tiền tệ hay đọc báo cáo. Vì Ledger ghi lại đúng việc hệ nguồn làm, số dư lệch thường chỉ ra lỗi thật ở hệ nguồn hay đối tác.

## Cái giá
Dữ liệu sai không sửa bằng một câu `UPDATE` mà phải đảo và replay. Phần đuôi nhỏ vẫn cần người phân tích. Bài không nêu kho lưu trữ, latency ghi hay chi phí.

## Bài học cho SWE
- Khi nhiều hệ cùng tham gia một dòng tiền thì đặt account trung gian phải về 0 cho mỗi bước (vì mọi thiếu sót hiện thành số dư, không cần luật riêng từng hệ).
- Khi đo chất lượng ledger thì đo riêng đúng, đủ và kịp (vì flow có thể cân bằng mà vẫn thiếu dữ liệu).

## Liên quan
- [[ledger-va-doi-soat-tien]] · [[event-sourcing-va-cqrs]] · [[giao-dich-phan-tan]]
- [[stripe-2026-stripe-credits]] · [[uber-2026-payments-platform-10-nam]]
