---
type: "company"
name: "Gojek"
years: "2020–2022"
sources: 3
---
# Gojek

## Mạch tiến hoá
Dịch vụ tìm tài xế của Gojek đi từ Postgres (không chịu được vị trí cập nhật liên tục) sang Redis, rồi khi GoFood và Logistics tăng trưởng thì phải scale ngang: đẩy đọc sang replica nhờ lệnh EVAL_RO họ đề xuất cho Redis, chia query geo cho nhiều node, chấp nhận kết quả một phần khi hết timeout [[gojek-2022-geo-search-10x]]. Trước đó, năm 2020, team Engineering Platform mô tả cách theo kịp nhịp nâng cấp Kubernetes mỗi quý trên GKE bằng playbook, luân phiên người và tự động hoá dần [[gojek-2020-nang-cap-kubernetes-gke]]. Cùng năm, đội Data Engineering mô tả cách giám sát hơn một nghìn pipeline Airflow bằng heartbeat và latency lập lịch [[gojek-2020-giam-sat-airflow]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Quy trình nâng cấp GKE mỗi quý: regional cluster, surge upgrade, PDB, luân phiên người, tự động hoá dần. | [[gojek-2020-nang-cap-kubernetes-gke]] |
| 2020 | 2. Tăng trưởng | Giám sát Airflow (hơn 1.000 pipeline): statsd → Telegraf → InfluxDB, schedule delay, deadman alert bằng Kapacitor. | [[gojek-2020-giam-sat-airflow]] |
| 2022 | 2. Tăng trưởng | Geo-search scale ngang trên Redis Cluster: EVAL_RO, scatter-gather, best effort; 600k ghi + 200k tìm/phút. | [[gojek-2022-geo-search-10x]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[geospatial]]
- [[hot-partition-va-thundering-herd]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[scale-doc-truoc]]
- [[tu-dong-hoa-van-hanh]]
