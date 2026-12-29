---
type: "source"
company: "Monzo"
year: 2025
year_note: "Ngày trong metadata: 2025-04-03."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://monzo.com/blog/processing-payments-in-monzo-stand-in"
tags: "Backup bank, Payment, Shadow testing, Reconciliation, Routing"
concepts: ["do-tin-cay-va-multi-region", "failover-va-replica", "ledger-va-doi-soat-tien"]
fulltext: true
---
# Monzo Stand-in: một ngân hàng dự phòng viết riêng, và cách nhập lại kết quả của nó (Monzo, 2025)

**[[monzo]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://monzo.com/blog/processing-payments-in-monzo-stand-in)

> Theo Monzo, 2025. Bài không nêu chi phí giữ hai bản logic hay số lần đã dùng thật.

## Bối cảnh
Stand-in là hệ dự phòng để khách vẫn quẹt thẻ và chuyển khoản khi nền tảng chính sập. Logic thanh toán được **viết lại từ đầu**, để hai bên không hỏng vì cùng một nguyên nhân.

## Hai đường chuyển traffic
- **Tại edge service** của nền tảng chính: stateless, ít phụ thuộc, nằm đầu request path. Đổi nhanh, và tách được tiền vào với tiền ra.
- **Thẳng từ data center:** đổi chậm hơn, nhưng chạy được cả khi AWS sập.

Phần lớn incident không làm chết edge service, nên Stand-in dùng được cả khi chỉ hỏng một phần.

## Giữ hai bên quyết định giống nhau
Mỗi quyết định nhỏ (ví dụ thẻ có bị khoá không) là một validator, chạy song song. Một phần traffic thật được đưa qua Stand-in ở shadow mode và so kết quả. Monzo không đòi lệch bằng 0, mà đòi lệch **trong ngưỡng và giải thích được**.

## Nhập kết quả về
1. Stand-in phát một **advice** cho mỗi thanh toán, ghi đầu vào và kết quả.
2. Nền tảng chính áp dụng, không quyết định lại.
3. Bộ sync chấp nhận advice tới sai thứ tự.

Bước 3 cần thiết vì một thanh toán gồm nhiều request, ví dụ authorization rồi reversal. Lúc chuyển hệ, nửa đầu có thể nằm bên này và nửa sau bên kia, nên phải tính trạng thái cuối từ cả hai.

## Bài học cho SWE
- Khi xây đường dự phòng cho cả một nền tảng thì đặt điểm chuyển ở thành phần ít phụ thuộc nhất (vì chỗ đó phải còn sống khi phần sau đã hỏng).
- Khi hệ dự phòng đã trả lời khách thì hệ chính phải nhận kết quả đó, không tính lại (vì quyết định đã ra ngoài rồi).

## Liên quan
- [[do-tin-cay-va-multi-region]] · [[failover-va-replica]] · [[ledger-va-doi-soat-tien]]
- [[monzo-2024-cron-service]] (hạ tầng của nền tảng chính)
