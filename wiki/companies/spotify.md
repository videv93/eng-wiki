---
type: "company"
name: "Spotify"
years: "2021–2026"
sources: 3
---
# Spotify

## Mạch tiến hoá
Hai nguồn của Spotify trong wiki đều về nền tảng nội bộ Backstage. Năm 2021, khi team hạ tầng giữ cluster Kubernetes ở nhiều region và team tính năng chỉ deploy lên, Spotify viết plugin Kubernetes cho Backstage để người sở hữu service xem service của mình trên mọi cluster ở một chỗ [[spotify-2021-kubernetes-cho-developer]]. Năm 2025–2026, lineage trong Backstage và công cụ Fleet Management (cùng coding agent Honk) được dùng để chuyển khoảng 1.800 pipeline khỏi hai dataset bị khai tử; phần không chuẩn hoá hoặc thiếu test thì tự động hoá không với tới [[spotify-2026-honk-migrate-dataset]]. Trước đó, từ 2019, nền tảng dữ liệu chuyển điều phối 20.000 pipeline mỗi ngày từ thư viện Luigi/Flo sang dịch vụ Flyte để nâng cấp tập trung và nhìn được workflow [[spotify-2022-doi-data-orchestration]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | 20.000 pipeline batch/ngày trên Luigi/Flo (thư viện) → dịch vụ điều phối Flyte với SDK mỏng (quyết định 2019, bài 2022). | [[spotify-2022-doi-data-orchestration]] |
| 2021 | 3. Quy mô lớn | Plugin Kubernetes cho Backstage: góc nhìn theo service, gom trạng thái từ nhiều cluster/region vào service catalog. | [[spotify-2021-kubernetes-cho-developer]] |
| 2025 | 3. Quy mô lớn | Khai tử hai dataset (khoảng 1.800 pipeline phụ thuộc): lineage Backstage + Fleetshift + coding agent, 240 PR tự động; bỏ Scio vì không chuẩn hoá. | [[spotify-2026-honk-migrate-dataset]] |

## Concept liên quan
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[pipeline-du-lieu-va-analytics]]
