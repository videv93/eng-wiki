---
type: "source"
company: "Stripe"
year: 2017
year_note: "Ngày đăng 2017-08-05 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://stripe.com/blog/api-versioning"
tags: "API versioning, Backward compatibility, Version pinning, Changelog"
concepts: ["deprecation-va-technical-debt", "api-gateway-va-bff", "rpc-va-schema-evolution", "api-design-va-graphql"]
fulltext: true
---
# Stripe giữ mọi phiên bản API từ 2011 mà code chính vẫn sạch (Stripe, 2017)

**[[stripe]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://stripe.com/blog/api-versioning)

> Theo Stripe, 2017.

## Bối cảnh
Đổi tên một field trong API là làm hỏng code của khách. Từ 2011 tới 2017, Stripe có gần một trăm breaking change, mà vẫn chạy được mọi phiên bản cũ.

## Vì sao không dùng v1, v2, v3
Mỗi lần nhảy phiên bản lớn, khách gần như phải tích hợp lại. Nhiều người sẽ không làm, và nhà cung cấp phải chọn giữa bỏ rơi họ hoặc nuôi cả hệ cũ.

## Thay đổi chính
Phiên bản được đặt theo **ngày**, mỗi bản chỉ đổi vài thứ. Lần gọi API đầu tiên ghim tài khoản vào bản mới nhất lúc đó. Muốn thử bản khác thì gửi một header.

Bên trong, mỗi thay đổi là một module nhỏ: mô tả, phép biến đổi từ mới về cũ, và loại object bị ảnh hưởng.

## Một response
1. Code chính tạo object theo phiên bản **hiện tại**, không biết gì về bản cũ.
2. API xác định phiên bản đích từ header, từ ứng dụng OAuth hoặc từ bản đã ghim.
3. API đi ngược thời gian, áp từng module cho tới khi đến phiên bản đó.

## Vì sao cách này rẻ
Mỗi module chỉ cần đúng với bản ngay sau nó, nên thêm thay đổi mới không phải sửa module cũ. Từ mô tả trong module, Stripe cũng sinh changelog và tài liệu riêng theo phiên bản của từng khách.

## Cái giá
- Thay đổi có tác dụng phụ không gói được vào module, để lại câu kiểm tra phiên bản rải trong code. Stripe tránh loại này.
- Mỗi phiên bản vẫn là code phải hiểu và giữ. Vì vậy mọi thay đổi API đều qua một vòng review nhẹ, để ít phải sửa về sau. Stripe cũng dự tính có ngày bỏ các bản cũ nhất.

## Bài học cho SWE
- Khi phải giữ tương thích thì dồn khác biệt vào transformation layer ở rìa (vì nằm trong logic chính thì mỗi tính năng mới đều phải nghĩ tới bản cũ).
- Khi phát hành breaking change thì chia nhỏ (vì bước nâng cấp nhỏ mới có người chịu làm).

## Liên quan
- [[rpc-va-schema-evolution]]
- [[api-design-va-graphql]]
- [[deprecation-va-technical-debt]] · [[api-gateway-va-bff]]
- [[shopify-2020-strangler-fig]] (dọn được code cũ khi mọi nơi gọi đều nằm trong tay mình)
