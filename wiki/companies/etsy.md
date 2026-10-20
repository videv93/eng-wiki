---
type: "company"
name: "Etsy"
years: "2017–2026"
sources: 5
---
# Etsy

## Mạch tiến hoá
Etsy shard MySQL từ khoảng 2010 bằng ORM tự viết: gán shard ngẫu nhiên, lưu ánh xạ trong một index DB, thành điểm hỏng chung. Từ 2018 họ chuyển sang Vitess mà không dời dữ liệu (vindex lai: SQLite cho ID cũ, hash cho ID mới); xong sau 5 năm [[etsy-2026-sharding-sang-vitess]]. Năm 2020 Etsy hoàn tất rời data center lên GCP; team lo migration trở thành team FinOps, dự báo chi phí theo mỗi visit [[etsy-2024-du-bao-chi-phi-cloud]]. Ở frontend, từ 2020 monorepo hơn 17.000 file JavaScript được chuyển dần sang TypeScript theo từng team kèm đào tạo [[etsy-2021-hanh-trinh-typescript]]. Sớm hơn, năm 2017, hạ tầng ảnh bỏ chất lượng JPEG cố định để chọn theo từng ảnh, giảm 25–30% dung lượng và chi phí CDN [[etsy-2017-giam-kich-thuoc-anh]]. Năm 2021, giá thầu quảng cáo chuyển từ điểm tính mỗi ngày sang dự đoán theo ngữ cảnh lúc request [[etsy-2021-he-dau-gia-quang-cao]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2010 | 2. Tăng trưởng | Shard MySQL qua ORM tự viết + index DB lưu ánh xạ. | [[etsy-2026-sharding-sang-vitess]] |
| 2017 | 3. Quy mô lớn | Chất lượng JPEG theo từng ảnh (tìm nhị phân theo SSIM lúc upload): ảnh −25–30%, đỡ chi phí CDN. | [[etsy-2017-giam-kich-thuoc-anh]] |
| 2018 | 3. Quy mô lớn | Đưa Vitess vào giữa ORM và MySQL; shard các bảng payments bằng vindex. | [[etsy-2026-sharding-sang-vitess]] |
| 2020 | 4. Điều chỉnh | Xong chuyển lên GCP; team FinOps dự báo theo chi phí mỗi visit, tối ưu GCS, CPU mới, nén mạng (2023–2024). | [[etsy-2024-du-bao-chi-phi-cloud]] |
| 2020 | 3. Quy mô lớn | Chuyển frontend (hơn 17.000 file JS) sang TypeScript strict từng file, từng team; kiểu API sinh từ OpenAPI (bài 2021). | [[etsy-2021-hanh-trinh-typescript]] |
| 2021 | 3. Quy mô lớn | Đấu giá quảng cáo theo ngữ cảnh: PC-CVR từ batch mỗi ngày sang dự đoán lúc request (tới 12.000/giây); A/B test khó cô lập vì chung ngân sách (bài 3/2021). | [[etsy-2021-he-dau-gia-quang-cao]] |
| 2026 | 4. Điều chỉnh | Xong chuyển ~1.000 shard (425 TB, 1,7M req/s) sang vindex; bỏ được index DB. | [[etsy-2026-sharding-sang-vitess]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[doi-ngon-ngu-va-runtime]]
- [[hot-partition-va-thundering-herd]]
- [[kien-truc-frontend]]
- [[migration-khong-downtime]]
- [[nen-tang-ml]]
- [[quan-ly-fleet-va-migrate-code]]
- [[sharding-va-tach-database]]
- [[thu-nghiem-ab-va-experimentation]]
