---
type: "company"
name: "Airbnb"
years: "2020–2026"
sources: 3
---
# Airbnb

## Mạch tiến hoá
Airbnb chuyển từ một ứng dụng Rails khổng lồ sang SOA, và lộ ra chi phí test: deep integration test cho mọi service không scale, nên họ chuyển sang tháp test + CD có canary analysis [[airbnb-2020-test-pipeline-soa]]. Năm 2025 với ba trụ sản phẩm, data warehouse chọn tách hoặc gộp mô hình tuỳ domain [[airbnb-2025-du-lieu-da-san-pham]]. Ở tầng dữ liệu, kho key-value Mussel đi từ quota QPS tĩnh sang quản lý traffic thích ứng: tính phí theo chi phí thật, cắt tải theo mức quan trọng, chặn hot key [[airbnb-2026-adaptive-traffic-kv-store]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Rails → SOA; pipeline test mới: shallow test ở CI, deep test + canary analysis ở CD. | [[airbnb-2020-test-pipeline-soa]] |
| 2025 | 4. Điều chỉnh | Summer Release (Homes + Experiences + Services); nguyên tắc mô hình dữ liệu "tách hay gộp, cấm lai". | [[airbnb-2025-du-lieu-da-san-pham]] |
| 2026 | 4. Điều chỉnh | Mussel (KV store): rate limit theo request unit, load shedding theo mức quan trọng, phát hiện hot key + cache 3 giây + gộp request. | [[airbnb-2026-adaptive-traffic-kv-store]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[hot-partition-va-thundering-herd]]
- [[load-shedding-va-backpressure]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
