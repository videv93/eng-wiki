---
type: "company"
name: "Spotify"
years: "2019–2026"
sources: 14
---
# Spotify

## Mạch tiến hoá
Hai nguồn của Spotify trong wiki đều về nền tảng nội bộ Backstage. Năm 2021, khi team hạ tầng giữ cluster Kubernetes ở nhiều region và team tính năng chỉ deploy lên, Spotify viết plugin Kubernetes cho Backstage để người sở hữu service xem service của mình trên mọi cluster ở một chỗ [[spotify-2021-kubernetes-cho-developer]]. Năm 2025–2026, lineage trong Backstage và công cụ Fleet Management (cùng coding agent Honk) được dùng để chuyển khoảng 1.800 pipeline khỏi hai dataset bị khai tử; phần không chuẩn hoá hoặc thiếu test thì tự động hoá không với tới [[spotify-2026-honk-migrate-dataset]]. Trước đó, từ 2019, nền tảng dữ liệu chuyển điều phối 20.000 pipeline mỗi ngày từ thư viện Luigi/Flo sang dịch vụ Flyte để nâng cấp tập trung và nhìn được workflow [[spotify-2022-doi-data-orchestration]]. Từ 2021, Fleet Management biến thay đổi xuyên suốt thành việc của cả fleet: hạ tầng khai báo trên Kubernetes, BOM và Fleetshift gửi PR tự merge tới hàng nghìn repo [[spotify-2023-fleet-management-phan-1]] [[spotify-2023-fleet-management-phan-2]] [[spotify-2023-fleet-management-phan-3]]. Năm 2021 nhóm Search đưa thực hành thí nghiệm vào thói quen bằng template, champion và holdback theo quý để đo tổng tác động [[spotify-2022-experimentation-search]]. Tháng 6/2026, Chief Architect tổng kết rằng đầu tư nhiều năm vào Fleet Management, Backstage và chuẩn hoá là thứ làm coding agent dùng được ở quy mô lớn, còn bottleneck chuyển sang review [[spotify-2026-coding-khong-con-la-rang-buoc]]. Năm 2020, forecast người dùng theo thị trường được chuyển từ một máy sang pipeline song song chạy hằng tuần, với lõi model kiểm soát chặt và phần rìa cho thử nhanh [[spotify-2022-ha-tang-forecast]]. Tháng 9/2026 Spotify kết luận code do AI viết chưa là nguyên nhân trực tiếp của incident, nhưng lượng thay đổi tăng nhanh hơn cơ chế kiểm chứng [[spotify-2026-chat-luong-khi-ai-tang-toc]]. Trước tất cả những việc đó, từ 2015 tới 2018 Spotify dời khỏi bốn data center sang GCP [[spotify-2019-roi-data-center-gcp]]. Năm 2026, Spotify kể cách tra dữ liệu của một người thẳng từ file Parquet trong lake [[spotify-2026-random-access-parquet]]. Với dữ liệu, Spotify ra catalog Lexikon năm 2017 rồi làm lại cách tìm theo hành vi dùng thật [[spotify-2020-data-discovery]]. Năm 2020, Spotify gom CDN của các squad về một đường chung trên Fastly [[spotify-2020-cdn-services]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015→2018 | 3. Quy mô lớn | Dời 2.000 service sang GCP bằng lift and shift và sprint hai tuần; đóng bốn data center. | [[spotify-2019-roi-data-center-gcp]] |
| 2017 | 2. Tăng trưởng | Lexikon: catalog cho bảng BigQuery và nghiên cứu cũ. | [[spotify-2020-data-discovery]] |
| 2019 | 3. Quy mô lớn | 20.000 pipeline batch/ngày trên Luigi/Flo (thư viện) → dịch vụ điều phối Flyte với SDK mỏng (quyết định 2019, bài 2022). | [[spotify-2022-doi-data-orchestration]] |
| 2020 | 3. Quy mô lớn | Hạ tầng forecast người dùng theo thị trường: tune song song trên Dataflow (vài tháng → vài giờ), chạy hằng tuần + theo yêu cầu, ba nhánh thị trường (bài 6/2022). | [[spotify-2022-ha-tang-forecast]] |
| 2020 | 3. Quy mô lớn | Lexikon xếp theo lượt dùng, 95% data scientist dùng. | [[spotify-2020-data-discovery]] |
| 2020 | 3. Quy mô lớn | Gom CDN của các squad về một đường tự phục vụ trên Fastly. | [[spotify-2020-cdn-services]] |
| 2021 | 3. Quy mô lớn | Plugin Kubernetes cho Backstage: góc nhìn theo service, gom trạng thái từ nhiều cluster/region vào service catalog. | [[spotify-2021-kubernetes-cho-developer]] |
| 2021 | 3. Quy mô lớn | Fleet Management: fleet-first, hơn 80% component được quản lý; Log4j tới 80% backend trong 9 giờ; framework mới tới 70% service dưới 7 ngày. | [[spotify-2023-fleet-management-phan-1]] |
| 2021 | 3. Quy mô lớn | Hạ tầng khai báo trên Kubernetes CRD (hơn 3.000 project GCP, khoảng 20 operator) thay cấu hình theo máy sau lift and shift. | [[spotify-2023-fleet-management-phan-2]] |
| 2021 | 3. Quy mô lớn | Thực hành thí nghiệm ở nhóm Search: template, điều phối thí nghiệm, quy tắc quyết định đặt trước, holdback theo quý (bài 2/2022). | [[spotify-2022-experimentation-search]] |
| 2022 | 3. Quy mô lớn | Fleetshift + automerger + Fleetsweep + BOM: hơn 270.000 PR năm 2022, 77% tự merge; rollout theo cohort. | [[spotify-2023-fleet-management-phan-3]] |
| 2025 | 3. Quy mô lớn | Khai tử hai dataset (khoảng 1.800 pipeline phụ thuộc): lineage Backstage + Fleetshift + coding agent, 240 PR tự động; bỏ Scio vì không chuẩn hoá. | [[spotify-2026-honk-migrate-dataset]] |
| 2026 | 3. Quy mô lớn | Talk Code with Claude: hơn 2,5 triệu PR bảo trì tự động, Honk làm phần sửa code khó, chuẩn hoá stack là hạ tầng cho agent; PR tăng 76% (bài 6/2026). | [[spotify-2026-coding-khong-con-la-rang-buoc]] |
| 2026 | 3. Quy mô lớn | Đo tác động của AI lên chất lượng: retrospective incident hỏi về code do AI viết, rework rate theo tuổi code; PR merge tăng từ khoảng 8.100 lên 17.000 mỗi tháng mà rework rate không tăng; bottleneck là khả năng kiểm chứng (bài 9/2026). | [[spotify-2026-chat-luong-khi-ai-tang-toc]] |
| 2026 | 3. Quy mô lớn | Random Access Parquet: index ngoài để tra key thẳng trong data lake. | [[spotify-2026-random-access-parquet]] |

## Concept liên quan
- [[cdc-va-lakehouse]]
- [[cdn-va-edge]]
- [[cloud-migration]]
- [[coding-agent-trong-engineering]]
- [[data-quality-va-catalog]]
- [[deploy-va-release-an-toan]]
- [[ha-tang-tim-kiem]]
- [[key-value-store]]
- [[migration-khong-downtime]]
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[object-storage-va-file-system]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[su-co-va-postmortem]]
- [[thu-nghiem-ab-va-experimentation]]
- [[tu-dong-hoa-van-hanh]]
