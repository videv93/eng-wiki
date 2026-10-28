---
type: "source"
company: "Railway"
year: 2023
year_note: "datePublished 2023-09-27 trong metadata trang (sheet không ghi năm)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.railway.com/p/launch-week-01-horizontal-scaling"
tags: "Horizontal scaling, Replicas, Temporal, Load balancing, Envoy, IPv6, Private DNS, Control plane"
concepts: ["nen-tang-noi-bo-cho-service", "do-tin-cay-va-multi-region"]
fulltext: true
---
# So You Think You Can Scale?

**[[railway]] · 2023 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://blog.railway.com/p/launch-week-01-horizontal-scaling)

> Bài ra mắt tính năng của nhà cung cấp PaaS (Launch Week 01). Mọi nhận định ghi "theo Railway".

## Bối cảnh
- Trước 9/2023, muốn scale ngang trên Railway thì người dùng phải tự nhân bản service và tự viết load balancing.
- Mô hình dữ liệu nội bộ chỉ có **một deployment cho mỗi service**.

## Thay đổi chính
- Một "nút xoay" chọn **số replica** cho mỗi service.
- **Orchestration:** thêm khái niệm **deployment instance** (cùng setting, biến, môi trường, lặp lại được). Orchestrator riêng, không dùng Kubernetes, dựng trên **Temporal**: workflow build ảnh, rồi workflow deploy chọn region, chọn máy ("stacker") phù hợp, số lượng, và chạy các **sub-workflow** (chính là workflow deploy cũ) cho từng replica; đợi healthcheck của mọi replica.
- **Private network:** mỗi container nhận một **IPv6** riêng, đẩy vào **network control plane chạy theo sự kiện**, lan tới mọi proxy và DNS server qua gRPC trong vài mili giây. Service A gọi B qua DNS riêng, chọn **ngẫu nhiên** một bản ghi AAAA; muốn thuật toán khác thì tự đặt NGINX/HAProxy.
- **Network công khai:** edge là đội **Envoy** với control plane Go; replica mới gây cập nhật **CDS** và vào bảng **round-robin** ngay.
- Replica **trải trên nhiều máy**; một replica chết thì network tự chuyển sang replica khác. Replica giới hạn trong **một region**; multi-region failover và autoscaling (kể cả scale to zero) là kế hoạch.
- **API trước:** mọi tính năng mở qua GraphQL API; người dùng tự viết autoscaler từ API metrics + API đổi số replica, đóng gói thành template.

## Vì sao
- Theo Railway: nhân bản container là phần dễ; phần khó là network, để replica nói chuyện được với nhau **không phải đổi code**.
- Triết lý: xây primitive, dùng chúng cho tính năng của chính mình, rồi mở cho người dùng.

## Bài học cho SWE
- Đi từ "một deployment / service" sang "nhiều instance" là đổi mô hình dữ liệu trước, rồi mới tới orchestration ([[nen-tang-noi-bo-cho-service]]).
- Control plane theo sự kiện đẩy endpoint mới tới proxy và DNS nhanh; load balancing đơn giản (ngẫu nhiên, round-robin) là đủ để bắt đầu.
- Nhiều replica trên nhiều máy cho chịu lỗi máy, chưa phải chịu lỗi region ([[do-tin-cay-va-multi-region]]).

## Liên quan
- [[railway-2022-logs-v2]] · [[railway-2026-su-co-us-east]] · [[railway-2026-su-co-cache-du-lieu-user]]
- [[nen-tang-noi-bo-cho-service]] · [[do-tin-cay-va-multi-region]]
