---
type: "company"
name: "Grafana Labs"
years: "2021–2021"
sources: 1
---
# Grafana Labs

## Mạch tiến hoá
Nhà cung cấp nền tảng observability, chạy Grafana Cloud. Nguồn duy nhất trong wiki (2021) kể Cortex, hệ lưu metric multi-tenant: cluster lên hàng trăm node thì hai node hỏng cùng lúc ảnh hưởng mọi tenant, nên mỗi tenant được giao một nhóm node riêng [[grafana-2021-shuffle-sharding-cortex]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2021 | 3. Quy mô lớn | Shuffle sharding trong Cortex: số node mỗi tenant tỉ lệ số series, chọn bằng mô phỏng. | [[grafana-2021-shuffle-sharding-cortex]] |

## Concept liên quan
- [[cell-based-va-blast-radius]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[time-series-storage]]
