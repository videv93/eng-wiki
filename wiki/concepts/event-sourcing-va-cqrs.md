---
type: concept
name: Event sourcing và CQRS
sources: [lmax-2011-lmax-architecture, brainly-2018-content-feed-event-sourcing, grab-2020-fare-storage-event-sourcing, linkedin-2020-metadata-architectures, stripe-2024-ledger, uber-2026-payments-platform-10-nam, jet-2018-order-management-workflow, salesforce-2021-inventory-event-sourcing]
---
# Event sourcing và CQRS

## Bài toán
Bảng cập nhật tại chỗ chỉ biết giá trị cuối. Nó không trả lời được vì sao giá trị thành như vậy, không phát hiện được hai bên cùng sửa, và áp nhầm khi event đến sai thứ tự. **Event sourcing** lưu chuỗi thay đổi làm source of truth và tính state từ đó. **CQRS** tách model ghi khỏi model đọc, vì đọc bằng cách dựng lại từ event thì chậm.

Gửi event giữa các service là chuyện khác, nằm ở [[event-driven-va-message-queue]]: một service có thể phát event mà vẫn lưu state như thường.

## Diễn tiến theo thời gian
- **2011 · LMAX (theo lời kể của Fowler):** toàn bộ logic chạy trên một thread trong RAM; độ bền đến từ log event đầu vào, snapshot mỗi đêm, khởi động lại dưới một phút. [[lmax-2011-lmax-architecture]]
- **2016→2026 · Uber:** entity changelog ghi mọi thay đổi số dư, đủ để dựng lại ledger từ đầu. [[uber-2026-payments-platform-10-nam]]
- **2017 · Jet:** journal của workflow engine ghi mọi thay đổi state thành event, dùng để phục hồi, truy vết và sinh regression test. [[jet-2018-order-management-workflow]]
- **2018 · Brainly:** feed lưu event vào PostgreSQL để loại trùng (UUID) và sắp lại thứ tự (timestamp), rồi upsert read model theo version. [[brainly-2018-content-feed-event-sourcing]]
- **2020 · Grab:** fare là chuỗi event trên DynamoDB; optimistic locking theo version, cộng `transactionID` chống trùng khi retry. [[grab-2020-fare-storage-event-sourcing]]
- **2020 · LinkedIn:** thế hệ metadata thứ ba sinh changelog cho mọi thay đổi và dựng search, graph, data lake từ đó; index hỏng thì dựng lại từ log. [[linkedin-2020-metadata-architectures]]
- **2021 · Salesforce:** tồn kho là event log có snapshot; unique constraint trên sequence number chặn hai reservation cùng thắng; version của code đóng vào từng event để replay sau bug. [[salesforce-2021-inventory-event-sourcing]]
- **2024 · Stripe:** Ledger là log bất biến 5 tỉ event mỗi ngày; số dư và phép đo chất lượng đều là phép biến đổi trên log. [[stripe-2024-ledger]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Đánh đổi |
|---|---|---|
| Ai định thứ tự | Một writer (LMAX), version theo entity (Grab), timestamp (Brainly) | Một writer rõ nhất nhưng giới hạn ở một thread; timestamp rẻ nhất nhưng sai khi đồng hồ lệch |
| Xung đột khi ghi | Từ chối để client tính lại (Grab) hay ghi hết rồi sắp lại (Brainly) | Cách đầu cần client hiểu nghiệp vụ; cách sau cần event không phụ thuộc vào state lúc ghi |
| Dựng state lúc nào | Mỗi lần có event (Brainly) hay từ snapshot cộng replay (LMAX) | Dựng lại mỗi lần đơn giản nhưng đắt dần theo số event của entity |
| Đọc từ đâu | Read model riêng (Brainly), nhiều index dẫn xuất (LinkedIn) | Đọc nhanh; read model trễ và phải chống ghi ngược version |

## Quy tắc rút ra
1. **Dùng event sourcing khi lịch sử là yêu cầu nghiệp vụ** (giá cước, tiền, audit), không phải chỉ vì đã có event. [[grab-2020-fare-storage-event-sourcing]] [[stripe-2024-ledger]]
2. **Mỗi event cần định danh và cách sắp thứ tự ngay từ đầu,** vì chống trùng và sắp lại đều dựa vào chúng. [[brainly-2018-content-feed-event-sourcing]]
3. **Read model phải mang version và được kiểm trong cùng câu lệnh ghi,** vì nhiều consumer có thể ghi ngược thứ tự. [[brainly-2018-content-feed-event-sourcing]]
4. **Optimistic locking không thay được idempotency key,** vì lỗi version không cho biết lần trước đã ghi chưa. [[grab-2020-fare-storage-event-sourcing]]
5. **Không gọi dịch vụ ngoài khi áp event;** kết quả bên ngoài phải vào lại hệ như một event. [[lmax-2011-lmax-architecture]]

## Câu hỏi mở
- Chưa có nguồn kể **đổi schema của event cũ**: upcast lúc đọc, viết lại log, hay giữ nhiều version.
- Brainly và Grab không nói có dùng snapshot hay không; chưa rõ entity có bao nhiêu event thì dựng lại mỗi lần là quá đắt.
- Chưa có nguồn kể việc xoá dữ liệu cá nhân khỏi một log bất biến.
- Chưa có nguồn nào kể việc bỏ event sourcing sau khi đã dùng.
- Liên hệ: [[ledger-va-doi-soat-tien]], [[mo-hinh-hoa-du-lieu]], [[giao-dich-phan-tan]], [[stream-processing]]; đọc sâu (trả phí): [[dong-ho-la-mot-dependency]] (khi thứ tự dựa vào timestamp).
