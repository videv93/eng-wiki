---
type: "company"
name: "Mercari"
years: "2019–2022"
sources: 3
---
# Mercari

## Mạch tiến hoá
PaymentService của Merpay (2019) giữ nhất quán thanh toán qua nhiều service bằng cách tự làm ở tầng ứng dụng: chia pha + state machine, idempotency key bắt buộc, bù trừ kiểu TCC, đối soát và fault injection [[mercari-2019-giao-dich-thanh-toan]]. Ba năm sau, monolith PHP còn lại vẫn chạy trên GCE trong khi microservice chạy GKE; một SRE nhúng vào team chuyển nó sang GKE theo phần trăm traffic, xong 2/2022, và đưa SLO thành điều kiện release cho service Item [[mercari-2022-embedded-sre]]. Bài giới thiệu đi kèm (2/2022) giải thích mô hình từ góc nhìn quản lý: SRE tách khỏi Platform, nhúng tạm thời rồi luân chuyển mỗi hai quý, mục tiêu là team tự vận hành được khi SRE rời đi [[mercari-2022-gioi-thieu-embedded-sre]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Thanh toán trong microservices: state machine, idempotency, compensating transaction, reconciliation. | [[mercari-2019-giao-dich-thanh-toan]] |
| 2021 | 4. Điều chỉnh | SRE nhúng vào team sản phẩm: SLO/error budget cho service Item, Istio, chuyển monolith PHP từ GCE sang GKE (1% → 100%, xong 2/2022). | [[mercari-2022-embedded-sre]] |
| 2022 | 3. Quy mô lớn | Bài giới thiệu mô hình SRE nhúng: tách Platform (80%) khỏi SRE (20%), luân chuyển mỗi hai quý, đánh giá bằng khảo sát EM/TL. | [[mercari-2022-gioi-thieu-embedded-sre]] |

## Concept liên quan
- [[giao-dich-phan-tan]]
- [[migration-khong-downtime]]
- [[mo-hinh-to-chuc-sre]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[xu-ly-su-co-va-on-call]]
