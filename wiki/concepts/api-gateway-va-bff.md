---
type: concept
name: API gateway và BFF
sources: [soundcloud-2021-bff, soundcloud-2021-value-added-services, soundcloud-2021-domain-gateway, netflix-2020-graphql-federation, zalando-2021-graphql-ubff, uber-2021-scale-api-gateway, dream11-2021-graphql-at-scale, tinder-2022-api-gateway, canva-2024-su-co-api-gateway, canva-2021-rsocket-gateway, stripe-2017-api-versioning, cloudflare-2025-audit-log-tu-dong, uber-2021-kien-truc-api-gateway, linkedin-2022-versioning-marketing-api, paypal-2019-scaling-graphql, linkedin-2023-graphql-khong-gateway, trivago-2026-graphql-gateway-noi-bo, snap-2020-service-mesh-multicloud]
---
# API gateway và BFF

## Bài toán
Mọi app cần một cửa vào: xác thực, rate limiting, gom dữ liệu từ nhiều service. Câu hỏi không phải "có gateway không" mà là **ai sở hữu nó và logic nào được ở trong đó**. Một cửa chung thì nhất quán nhưng mọi team phải xếp hàng; nhiều cửa riêng thì nhanh nhưng logic bị chép và lệch.

## Diễn tiến theo thời gian
- **2013→2021 · SoundCloud:** mỗi loại client một BFF, xây trên thư viện edge dùng chung; logic phân quyền dần bị chép ở từng BFF. [[soundcloud-2021-bff]]
- **2017→2021 · Dream11:** một tầng GraphQL trước mọi microservice; thành service đắt nhất, chung kết IPL 2020 cần 13.000 instance. [[dream11-2021-graphql-at-scale]]
- **2017 · Stripe:** response tạo theo phiên bản hiện tại rồi áp lùi từng module tới phiên bản đã ghim của khách. [[stripe-2017-api-versioning]]
- **2018→2021 · Zalando:** gom nhiều BFF về một GraphQL chung, cấm logic nghiệp vụ, tách deploy cho web và app. [[zalando-2021-graphql-ubff]]
- **2019 · Netflix:** một graph tập trung biến đội giữ nó thành bottleneck, nên chia graph cho từng đội domain bằng federation. [[netflix-2020-graphql-federation]]
- **2019→2020 · SoundCloud:** đưa logic trùng lặp ở BFF xuống một service cho mỗi aggregate. [[soundcloud-2021-value-added-services]]
- **2019 · PayPal:** GraphQL thay các BFF tự viết ở 50 sản phẩm; hợp ở rìa, không xuống service lõi. [[paypal-2019-scaling-graphql]]
- **2020→2026 · trivago:** gateway nội bộ tự sinh schema từ OpenAPI, gRPC và MySQL, giữ mỏng và để business logic ở service phía sau. [[trivago-2026-graphql-gateway-noi-bo]]
- **2020 · Snap:** gateway là chỗ duy nhất lộ ra internet mỗi region, chạy cùng image Envoy với service bên trong. [[snap-2020-service-mesh-multicloud]]
- **2021 · SoundCloud:** khi service đó phục vụ nhiều domain thì tách thành gateway theo domain. [[soundcloud-2021-domain-gateway]]
- **2021 · Uber:** hơn 1.500 endpoint trong một gateway sinh từ config; nghẽn ở build và merge conflict, không ở traffic. [[uber-2021-scale-api-gateway]]
- **2021 · Canva:** gateway cho connection dài phải biết từng máy backend và tự đóng dần connection khi deploy. [[canva-2021-rsocket-gateway]]
- **2021 · Uber:** Edge Gateway: khai báo trên UI, sinh thành code Go; mỗi request qua protocol manager, middleware, handler, client. Rate limit phải chuyển ra config store để khỏi deploy lại. [[uber-2021-kien-truc-api-gateway]]
- **2022 · Tinder:** framework chung, mỗi team một instance dựng bằng cấu hình. [[tinder-2022-api-gateway]]
- **2022 · LinkedIn:** gateway đọc phiên bản trong header và ánh xạ sang resource nội bộ; mỗi sản phẩm API có một mid-tier. [[linkedin-2022-versioning-marketing-api]]
- **2023 · LinkedIn:** không dựng gateway GraphQL; endpoint nằm trong từng service frontend, traffic layer chuyển query theo field gốc. [[linkedin-2023-graphql-khong-gateway]]
- **2024 · Canva:** 1,5 triệu request/giây dồn vào gateway cùng lúc; mọi task chết trong hai phút và cả site ngừng. [[canva-2024-su-co-api-gateway]]
- **2025 · Cloudflare:** gateway stream request sang một Worker để ghi audit log tự động, trường nhạy cảm bị xoá theo OpenAPI schema. [[cloudflare-2025-audit-log-tu-dong]]

## Các lựa chọn và đánh đổi
| Mô hình | Được | Mất | Nguồn |
|---|---|---|---|
| Một BFF mỗi client | Team client tự chủ, lỗi khoanh trong một BFF | Logic chép và lệch nhau | [[soundcloud-2021-bff]] |
| Một BFF chung | Mọi client thấy cùng dữ liệu | Có thể thành god component | [[zalando-2021-graphql-ubff]] |
| Một graph, nhiều team sở hữu | Nhất quán mà không cần đội trung gian | Cần registry kiểm schema, thêm một chặng | [[netflix-2020-graphql-federation]] |
| Một binary sinh từ config | Vận hành một chỗ | Build và merge là bottleneck | [[uber-2021-scale-api-gateway]] |
| Framework chung, instance riêng | Chính sách chung, scale và deploy riêng | Nhiều instance phải vận hành | [[tinder-2022-api-gateway]] |

## Quy tắc rút ra
1. **Logic nghiệp vụ và phân quyền ở dưới gateway.** Cả SoundCloud lẫn Zalando thấy dữ liệu lệch khi logic nằm trong BFF. [[soundcloud-2021-value-added-services]] [[zalando-2021-graphql-ubff]]
2. **Theo dõi thời gian để một thay đổi vào được gateway,** vì nghẽn về tổ chức tới trước nghẽn về tải. [[uber-2021-scale-api-gateway]] [[netflix-2020-graphql-federation]]
3. **Phần chung là thư viện hay framework, không nhất thiết là một process.** [[soundcloud-2021-bff]] [[tinder-2022-api-gateway]]
4. **Chia deployment để khoanh lỗi,** kể cả khi code chung. [[zalando-2021-graphql-ubff]]
5. **Gateway phải biết từ chối tải.** Nó hỏng là mọi thứ hỏng. [[canva-2024-su-co-api-gateway]]
6. **Sinh code cho gateway thì để phần hay đổi (rate limit) ở config động,** và chỉ giải mã payload khi thật sự phải đổi giao thức. [[uber-2021-kien-truc-api-gateway]]

## Câu hỏi mở
- Hai hướng ngược nhau cùng giai đoạn: Netflix chia một graph cho nhiều service, Zalando gom nhiều BFF về một service. Chưa có nguồn nêu ngưỡng số team để chọn bên nào.
- Uber không nêu thời gian build sau khi sửa.
- Chưa có nguồn đo latency do gateway thêm vào ở nhiều mô hình khác nhau; Netflix chỉ nêu khoảng 10 ms cho trường hợp xấu nhất của federation.
- Liên hệ: [[monolith-va-microservices]], [[load-shedding-va-backpressure]], [[xac-thuc-va-phan-quyen]], [[kien-truc-frontend]].
- Liên hệ: [[rpc-va-schema-evolution]] (phiên bản API và đổi hợp đồng).
- Liên hệ: [[api-design-va-graphql]] (thiết kế API và GraphQL).
- Liên hệ: [[service-mesh-va-load-balancing]] (traffic giữa các service: mesh và load balancing).
