---
type: "source"
company: "Grab"
year: 2021
year_note: "Năm 2021 theo danh sách nguồn."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.grab.com/building-hyper-self-service-distributed-tracing-feedback-system"
tags: "Kafka, Elasticsearch, S3, Presto, Decision log"
concepts: ["tracing-phan-tan", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# Archivist: lưu vết từng quyết định chống gian lận để giải thích được về sau (Grab, 2021)

**[[grab]] · 2021 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/building-hyper-self-service-distributed-tracing-feedback-system)

> Số liệu là theo Grab, 2021. Grab gọi đây là tracing, nhưng mỗi event là một quyết định, không phải span.

## Bối cảnh
Rule engine và model ML của Grab ra hàng tỉ quyết định mỗi ngày: chặn khách, từ chối khuyến mãi, bắt chụp selfie. Bộ phận hỗ trợ cần biết vì sao một khách bị chặn, còn data scientist cần dữ liệu đó để train lại.

## Ba bước
1. **Log text trong Kibana.** Không có cấu trúc, không phân quyền được, và bộ phận hỗ trợ không vào được.
2. **Thư viện ActionTrace** có schema rõ ràng. Nhưng mỗi loại đối tượng mới phải sửa schema và deploy, mất một tuần. Mỗi team lại tự nuôi một cluster Elasticsearch.
3. **Archivist** là service chung. Schema có chỗ trống sẵn: tối đa 5 loại đối tượng và một số ít trường tuỳ chỉnh do người dùng đặt tên.

Service ghi event vào Kafka. Archivist đọc ra và ghi vào Elasticsearch để tra cứu, đồng thời dữ liệu vào S3 để query bằng Presto. Kafka cũng làm đệm cho giờ cao điểm.

## Kết quả
Thêm một kịch bản mới mất vài phút trên giao diện, trước đây 1–2 ngày. Mỗi ngày có 80 triệu log, khoảng 200 GB, từ khoảng 50 kịch bản.

## Chỗ hỏng
- **Quá tải lúc ghi.** Mỗi document một goroutine. Khi Elasticsearch nghẽn, số goroutine lên 400.000 và RAM đầy trong vài phút. Hai dòng code giới hạn số goroutine là đủ sửa.
- **Dùng chung quá tay.** Ban đầu mọi team chung một stream và một index. Một team đòi tách dữ liệu, và khi tách thì việc quản lý lẫn chia chi phí đều dễ hơn.

## Cái giá
Số trường tuỳ chỉnh bị giới hạn. Bài không nêu thời gian lưu hay chi phí.

## Bài học cho SWE
- Khi ghi bất đồng bộ xuống hệ khác thì đặt trần concurrency ngay từ đầu (vì đích chậm lại thì việc dở dang dồn vào RAM).
- Khi dựng service chung thì tách stream và index theo tenant sớm (vì team dùng chung sẽ đòi tách dữ liệu và chia chi phí).

## Liên quan
- [[tracing-phan-tan]] · [[multi-tenancy-va-co-lap-tenant]]
- [[stripe-2019-canonical-log-lines]] (một dòng log tổng hợp mỗi request) · [[grab-2026-counter-storage]]
