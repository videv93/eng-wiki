---
type: concept
name: Ledger và đối soát tiền
sources: [airbnb-2017-financial-reporting, uber-2026-payments-platform-10-nam, mercari-2019-giao-dich-thanh-toan, uber-2026-xu-ly-tai-khoan-thanh-toan, stripe-2024-ledger, uber-2024-accounting-data-testing, tigerbeetle-2024-transaction-processing, stripe-2026-stripe-credits, shopify-2019-idempotency-graphql, uber-2024-ledgerstore-index, uber-2024-dynamodb-sang-ledgerstore, monzo-2025-stand-in-thanh-toan, uber-2021-dynamodb-sang-docstore]
---
# Ledger và đối soát tiền

## Bài toán
Hệ xử lý tiền phải trả lời được ba câu bất cứ lúc nào: tiền đang ở đâu, vì sao số dư là con số này, và có đồng nào biến mất hay tự sinh ra không. Khó vì dòng tiền đi qua nhiều service và đối tác, mỗi nơi có thể trễ, trùng, sai thứ tự hoặc gửi báo cáo hỏng.

Trang này nói về **cách ghi sổ và cách chứng minh sổ đúng**. Việc giữ nhiều service nhất quán khi có timeout nằm ở [[giao-dich-phan-tan]].

## Diễn tiến theo thời gian
- **2012→2017 · Airbnb:** bản đầu dùng trigger MySQL và ETL SQL chạy đêm, cuối đời mất hơn 24 giờ; hệ mới chạy Spark biến event thành subledger theo kế toán kép, còn 4–5 giờ (3/2017). [[airbnb-2017-financial-reporting]]
- **2016→2026 · Uber:** Gulfstream ghi money order bất biến, kiểm tổng bằng 0 trước khi commit; kho lưu trữ đã đổi nhưng ba model lõi (money order, ledger, changelog) giữ nguyên mười năm. [[uber-2026-payments-platform-10-nam]]
- **2019 · Mercari:** mỗi giao dịch là một state machine; đối soát với service phía dưới, với kế toán và với hệ số dư là phần bắt buộc của thiết kế. [[mercari-2019-giao-dich-thanh-toan]]
- **2019 · Shopify:** Payment Service chọn API idempotent thay vì đối soát, vì mỗi nhà cung cấp mới lại cần code đối soát mới. [[shopify-2019-idempotency-graphql]]
- **2021 · Uber:** sổ cái đóng theo cửa sổ 30 phút, bốn checksum từ bảng và change stream ở hai region phải khớp. [[uber-2021-dynamodb-sang-docstore]]
- **2023→2026 · Uber:** tài khoản nóng vượt trần 3–4 cập nhật/giây; gom thao tác trong cửa sổ 250 ms, đọc một lần và ghi một lần, đạt trên 30 thao tác/giây mỗi tài khoản. [[uber-2026-xu-ly-tai-khoan-thanh-toan]]
- **2024 · Stripe:** Ledger ghi 5 tỉ event mỗi ngày từ nhiều hệ, dùng bút toán kép để kiểm các hệ đó: account trung gian phải về 0. [[stripe-2024-ledger]]
- **2024 · Uber:** thay đổi logic kế toán qua replay test, UAT của team kế toán, shadow so chênh lệch tiền, canary, rồi completeness check; hệ ghi khoảng 1,5 tỉ journal entry mỗi ngày. [[uber-2024-accounting-data-testing]]
- **2024 · TigerBeetle (nhà cung cấp):** row lock giữ qua network đặt trần throughput cho tài khoản nóng; database này coi debit/credit là primitive và gom tới 8.000 giao dịch mỗi request. [[tigerbeetle-2024-transaction-processing]]
- **2024 · Uber:** hơn 2 nghìn tỉ index cho sổ cái bất biến; index của khoản giữ tiền phải strongly consistent để không trừ hai lần. [[uber-2024-ledgerstore-index]]
- **2024 · Uber:** chuyển hơn một nghìn tỉ bản ghi sổ cái trong hai năm, đặt trước cả mức đúng tối thiểu lẫn mức trên. [[uber-2024-dynamodb-sang-ledgerstore]]
- **2025 · Monzo:** hệ dự phòng phát advice cho từng thanh toán; hệ chính áp dụng nguyên quyết định, chấp nhận tới sai thứ tự. [[monzo-2025-stand-in-thanh-toan]]
- **2026 · Stripe:** credit là tài khoản chỉ có trên sổ; nền tảng chặn mọi chuyển giá trị giữa tài khoản logic và tài khoản thật. [[stripe-2026-stripe-credits]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Đánh đổi |
|---|---|---|
| Sửa sai thế nào | Ghi event điều chỉnh ([[uber-2026-payments-platform-10-nam]]), đảo rồi xử lý lại ([[stripe-2024-ledger]]), unbook rồi rebook ([[airbnb-2017-financial-reporting]]) | Audit trail sạch; cần công cụ riêng để sửa ở quy mô lớn |
| Kiểm lúc nào | Trước commit (Uber: tổng bằng 0) hay sau khi ghi (Stripe: clearing) | Trước commit chặn được lỗi trong một hệ; sau khi ghi bắt được lỗi giữa nhiều hệ và đối tác |
| Tài khoản nóng | Gom batch ([[uber-2026-xu-ly-tai-khoan-thanh-toan]]) hay engine chuyên cho debit/credit ([[tigerbeetle-2024-transaction-processing]]) | Thêm latency của cửa sổ gom; hoặc thêm một database phải vận hành |
| Kho số dư | Một dòng mỗi entity, strong consistency (Uber) | Chia nhỏ dòng thì phá khái niệm một số dư |

Hai cách kiểm trong bảng bổ sung cho nhau (nhận định của wiki): tổng bằng 0 chỉ nói từng bút toán cân, không nói mọi bút toán cần có đã tới.

## Quy tắc rút ra
1. **Chỉ thêm, không sửa,** vì sửa tại chỗ làm mất câu trả lời "vì sao số dư là con số này". [[uber-2026-payments-platform-10-nam]] [[stripe-2024-ledger]]
2. **Cho mỗi bước của dòng tiền một account trung gian phải về 0,** vì thiếu, trễ hay sai ID đều hiện thành số dư còn lại. [[stripe-2024-ledger]]
3. **Đo riêng đúng, đủ và kịp.** Mỗi event nhận vào phải tìm được ở một kết cục: ghi sổ, bị lọc hoặc lỗi. [[stripe-2024-ledger]] [[uber-2024-accounting-data-testing]]
4. **Khi đổi logic thì so bằng tiền theo chiều nghiệp vụ, có ngưỡng,** vì so từng dòng chìm trong khác biệt chủ ý. [[uber-2024-accounting-data-testing]]
5. **Tách logic kế toán khỏi logic sản phẩm,** để sản phẩm mới chỉ thêm một handler hay một loại order. [[airbnb-2017-financial-reporting]] [[uber-2026-payments-platform-10-nam]]
6. **Thêm tài khoản "ảo" thì chặn nó chạm tiền thật ở nền tảng,** đừng trông vào từng caller. [[stripe-2026-stripe-credits]]

## Câu hỏi mở
- Chưa có nguồn kể một incident làm lệch sổ thật: phát hiện sau bao lâu, sửa thế nào, mất bao nhiêu.
- Stripe và Uber đều không nêu chi phí lưu trữ của log giữ vĩnh viễn, hay cách rút gọn nó.
- Đối soát với ngân hàng (file trễ, sai định dạng) mới chỉ được nhắc, chưa có bài mô tả cơ chế khớp lệnh.
- Liên hệ: [[event-sourcing-va-cqrs]] (ledger là một dạng log bất biến), [[batching-va-round-trip]] và [[hot-partition-va-thundering-herd]] (tài khoản nóng), [[kiem-thu-do-tin-cay]].
- Liên hệ: [[idempotency-va-dedup]] (không trừ tiền hai lần).
