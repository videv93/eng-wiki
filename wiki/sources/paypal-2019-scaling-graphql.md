---
type: "source"
company: "PayPal"
year: 2019
year_note: "Bản tải về không ghi ngày; kết quả tìm kiếm trên Medium ghi 30/10/2019."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://medium.com/paypal-tech/scaling-graphql-at-paypal-b5b5ac098810"
tags: "GraphQL, BFF, Apollo, Schema stitching, Federation"
concepts: ["api-design-va-graphql", "api-gateway-va-bff"]
fulltext: true
---
# GraphQL lan ra 50 sản phẩm: phần khó là người, không phải server (PayPal, 2019)

**[[paypal]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://medium.com/paypal-tech/scaling-graphql-at-paypal-b5b5ac098810)

> Theo PayPal, 2019.

## Bối cảnh
Ở PayPal, mỗi team sản phẩm tự viết một BFF: gọi 5 tới 15 service, bỏ đi 95% dữ liệu, sắp xếp phần còn lại. Nhiều team viết lại cùng một thứ. Sau thành công ở trang Checkout, trong một năm GraphQL lan ra 50 sản phẩm, trong khi chưa có hạ tầng, công cụ hay đào tạo.

## Những gì họ học được
**Đừng hứa về tốc độ.** GraphQL đặt trên REST có sẵn thì chỉ nhanh bằng service REST chậm nhất. Lợi ích chắc chắn là trải nghiệm của developer.

**Đặt nó ở rìa.** Lúc đầu họ muốn GraphQL khắp nơi, tới tận database. Nhưng không thể dừng cả công ty để đổi. GraphQL hợp với chỗ gom dữ liệu cho sản phẩm; service lõi vẫn là REST.

**Phân quyền nằm trong schema.** Họ đổi ba lần: chặn cả schema, rồi bọc từng resolver, cuối cùng dùng directive trên field. Cách cuối cho người không biết JavaScript cũng review được.

**Biết client nào dùng field nào** thì báo trước được khi bỏ field. Thay đổi nhỏ và báo sớm được làm theo nhanh hơn một đợt migration lớn.

**Mua công cụ.** Không có team hạ tầng GraphQL, họ ước tính tự làm mất 12 tới 18 tháng, nên mua của Apollo.

## Phần chưa giải được: ghép thành một graph
| Cách | Vướng ở đâu |
|---|---|
| Schema stitching | Gateway giữ code nối mà người giữ gateway không hiểu quan hệ giữa các type |
| Federation | Lúc đó còn mới; cần các team chịu ngồi lại với nhau |
| Module dùng chung trong process | Vẫn còn nhiều endpoint giống nhau, không bớt server |

Văn hoá thử nhanh khiến ít team muốn chậm lại để thống nhất. Theo bài, đây là vấn đề khó nhất. Họ cũng chưa đo được năng suất tăng bao nhiêu để thuyết phục lãnh đạo.

## Bài học cho SWE
- Khi giới thiệu GraphQL thì hứa về cách làm việc, đừng hứa latency (vì phía sau vẫn là các service cũ).
- Khi kiểm quyền theo field thì khai báo trong schema (vì quyền giấu trong code thì ít người review được).

## Liên quan
- [[api-design-va-graphql]] · [[api-gateway-va-bff]]
- [[zalando-2021-graphql-ubff]] · [[netflix-2020-graphql-federation]]
