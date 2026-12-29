---
type: "company"
name: "SoundCloud"
years: "2014–2021"
sources: 10
---
# SoundCloud

## Mạch tiến hoá
Năm 2013 SoundCloud rời mô hình một Public API cho mọi client, tách monolith thành microservice và khai sinh pattern BFF; đến 2021 có vài chục BFF dùng chung thư viện edge, nhưng logic tích hợp và phân quyền bị nhân bản ở từng BFF [[soundcloud-2021-bff]]. Từ 2019 họ thêm tầng Value-Added Service, một điểm vào chuẩn cho mỗi aggregate (Tracks 2019, Playlists 2020) [[soundcloud-2021-value-added-services]]. Khi VAS phình to, họ thêm partial response, command, rồi tách thành Domain Gateway cho từng domain [[soundcloud-2021-domain-gateway]]. Ở tầng RPC, circuit breaker được làm lại trên Finagle để theo từng instance và tỉ lệ lỗi (khoảng 2016) [[soundcloud-2016-lessons-in-resilience]]. Ở data layer, năm 2014 stream được dựng lại theo fan-in on read với Roshi, một kho CRDT tự viết trên Redis [[soundcloud-2014-roshi]]; năm 2018 hệ đếm lượt nghe vẫn giữ Lambda Architecture trên Cassandra sau khi thử nhiều phương án khác [[soundcloud-2018-keeping-counts-in-sync]]. Năm 2019 họ chuyển alert sang SLO: page theo tốc độ đốt error budget đo ở tầng HAProxy, định tuyến tới team sở hữu bằng cấu hình sinh tự động [[soundcloud-2019-alert-theo-slo]]. Cùng năm 2019, đội Android sửa từng nguyên nhân làm remote build cache không trúng giữa CI và máy developer [[soundcloud-2019-gradle-cache-miss-phan-1]] [[soundcloud-2019-gradle-cache-miss-phan-2]]. Năm 2021, cách tổ chức on-call được tổng kết: tự nguyện, trả phí, rotation nhiều team cỡ khoảng mười người [[soundcloud-2021-on-call-lanh-manh]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2013 | 2. Tăng trưởng | Bỏ một Public API dùng chung; monolith → microservices; khai sinh BFF cho từng loại client. | [[soundcloud-2021-bff]] |
| 2014 | 2. Tăng trưởng | Stream từ fan-out on write trên Cassandra sang fan-in on read; Roshi (CRDT trên Redis ZSET). | [[soundcloud-2014-roshi]] |
| 2016 | 3. Quy mô lớn | Circuit breaker từ n lỗi liên tiếp cho cả service sang tỉ lệ trong cửa sổ, theo từng instance (Finagle). | [[soundcloud-2016-lessons-in-resilience]] |
| 2018 | 3. Quy mô lớn | Bộ đếm lượt nghe: Lambda Architecture tăng dần trên Cassandra, Memcached xoá hằng ngày với TTL ngẫu nhiên. | [[soundcloud-2018-keeping-counts-in-sync]] |
| 2019 | 3. Quy mô lớn | Tracks VAS (2019), Playlists VAS (2020): gom fetch + phân quyền khỏi các BFF; chuyển hơn 50 endpoint. | [[soundcloud-2021-value-added-services]] |
| 2019 | 3. Quy mô lớn | Alert theo SLO: multiwindow multi-burn-rate trên tỉ lệ 5xx ở HAProxy; page/ticket; định tuyến sinh từ registry sở hữu. | [[soundcloud-2019-alert-theo-slo]] |
| 2019 | 2. Tăng trưởng | Gradle remote build cache: sửa miss do BuildConfig, Kotlin incremental tắt trên CI. | [[soundcloud-2019-gradle-cache-miss-phan-1]] |
| 2019 | 2. Tăng trưởng | Ép đồng nhất input bằng build fail (Instant Run, thư mục rỗng), bỏ đường dẫn tuyệt đối khỏi file sinh; build 49,55 → 36,84 giây. | [[soundcloud-2019-gradle-cache-miss-phan-2]] |
| 2021 | 4. Điều chỉnh | VAS thêm partial response (FieldMask), command; tách thành Domain Gateway theo domain. | [[soundcloud-2021-domain-gateway]] |
| 2021 | 3. Quy mô lớn | On-call tự nguyện có trả phí, rotation nhiều team 8–12 người (khoảng 3 ngày trực/tháng), bàn giao sau khoảng 4 giờ. | [[soundcloud-2021-on-call-lanh-manh]] |

## Concept liên quan
- [[api-gateway-va-bff]]
- [[cache-va-invalidation]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[realtime-va-fan-out]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
