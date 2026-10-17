---
type: "company"
name: "SoundCloud"
years: "2016–2021"
sources: 4
---
# SoundCloud

## Mạch tiến hoá
Năm 2013 SoundCloud rời mô hình một Public API cho mọi client, tách monolith thành microservice và khai sinh pattern BFF; đến 2021 có vài chục BFF dùng chung thư viện edge, nhưng logic tích hợp và phân quyền bị nhân bản ở từng BFF [[soundcloud-2021-bff]]. Từ 2019 họ thêm tầng Value-Added Service, một điểm vào chuẩn cho mỗi aggregate (Tracks 2019, Playlists 2020) [[soundcloud-2021-value-added-services]]. Khi VAS phình to, họ thêm partial response, command, rồi tách thành Domain Gateway cho từng domain [[soundcloud-2021-domain-gateway]]. Ở tầng RPC, circuit breaker được làm lại trên Finagle để theo từng instance và tỉ lệ lỗi (khoảng 2016) [[soundcloud-2016-lessons-in-resilience]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2013 | 2. Tăng trưởng | Bỏ một Public API dùng chung; monolith → microservices; khai sinh BFF cho từng loại client. | [[soundcloud-2021-bff]] |
| 2016 | 3. Quy mô lớn | Circuit breaker từ n lỗi liên tiếp cho cả service sang tỉ lệ trong cửa sổ, theo từng instance (Finagle). | [[soundcloud-2016-lessons-in-resilience]] |
| 2019 | 3. Quy mô lớn | Tracks VAS (2019), Playlists VAS (2020): gom fetch + phân quyền khỏi các BFF; chuyển hơn 50 endpoint. | [[soundcloud-2021-value-added-services]] |
| 2021 | 4. Điều chỉnh | VAS thêm partial response (FieldMask), command; tách thành Domain Gateway theo domain. | [[soundcloud-2021-domain-gateway]] |

## Concept liên quan
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
