---
type: concept
name: API design và GraphQL
sources: [meta-2015-graphql, stripe-2017-api-versioning, slack-2017-api-pagination, meta-2017-relay-modern, dream11-2021-graphql-at-scale, zalando-2021-graphql-ubff, netflix-2020-graphql-federation, paypal-2019-scaling-graphql, shopify-2019-idempotency-graphql, stripe-2020-payment-api-10-nam, trivago-2026-graphql-gateway-noi-bo, zalando-2022-graphql-persisted-queries, allegro-2022-graphql-performance, linkedin-2022-versioning-marketing-api, linkedin-2023-graphql-khong-gateway, airbnb-2025-viaduct-nam-nam, shopify-2026-graphql-breadth-first]
---
# API design và GraphQL

## Bài toán
API là lời hứa với người khác. Thêm thì dễ, sửa hay bỏ thì gãy code của họ. Hai câu hỏi lặp lại ở mọi công ty: thiết kế sao cho về sau còn sửa được, và khi client muốn tự chọn dữ liệu (GraphQL) thì **ai trả giá** cho sự linh hoạt đó.

GraphQL gom nhiều endpoint thành một graph. Client nhẹ đi, còn server phải lo query đắt, đo đạc, cache và quyền sở hữu schema.

## Diễn tiến theo thời gian
- **2015 · Facebook:** công bố GraphQL, vốn dùng cho app từ 2012: client khai field, server chỉ thêm và deprecate, nên ba năm app chạy trên một phiên bản API. [[meta-2015-graphql]]
- **2017 · Stripe:** phiên bản theo ngày; code chính chỉ biết bản mới nhất, module nhỏ đổi lùi về bản cũ. [[stripe-2017-api-versioning]]
- **2017 · Slack:** phân trang bằng cursor opaque, nên mỗi endpoint đổi được cách lấy dữ liệu mà không đổi API. [[slack-2017-api-pagination]]
- **2017 · Facebook:** Relay Modern dựng sẵn query lúc build, app chỉ gửi ID. [[meta-2017-relay-modern]]
- **2017→2021 · Dream11:** layer GraphQL trước mọi microservice thành service đắt nhất, với 13.000 instance lúc cao điểm. [[dream11-2021-graphql-at-scale]]
- **2018→2021 · Zalando:** một GraphQL chung thay nhiều BFF, cấm business logic trong đó. [[zalando-2021-graphql-ubff]]
- **2019 · Netflix:** graph tập trung làm team giữ nó thành bottleneck; chuyển sang federation, mỗi team domain giữ phần của mình. [[netflix-2020-graphql-federation]]
- **2019 · PayPal:** 50 sản phẩm dùng GraphQL trong một năm; ghép thành một graph là phần khó nhất. [[paypal-2019-scaling-graphql]]
- **2019 · Shopify:** idempotency key đặt ngay trong mutation. [[shopify-2019-idempotency-graphql]]
- **2020 · Stripe:** bỏ khái niệm sinh ra cho thẻ, thiết kế lại API thanh toán quanh một state machine; đưa ra ngoài mất gần hai năm. [[stripe-2020-payment-api-10-nam]]
- **2020→2026 · trivago:** gateway tự sinh schema từ hơn 15 nguồn nội bộ; điều tiếc nhất là không có schema registry từ đầu. [[trivago-2026-graphql-gateway-noi-bo]]
- **2022 · Zalando:** production chỉ nhận query đã đăng ký; field mang dấu `@draft` tới khi ổn định. [[zalando-2022-graphql-persisted-queries]]
- **2022 · Allegro:** p95 của một endpoint không nói gì; đo theo query và resolver, bỏ gần hết cache. [[allegro-2022-graphql-performance]]
- **2022 · LinkedIn:** API đối tác có phiên bản, tách khỏi model nội bộ bằng mid-tier. [[linkedin-2022-versioning-marketing-api]]
- **2023 · LinkedIn:** GraphQL không gateway: mọi service frontend chạy được mọi query, traffic layer chuyển theo field gốc. [[linkedin-2023-graphql-khong-gateway]]
- **2025 · Airbnb:** Viaduct chứa luôn business logic của hơn 130 team; phải tách lại engine khỏi API cho developer. [[airbnb-2025-viaduct-nam-nam]]
- **2026 · Shopify:** engine chạy theo chiều rộng, mỗi field một lần cho cả danh sách; CPU nhanh hơn khoảng 15 lần trong benchmark. [[shopify-2026-graphql-breadth-first]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Phân trang offset | Nhảy trang, biết tổng số | Càng xa càng chậm, dễ trùng hoặc sót | [[slack-2017-api-pagination]] |
| Phân trang cursor | Ổn định, dùng được index | Chỉ đi tới, không có tổng số | [[slack-2017-api-pagination]] |
| Một server GraphQL chung | Dữ liệu thống nhất, công cụ một chỗ | Rủi ro dồn vào một service | [[zalando-2021-graphql-ubff]] |
| Federation | Team domain giữ schema của mình | Cần registry và gateway, thêm một chặng | [[netflix-2020-graphql-federation]] |
| Endpoint nằm trong từng service | Không thêm chặng, không có single point of failure | Mỗi query một field gốc | [[linkedin-2023-graphql-khong-gateway]] |
| Business logic trong server GraphQL | Team khỏi vận hành service riêng | Ranh giới framework khó giữ, build nặng | [[airbnb-2025-viaduct-nam-nam]] |
| Tự sinh schema từ API có sẵn | Service phía sau không phải sửa | Graph phẳng; API đổi mà không ai báo | [[trivago-2026-graphql-gateway-noi-bo]] |

## Quy tắc rút ra
1. **Client của mình thì chỉ cho chạy query đã đăng ký.** Chặn được query đắt và biết field nào còn dùng. [[linkedin-2023-graphql-khong-gateway]] [[zalando-2022-graphql-persisted-queries]] [[meta-2017-relay-modern]]
2. **Giấu cách làm sau giá trị opaque.** [[slack-2017-api-pagination]]
3. **Khái niệm đầu tiên thường đúng cho ca đầu tiên thôi.** Ca mới cứ phải thêm ngoại lệ thì thiết kế lại. [[stripe-2020-payment-api-10-nam]]
4. **Có registry kiểm tương thích trước khi có nhiều team.** [[netflix-2020-graphql-federation]] [[trivago-2026-graphql-gateway-noi-bo]]
5. **Đo theo query, không theo endpoint.** [[allegro-2022-graphql-performance]] [[dream11-2021-graphql-at-scale]]
6. **Batching I/O chưa đủ.** Số lần gọi resolver cũng là chi phí. [[shopify-2026-graphql-breadth-first]]
7. **Thay API thì giữ đường cho người đọc dữ liệu cũ.** [[stripe-2020-payment-api-10-nam]]

## Câu hỏi mở
- Zalando cấm business logic trong server GraphQL, Airbnb mời vào. Cả hai đều kể là chạy tốt; chưa có nguồn so hai cách trên cùng một quy mô.
- LinkedIn bỏ gateway để bớt một chặng, Netflix đo gateway thêm khoảng 10 ms lúc xấu nhất. LinkedIn không nêu số đo nên chưa so được.
- Liên hệ: [[rpc-va-schema-evolution]], [[api-gateway-va-bff]], [[batching-va-round-trip]], [[deprecation-va-technical-debt]], [[kien-truc-frontend]].
