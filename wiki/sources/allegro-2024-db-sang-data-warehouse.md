---
type: "source"
company: "Allegro"
year: 2024
year_note: "Ngày đăng 2024-12-19 (datePublished trên trang)."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.allegro.tech/2024/12/automating-periodic-data-transfer-from-operational-database-to-a-data-warehouse.html"
tags: "PostgreSQL, BigQuery, Batch, CDC, Debezium, Outbox, Idempotent load, Reconciliation, Data warehouse"
concepts: ["pipeline-du-lieu-va-analytics", "event-driven-va-message-queue", "cdc-va-lakehouse"]
fulltext: true
---
# Automating Periodic Data Transfer from an Operational Database to a Data Warehouse

**[[allegro]] · 2024 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://blog.allegro.tech/2024/12/automating-periodic-data-transfer-from-operational-database-to-a-data-warehouse.html)

> Bài mô tả giải pháp ở mức khái niệm ("cần chỉnh theo nhu cầu"), không kèm số liệu production.

## Bối cảnh
- Chạy truy vấn phân tích nặng trên DB vận hành gây chậm, thậm chí incident; chuyển dữ liệu sang data warehouse còn cho phép giữ dữ liệu ngắn hơn ở DB production.
- Ràng buộc: nguồn **PostgreSQL**, đích **BigQuery**; dòng **bất biến** (chỉ thêm, không sửa xoá); GCP **không kết nối thẳng** được tới Postgres (kể cả VPN/Interconnect); trễ tối đa **2 giờ**; **không được mất dòng nào**.

## Thay đổi chính
- **Loại các công cụ GCP** (Dataflow, BigQuery Data Transfer Service, Datastream CDC) vì đều cần kết nối tới Postgres.
- **Loại outbox + Debezium + Kafka:** streaming theo thời gian thực thì tốt, nhưng theo Allegro lỗi kết nối hay lỗi consumer có thể gây mất hoặc trùng; cơ chế bù có nhưng làm hệ phức tạp. Batch cho phép copy **nguyên tử theo khoảng thời gian** và **kiểm sau mỗi lần**.
- **"Kopiowaczka" (cái máy copy):** bảng task (bảng nguồn, khoảng ngày, trạng thái `NEW/IN_PROGRESS/SUCCESS/ERROR`); scheduler xử lý task `NEW`:
  1. truy vấn Postgres theo khoảng ngày, ghi CSV;
  2. upload lên GCS;
  3. load vào **bảng tạm** BigQuery;
  4. chép sang bảng đích bằng `LEFT JOIN ... WHERE f.key IS NULL`, vì BigQuery không ép khoá duy nhất; nhờ vậy **chạy lại hay chồng khoảng đều an toàn**;
  5. **so số dòng** hai bên cho khoảng đó (hoặc tổng một cột).
- Lỗi ở bước nào cũng retry tối đa 3 lần rồi `ERROR` và bắn alert. Lệch số dòng hiếm, thường do ai đó lên lịch task có `date_to` trong tương lai.

## Vì sao
- Yêu cầu đầy đủ tuyệt đối và trễ cho phép tới hàng giờ thì batch idempotent có kiểm đối chiếu đơn giản hơn streaming có cơ chế bù.

## Bài học cho SWE
- Với dữ liệu chỉ thêm, **copy theo khoảng thời gian + load idempotent + đối chiếu số dòng** là pipeline nhỏ nhất mà vẫn chứng minh được không mất dữ liệu ([[pipeline-du-lieu-va-analytics]]).
- Chọn stream hay batch theo yêu cầu freshness và độ đầy đủ, không theo mốt; outbox/CDC đổi latency lấy thêm trạng thái phải lo ([[event-driven-va-message-queue]]).
- Bảng task stateful biến pipeline thành thứ chạy lại thủ công được cho một khoảng bất kỳ (backfill).

## Liên quan
- [[cdc-va-lakehouse]]
- Cùng công ty: [[allegro-2015-tien-hoa-kien-truc]] · [[allegro-2016-chuyen-data-center-dc5]] · [[allegro-2023-3tb-xuong-100gb]] · [[allegro-2024-circuit-breaker]]
- [[pipeline-du-lieu-va-analytics]] · [[event-driven-va-message-queue]]
