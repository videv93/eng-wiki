---
type: "source"
company: "WarpStream"
year: 2025
year_note: "Ngày đăng 2025-02-23 (hiện cạnh icon lịch trên trang; `datePublished` là ngày cập nhật)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://www.warpstream.com/blog/how-warpstream-powers-grafana-labs-redesigned-architecture"
tags: "Grafana Mimir, TSDB, Prometheus, Kafka, WarpStream, Ingester, WAL, Read/write path decoupling, Multi-AZ, Cross-AZ cost, Object storage"
concepts: ["observability-va-monitoring", "tach-compute-va-storage"]
fulltext: true
---
# How WarpStream Powers Grafana Labs' Redesigned Architecture

**[[warpstream]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.warpstream.com/blog/how-warpstream-powers-grafana-labs-redesigned-architecture)

> Bài do Grafana Labs viết (giọng "chúng tôi" là Grafana), đăng lại trên blog WarpStream. Kiến trúc mới đang được rollout lúc viết, chưa có kết quả vận hành; mọi nhận định ghi "theo Grafana Labs".

## Bối cảnh
- **Grafana Mimir** (2025): TSDB open source, scale ngang, multi-tenant, tương thích Prometheus; đã chạy tới 1 tỷ active series. Là nền của Grafana Cloud Metrics.
- Kiến trúc cũ: node **ingester** stateful, giữ TSDB trong bộ nhớ cộng **WAL cục bộ** trên persistent volume; mỗi điểm dữ liệu replicate ra 3 volume, crash thì nạp snapshot rồi replay WAL.
- Hai đánh đổi của thiết kế đó:
  1. Ingester tham gia cả write path lẫn read path, nên **query nặng làm nhiễu ghi**.
  2. Ingester rất stateful (volume WAL cục bộ), vận hành phải cẩn thận.

## Thay đổi chính
- Mục tiêu chính: **tách read path khỏi write path**, incident ở bên này không ảnh hưởng bên kia, và ingester đơn giản hơn. Chọn **Kafka** làm nền cho Mimir (chuẩn mở, hệ sinh thái lớn).
- Riêng Grafana Cloud: muốn chạy nhiều phần hơn trên **nhiều AZ** cho khách cần SLA cao. Kiến trúc cũ làm được nhưng **phí truyền dữ liệu giữa AZ** khiến chạy diện rộng quá đắt. Kafka tự nó không giải quyết chuyện này.
- Chọn **WarpStream** (Kafka trên object storage) cho Grafana Cloud: không phí network giữa AZ, không đĩa phải quản, stateless, tự scale.
- Load test cùng WarpStream: ghi **1,5 GiB/s** (đã nén) vào một cluster, đọc với fan-out 4 lần, tổng **7,5 GiB/s**, không gặp bottleneck.
- Rollout dần cho Grafana Cloud Metrics; khi đủ tin cậy mới đưa lên bản ổn định của Mimir OSS.

## Vì sao
- Theo Grafana Labs: hệ mới chịu spike query và spike ingest tốt hơn nhiều, vì write path chỉ cần ghi vào durable log, không phải phục vụ query.

## Bài học cho SWE
- Khi một thành phần vừa nhận ghi vừa phục vụ đọc, query nặng sẽ làm hỏng ghi. Đặt một durable log (Kafka) ở giữa để hai đường scale và hỏng độc lập ([[tach-compute-va-storage]]).
- WAL cục bộ trên volume làm node thành "thú cưng"; chuyển độ bền ra ngoài (log, object storage) thì node đơn giản lại.
- Multi-AZ không chỉ là câu hỏi kỹ thuật mà là câu hỏi **chi phí network**: replicate giữa AZ có thể đắt tới mức không làm diện rộng được ([[chi-phi-ha-tang]], [[do-tin-cay-va-multi-region]]).
- Hạ tầng observability ở quy mô lớn gặp đúng các bài toán của hệ dữ liệu sản phẩm ([[observability-va-monitoring]]).

## Liên quan
- [[warpstream-2025-robinhood-logging]] · [[warpstream-2026-delayed-sequencing]] · [[miro-2020-prometheus-ha]] · [[prometheus-2026-uncached-io]]
- [[observability-va-monitoring]] · [[tach-compute-va-storage]] · [[event-driven-va-message-queue]]
