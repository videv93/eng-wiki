---
type: "source"
company: "Uber"
year: 2024
year_note: "Trang không ghi ngày trong bản đọc được; năm lấy theo bản Wayback sớm nhất (2024-05-21), bài kể số liệu 2023."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.uber.com/us/en/blog/accounting-data-testing-strategies/"
tags: "Accounting, Capture and replay, Shadow testing, Canary, DLQ"
concepts: ["ledger-va-doi-soat-tien", "kiem-thu-do-tin-cay", "deploy-va-release-an-toan"]
fulltext: true
---
# Uber kiểm thử hệ kế toán: từ replay test tới completeness check (Uber, 2024)

**[[uber]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.uber.com/us/en/blog/accounting-data-testing-strategies/)

> Theo Uber, 2024; số liệu năm 2023.

## Bối cảnh
Financial Accounting Services ghi khoảng 1,5 tỉ journal entry mỗi ngày từ hơn 25 service. Theo Uber, phần mềm kế toán có sẵn không chịu được scale này. Năm 2023 còn có hơn 600 thay đổi nghiệp vụ, mỗi thay đổi đều có thể làm sai sổ.

## Thay đổi chính
Mỗi thay đổi đi qua các cổng, cổng sau bắt thứ cổng trước bỏ sót:
1. **Kaptre** (capture–replay) ghi lại response của upstream và bút toán mong đợi, rồi chạy lại offline với code mới. Mỗi thay đổi kế toán thêm ít nhất một test.
2. Team kế toán duyệt UAT: xem mẫu order khi thay đổi nhỏ, so cả ledger khi ảnh hưởng một nước hay một mảng.
3. **Shadow** cho release candidate xử lý lại traffic production, rồi so chênh lệch **tiền** theo line of business và tài khoản kế toán. Vượt ngưỡng thì giảm độ tin của bản build.
4. **Canary** nhận tối đa 2% traffic; có alert thì pipeline dừng và rollback.
5. **Completeness check:** mỗi event nhận vào phải có mặt ở đúng một kết cục: đã ghi sổ, bị lọc, hoặc lỗi.

## Vì sao
- Shadow so tiền chứ không so từng dòng, vì có khác biệt là chủ ý của thay đổi.
- Hơn 10.000 event/giây thì không replay hết được và upstream sẽ rate limit. Lấy mẫu 10% lại hẹp phạm vi, nên Uber cache response của upstream.
- Integration test không có thước đo độ phủ, nên một loại fare mới có thể ra mắt mà hệ kế toán không biết và event rơi vào dead letter queue. Uber làm công cụ bắt các team phụ thuộc xác nhận sẵn sàng.

Theo Uber, năm 2023 số accounting incident về 0.

## Cái giá
Cache upstream tốn storage (chỉ giữ một thời hạn) và không bắt được lỗi do upstream vừa đổi. Riêng team này có hơn 400 alert.

## Bài học cho SWE
- Khi hệ xử lý tiền đổi logic thì so kết quả bằng tiền theo chiều nghiệp vụ, có ngưỡng (vì so từng dòng chìm trong khác biệt chủ ý).
- Khi một pipeline có thể bỏ event thì ghi nhận event lúc vào và đối chiếu với mọi kết cục (vì event biến mất không tự báo lỗi).

## Liên quan
- [[ledger-va-doi-soat-tien]] · [[kiem-thu-do-tin-cay]] · [[deploy-va-release-an-toan]]
- [[uber-2026-payments-platform-10-nam]] · [[stripe-2024-ledger]]
