---
type: "source"
company: "Hudson River Trading"
year: 2021
year_note: "Ngày đăng 20/10/2021 (ngày trên trang). Ngoài sheet; site chặn bot (Cloudflare), lấy toàn văn qua Wayback 2026."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.hudsonrivertrading.com/hrtbeat/scaling-prometheus-to-billions-of-samples-a-second/"
tags: "Prometheus, federation, sharding, remote read, query node, recording rule, shard label, WAL replay, Consul, HA pair, concurrent remote read, 150 million series"
concepts: ["observability-va-monitoring"]
fulltext: true
---
# Scaling Prometheus to billions of samples a second

**[[hudson-river-trading]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.hudsonrivertrading.com/hrtbeat/scaling-prometheus-to-billions-of-samples-a-second/)

## Bối cảnh
- HRT dùng Prometheus làm thành phần chính để giám sát hạ tầng toàn cầu, cả metric host lẫn metric service, cho môi trường giao dịch live và cluster nghiên cứu. Một instance scale lên rất xa nhưng vẫn có trần phần cứng.
- Hai cách scale cộng đồng khuyên: **federation** (mỗi DC/service một instance, một instance "global" gom một phần dữ liệu) và **sharding** (gom lại cũng qua federation). Một instance mỗi DC hợp với môi trường distributed transaction, nhưng không hợp với một cluster nghiên cứu lớn; federation lại mất khả năng tổng hợp ad-hoc trên toàn bộ dữ liệu, vì chỉ query được phần đã kéo về instance global.

## Thay đổi chính
- **Sharding + remote read:** hai loại instance. *Shard* chỉ lo scrape và ingest, nhiều shard hợp lại thành bộ dữ liệu đầy đủ. *Query node* không scrape gì, chỉ đọc remote từ các shard và chạy query, recording rule, alert.
- **Recording rule cực lớn** (ví dụ CPU của cả cluster nghiên cứu, mà ngay cả query tức thời cũng timeout): mỗi shard chạy rule trên phần dữ liệu của mình, gắn nhãn tạm `shard`; query node tổng hợp lại và bỏ nhãn.
- **HA:** mỗi server có bản đôi; Consul giữ pool cho query node và cho từng cặp shard, health check tự loại host chết. Thêm storage chịu hỏng ổ, snapshot từ xa.
- **Đọc remote đồng thời:** query ban đầu chậm hơn đọc local; HRT đề xuất và cùng cộng đồng làm tính năng đọc nhiều nguồn remote song song (upstream). Giờ nút cổ chai là shard trả chậm nhất.

## Vì sao
- Ingest scale theo số server thay vì theo tài nguyên còn lại của một máy: câu hỏi chuyển từ "nâng phần cứng được không" sang "rack server mới ở đâu", thêm server không gây downtime.
- Khởi động lại nhanh hơn: replay WAL từng vượt **một giờ**, giờ chia theo số shard; query node không có WAL.
- Cái giá (theo bài): cấu hình phức tạp, nhiều điểm hỏng hơn, quản lý rule shard tinh vi; remote read thiếu passthrough `/targets`, `/labels` nên UI không gợi ý tự động.
- 2021: khoảng **150 triệu series** khác nhau, vẫn query ad-hoc được trên tất cả.

## Bài học cho SWE
- Chọn cách scale theo kiểu truy vấn: nếu cần tổng hợp toàn cục ad-hoc, federation không đủ.
- Tách vai trò ingest và query; tính trước phần nặng ở từng shard rồi gộp.
- Khi chia nhỏ để scale, đi kèm HA cho từng mảnh, vì mất một shard là mất một phần dữ liệu.

## Liên quan
- [[hrt-2025-heraclesql-alerts]] (HRT sau này dùng VictoriaMetrics) · [[twosigma-2019-metrics-system]] · [[zerodha-2020-monitoring-prometheus]]
- [[observability-va-monitoring]]
