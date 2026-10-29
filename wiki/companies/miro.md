---
type: "company"
name: "Miro"
years: "2020–2023"
sources: 4
---
# Miro

## Mạch tiến hoá
Năm 2020 Miro mô tả cách làm HA cho Prometheus bằng hai bản giống hệt cùng scrape, chia nhiều nhóm nhỏ theo phần hạ tầng, và tách lưu dài hạn sang VictoriaMetrics trên đĩa cloud rẻ [[miro-2020-prometheus-ha]]. Khi user đồng thời tăng từ 12.000 lên 100.000 (2019–2020), Miro dựng hạ tầng load test trên bản sao lớn hơn production, kịch bản lấy từ metric thật [[miro-2020-load-test-dang-tin]], dùng cùng công cụ hạ tầng và monitoring với production [[miro-2020-ha-tang-load-test]]. Năm 2023, khi đổi source of truth của API công khai sang file OpenAPI viết tay, Miro sinh test từ chính đặc tả để kiểm API khớp tài liệu [[miro-2023-contract-testing-tu-openapi]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 2. Tăng trưởng | Bản load test đầu tiên ở mốc 12.000 user đồng thời, đúng lúc production sập 2 giờ; chuyển sang hạ tầng load test thường trực (bài 2020). | [[miro-2020-load-test-dang-tin]] |
| 2020 | 2. Tăng trưởng | Prometheus HA bằng cặp giống hệt, Alertmanager cluster, PushGateway active/passive; lưu dài hạn VictoriaMetrics. | [[miro-2020-prometheus-ha]] |
| 2020 | 2. Tăng trưởng | Khoảng 100 máy sinh tải, 150 máy service mỗi lần test; Terraform/Ansible, autoscale và monitoring giống production. | [[miro-2020-ha-tang-load-test]] |
| 2023 | 3. Quy mô lớn | API công khai design-first: test sinh từ file OpenAPI bằng dependency graph giữa endpoint. | [[miro-2023-contract-testing-tu-openapi]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[kiem-thu-do-tin-cay]]
- [[load-test-va-capacity]]
- [[observability-va-monitoring]]
