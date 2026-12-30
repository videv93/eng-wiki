---
type: concept
name: Deprecation và technical debt
sources: [github-2015-scientist-merge, linkedin-2017-khai-tu-inbox-war, stripe-2017-api-versioning, shopify-2020-strangler-fig, uber-2020-piranha-xoa-flag, zalando-2021-technical-debt, zalando-2021-parallel-run, meta-2023-automating-dead-code-cleanup, meta-2023-automating-product-deprecation, linkedin-2022-versioning-marketing-api, stripe-2020-payment-api-10-nam, zalando-2022-graphql-persisted-queries]
---
# Deprecation và technical debt

## Bài toán
Thêm code thì có người đòi, bỏ code thì không. Flag cũ, endpoint cũ, class quá to vẫn chạy được, nên việc dọn luôn thua tính năng mới. Đến lúc muốn dọn thì người viết đã nghỉ, và không ai chắc còn nơi nào đang dùng. Có hai câu hỏi: **làm sao bỏ mà không hỏng**, và **làm sao để việc bỏ thật sự xảy ra**.

## Diễn tiến theo thời gian
- **2015 · GitHub:** Scientist chạy code cũ và mới trên cùng request, thay phần merge trong năm ngày. [[github-2015-scientist-merge]]
- **2017 · LinkedIn:** tắt một service từ năm 2009 theo từng endpoint, mất gần bốn tháng. [[linkedin-2017-khai-tu-inbox-war]]
- **2017 · Stripe:** không bỏ phiên bản API cũ, mà gói từng khác biệt vào module chuyển đổi. [[stripe-2017-api-versioning]]
- **2018→2020 · Stripe:** PaymentIntents thay Charges: mỗi lần trả vẫn sinh một `Charge` để phần báo cáo của khách không gãy. [[stripe-2020-payment-api-10-nam]]
- **2020 · Shopify:** strangler fig rút dần một class 3.000 dòng, mỗi bước quay lại được. [[shopify-2020-strangler-fig]]
- **2020 · Uber:** Piranha tự sinh diff xoá flag hết hạn, đã xoá khoảng 2.000 flag. [[uber-2020-piranha-xoa-flag]]
- **2021 · Zalando:** dọn nợ thành phiên trực hằng tuần, backlog ngừng tăng sau hai tuần. [[zalando-2021-technical-debt]]
- **2021 · Zalando:** chạy song song service cũ và mới rồi so kết quả. [[zalando-2021-parallel-run]]
- **2022 · LinkedIn:** từ breaking change gần như hằng tháng sang phiên bản, để đối tác tự chọn lúc nâng cấp. [[linkedin-2022-versioning-marketing-api]]
- **2022 · Zalando:** mọi query phải đăng ký, nên biết chắc field nào không còn ai dùng. [[zalando-2022-graphql-persisted-queries]]
- **2023 · Meta:** tìm và xoá code chết hằng ngày từ dependency graph cộng tín hiệu lúc chạy. [[meta-2023-automating-dead-code-cleanup]]
- **2023 · Meta:** SCARF tính thứ tự xoá an toàn cho cả một product. [[meta-2023-automating-product-deprecation]]

## Các lựa chọn và đánh đổi
| Cách | Hợp khi | Cái giá | Nguồn |
|---|---|---|---|
| Chạy song song và so | Thay logic mà hành vi phải giữ nguyên | Chạy hai lần; khó với lệnh ghi | [[github-2015-scientist-merge]] [[zalando-2021-parallel-run]] |
| Strangler fig | Tách dần dữ liệu và code khỏi khối lớn | Một thời gian có hai nơi giữ dữ liệu | [[shopify-2020-strangler-fig]] |
| Tắt từng endpoint | Service cũ còn vài nơi gọi | Phần đuôi ít traffic rất khó tìm | [[linkedin-2017-khai-tu-inbox-war]] |
| Tự động sinh diff xoá | Một kiểu nợ lặp lại nhiều lần | Phải có mẫu code cố định, người duyệt | [[uber-2020-piranha-xoa-flag]] [[meta-2023-automating-dead-code-cleanup]] |
| Giữ lại sau transformation layer | Bên gọi nằm ngoài công ty | Nuôi mãi các module cũ | [[stripe-2017-api-versioning]] |

## Quy tắc rút ra
1. **Gom nơi gọi vào một interface trước khi đổi bên trong.** [[shopify-2020-strangler-fig]]
2. **Tìm người dùng bằng traffic thật, tách nhỏ.** Phân tích tĩnh và số trung bình đều sót. [[linkedin-2017-khai-tu-inbox-war]] [[meta-2023-automating-product-deprecation]]
3. **Việc dọn phải có chủ và có lịch,** dù là người hay pipeline. [[zalando-2021-technical-debt]] [[uber-2020-piranha-xoa-flag]]
4. **Xoá bản cũ ngay khi xong.** Code chết vẫn làm người sau mất thời gian. [[linkedin-2017-khai-tu-inbox-war]] [[github-2015-scientist-merge]]
5. **Thay đổi nhỏ thì có người chịu nâng cấp.** [[stripe-2017-api-versioning]]

## Câu hỏi mở
- Chưa có nguồn nào đo năng suất trước và sau khi dọn nợ.
- Stripe dự tính bỏ các phiên bản API cũ nhất nhưng bài chưa nói làm thế nào.
- Liên hệ: [[migration-khong-downtime]], [[feature-flag-va-dynamic-config]], [[monolith-va-microservices]], [[quan-ly-fleet-va-migrate-code]].
- Liên hệ: [[rpc-va-schema-evolution]] (đổi API mà vẫn giữ bản cũ).
