---
type: "company"
name: "Notion"
years: "2021–2026"
sources: 14
---
# Notion

## Mạch tiến hoá
Một Postgres monolith chạy 5 năm tới khi vacuum kẹt và TXID wraparound đe doạ; năm 2021 Notion shard ở application layer theo workspace ID thành 480 shard logic trên 32 DB, migrate bằng audit log, chuyển trong 5 phút bảo trì [[notion-2021-shard-postgres]]. Chính khoá workspace ID và kiến trúc nhiều isolated network sau đó giúp họ làm data residency EU theo region [[notion-2026-multi-region-data]]. Với job queue nền, họ dựng DLQ Explorer để xem và replay task chết mà không cần quyền S3 trực tiếp (2026) [[notion-2026-dlq-explorer]]. Cũng năm 2026, Notion kể cách giảm 60–90% chi phí Spark bằng một nền Kubernetes chung và Spot Balancer giữ tỉ lệ spot/on-demand theo từng job [[notion-2026-spark-kubernetes-chi-phi]]. Về dữ liệu và code, năm 2024 catalog được chữa ở nguồn bằng schema event viết trong TypeScript [[notion-2024-lich-su-data-catalog]], và năm 2025 Notion mô tả cơ chế ratchet để siết chuẩn code dần mà không cần đợt migrate lớn [[notion-2025-ratcheting-eslint]]. Hai năm sau lần shard đầu, đầu 2023 Notion reshard từ 32 lên 96 máy không downtime bằng cách dời logical schema có sẵn sang máy mới [[notion-2023-great-re-shard]]. Một tính năng nhỏ (1/2025) cho thấy cách chọn đơn giản kèm giới hạn cứng: custom emoji tải hết lúc khởi động, giới hạn 500 mỗi workspace [[notion-2025-custom-emoji]]. Data model bên dưới các lần shard đó là block: một record cho mọi loại nội dung, hai con trỏ ngược chiều cho render và cho quyền [[notion-2021-data-model-block]]. Ở client, năm 2024 Notion đưa cache SQLite lên trình duyệt với một tab duy nhất được mở file [[notion-2024-wasm-sqlite]]. Từ tháng 7/2025, văn bản dùng CRDT thay cho luật người sau thắng [[notion-2026-crdt-soan-thao]], cùng năm đó cache SQLite trên máy trở thành kho offline [[notion-2025-offline-mode]]. Từ 11/2023, vector search cho Notion AI đổi kiến trúc nhiều lần, quy mô gấp 10 mà chi phí còn một phần mười [[notion-2026-hai-nam-vector-search]]. Năm 2024, Notion kể về data lake dựng từ 2022 cho dữ liệu 90% là sửa [[notion-2024-data-lake-hudi]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 2. Tăng trưởng | Postgres monolith: vacuum kẹt, nguy cơ TXID wraparound; quyết định shard. | [[notion-2021-shard-postgres]] |
| 2021 | 3. Quy mô lớn | 480 shard logic / 32 DB theo workspace ID; audit log + backfill + dark read; 5 phút bảo trì. | [[notion-2021-shard-postgres]] |
| 2021 | 2. Tăng trưởng | Data model block: thuộc tính tách khỏi loại, con trỏ xuống để render và con trỏ lên để tính quyền; transaction từ client qua saveTransactions, MessageStore báo version mới. | [[notion-2021-data-model-block]] |
| 2023 | 3. Quy mô lớn | Reshard 32 → 96 shard Postgres: dời logical schema, logical replication (3 ngày → 12 giờ), shard PgBouncer, dark read, failover có replication ngược; không downtime. | [[notion-2023-great-re-shard]] |
| 2023→2025 | 4. Điều chỉnh | Vector search: generation → serverless → turbopuffer; hash từng đoạn để bớt embed lại; đang chuyển embedding sang Ray. | [[notion-2026-hai-nam-vector-search]] |
| 2024 | 3. Quy mô lớn | Data catalog: DataHub ít dùng → schema event bằng kiểu TypeScript sinh JSON Schema, mô tả bảng sinh bằng LLM theo lineage có người duyệt. | [[notion-2024-lich-su-data-catalog]] |
| 2024 | 3. Quy mô lớn | Custom emoji theo mẫu mention, tải lúc khởi động với giới hạn 500 mỗi workspace thay vì dựng edge cache (bài 1/2025). | [[notion-2025-custom-emoji]] |
| 2024 | 3. Quy mô lớn | SQLite WASM trong trình duyệt: nhiều tab cùng ghi làm hỏng file nên chỉ một tab được mở; chuyển trang nhanh hơn 20%. | [[notion-2024-wasm-sqlite]] |
| 2024 | 3. Quy mô lớn | Data lake trên S3 (Debezium, Kafka, Hudi, Spark), dựng từ 2022. | [[notion-2024-data-lake-hudi]] |
| 2025 | 3. Quy mô lớn | Data residency EU: data lake, search, AI, logging theo region; điều phối tập trung, lọc dữ liệu trước khi rời region. | [[notion-2026-multi-region-data]] |
| 2025 | 3. Quy mô lớn | Ratchet cho ESLint: baseline vi phạm theo file trong TSV, CI cấm thêm, pre-commit tự hạ hạn mức; codemod dần. | [[notion-2025-ratcheting-eslint]] |
| 2025→2026 | 4. Điều chỉnh | CRDT cho văn bản, lên production tháng 7/2025; xử lý được khi block đang sửa bị tách. | [[notion-2026-crdt-soan-thao]] |
| 2025 | 3. Quy mô lớn | Chế độ offline: SQLite từ cache thành kho bền, ghi từng lý do giữ một trang. | [[notion-2025-offline-mode]] |
| 2026 | 3. Quy mô lớn | DLQ Explorer: query dead task bằng Athena trên S3 theo cell, re-enqueue có lý do và lịch sử. | [[notion-2026-dlq-explorer]] |
| 2026 | 3. Quy mô lớn | Spark từ EMR trên EC2 cố định sang EMR on EKS, Karpenter, bin packing; Spot Balancer giữ tỉ lệ spot theo job, chi phí giảm 60–90% (theo Notion). | [[notion-2026-spark-kubernetes-chi-phi]] |

## Concept liên quan
- [[cdc-va-lakehouse]]
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[collaborative-editing]]
- [[connection-pooling-va-database-proxy]]
- [[data-placement-va-locality]]
- [[data-quality-va-catalog]]
- [[do-tin-cay-va-multi-region]]
- [[embedded-database-va-local-first]]
- [[event-driven-va-message-queue]]
- [[giao-dich-phan-tan]]
- [[kien-truc-frontend]]
- [[migration-khong-downtime]]
- [[mo-hinh-hoa-du-lieu]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[pipeline-du-lieu-va-analytics]]
- [[quan-ly-fleet-va-migrate-code]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[vector-search-va-index-ann]]
