---
type: "company"
name: "Gojek"
years: "2020–2022"
sources: 2
---
# Gojek

## Mạch tiến hoá
Dịch vụ tìm tài xế của Gojek đi từ Postgres (không chịu được vị trí cập nhật liên tục) sang Redis, rồi khi GoFood và Logistics tăng trưởng thì phải scale ngang: đẩy đọc sang replica nhờ lệnh EVAL_RO họ đề xuất cho Redis, chia query geo cho nhiều node, chấp nhận kết quả một phần khi hết timeout [[gojek-2022-geo-search-10x]]. Trước đó, năm 2020, team Engineering Platform mô tả cách theo kịp nhịp nâng cấp Kubernetes mỗi quý trên GKE bằng playbook, luân phiên người và tự động hoá dần [[gojek-2020-nang-cap-kubernetes-gke]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | Quy trình nâng cấp GKE mỗi quý: regional cluster, surge upgrade, PDB, luân phiên người, tự động hoá dần. | [[gojek-2020-nang-cap-kubernetes-gke]] |
| 2022 | 2. Tăng trưởng | Geo-search scale ngang trên Redis Cluster: EVAL_RO, scatter-gather, best effort; 600k ghi + 200k tìm/phút. | [[gojek-2022-geo-search-10x]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[deploy-va-release-an-toan]]
- [[hot-partition-va-thundering-herd]]
- [[nen-tang-noi-bo-cho-service]]
- [[scale-doc-truoc]]
- [[tu-dong-hoa-van-hanh]]
