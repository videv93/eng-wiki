---
type: "company"
name: "Etsy"
years: "2024–2026"
sources: 2
---
# Etsy

## Mạch tiến hoá
Etsy shard MySQL từ khoảng 2010 bằng ORM tự viết: gán shard ngẫu nhiên, lưu ánh xạ trong một index DB, thành điểm hỏng chung. Từ 2018 họ chuyển sang Vitess mà không dời dữ liệu (vindex lai: SQLite cho ID cũ, hash cho ID mới); xong sau 5 năm [[etsy-2026-sharding-sang-vitess]]. Năm 2020 Etsy hoàn tất rời data center lên GCP; team lo migration trở thành team FinOps, dự báo chi phí theo mỗi visit [[etsy-2024-du-bao-chi-phi-cloud]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2010 | 2. Tăng trưởng | Shard MySQL qua ORM tự viết + index DB lưu ánh xạ. | [[etsy-2026-sharding-sang-vitess]] |
| 2018 | 3. Quy mô lớn | Đưa Vitess vào giữa ORM và MySQL; shard các bảng payments bằng vindex. | [[etsy-2026-sharding-sang-vitess]] |
| 2020 | 4. Điều chỉnh | Xong chuyển lên GCP; team FinOps dự báo theo chi phí mỗi visit, tối ưu GCS, CPU mới, nén mạng (2023–2024). | [[etsy-2024-du-bao-chi-phi-cloud]] |
| 2026 | 4. Điều chỉnh | Xong chuyển ~1.000 shard (425 TB, 1,7M req/s) sang vindex; bỏ được index DB. | [[etsy-2026-sharding-sang-vitess]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[sharding-va-tach-database]]
