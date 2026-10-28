---
type: "source"
company: "Airbnb"
year: 2026
year_note: "Năm theo sheet 'Tất cả bài'. Ngoài Roadmap đọc."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://airbnb.tech/infrastructure/building-a-fault-tolerant-metrics-storage-system-at-airbnb/"
tags: "metrics storage, multi-tenant theo service, shuffle sharding, guardrail theo tenant, control plane, shadow cluster, query sharding, tách đường alert khỏi ad hoc, compaction shard, zone-aware, multi-cluster, Promxy, federated query 5-10x, rollout operator"
concepts: ["observability-va-monitoring", "do-tin-cay-va-multi-region", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# Building a fault-tolerant metrics storage system at Airbnb

**[[airbnb]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://airbnb.tech/infrastructure/building-a-fault-tolerant-metrics-storage-system-at-airbnb/)

> Bài không nêu tên hệ storage mã nguồn mở bên dưới (chỉ nhắc rollout operator của Grafana và Promxy). Bối cảnh rời vendor: [[airbnb-2026-tu-vendor-den-tu-van-hanh-observability]].

## Bối cảnh
- Airbnb chuyển từ nhà cung cấp metrics hosted sang tự vận hành. Quy mô (2026): **1,3 tỷ time series active** trung bình, **50 triệu sample/giây**, **2,5 PB** dữ liệu logic.
- Yêu cầu: hơn 50 triệu sample/giây, tới 10.000 dashboard và 500.000 alert, **p99 thời gian query dưới 30 giây**.

## Thay đổi chính
- **Tenant theo service** (khoảng **1.000 service**), không theo team vì quyền sở hữu team đổi thường xuyên; quy được tăng trưởng metric về từng ứng dụng, mở đường cho chargeback. Guardrail ghi/đọc theo tenant (lượng và tốc độ series, số rule, chu kỳ đánh giá).
- **Shuffle sharding:** mỗi tenant chỉ ghi vào một tập con node storage và query chỉ dùng một tập con query worker; một tenant bị tấn công hoặc lỗi chỉ hạ được vài shard, tenant khác vẫn còn.
- **Control plane hợp nhất:** tự onboard tenant khi phát hiện service mới; chỉ lộ ra vài giới hạn (ví dụ giới hạn series) và **suy ra các giới hạn khác** (tốc độ ingest, burst) từ đó, thay cho hàng loạt bước tay và tham số không ai biết chỉnh cái nào.
- **Kiểm chứng bằng shadow cluster nhận traffic production** lộ ra: thành phần ghi/đọc mất ổn định khi series active tăng đột biến và thiếu guardrail query; compaction trễ với tenant lớn làm query lịch sử chậm và tốn tài nguyên; query lớn (hơn 5.000 series hoặc hơn 500 MB dữ liệu) chậm; cluster có vấn đề thì **mọi tenant "bay mù"**.
- **Một cluster cho chắc trước:** benchmark thành phần ghi để định cỡ và đặt giới hạn mỗi replica (tốc độ ingest, request đang bay); giới hạn series mỗi tenant với lookback một tháng. Đọc: query sharding để san tải worker, giới hạn series/chunk mỗi query theo tenant, **tách đường đánh giá alert khỏi query ad hoc** (dashboard, CI), autoscale thành phần đọc; compaction của tenant lớn chia shard, mỗi worker tối đa 8 triệu series. Thành phần stateful chạy **zone-aware trên 3 zone**.
- **Rồi nhiều cluster:** cluster chuyên cho workload đặc thù (compute, mesh) và nhiều cluster ứng dụng; rollout theo thứ tự quan trọng: test/nội bộ → cluster ứng dụng → cluster hạ tầng, để đạt hơn 99,9% availability. Công cụ ánh xạ tenant → cluster làm source of truth; rollout StatefulSet đa AZ bằng operator (thay quy trình tay mất nhiều ngày, bớt trôi cấu hình); **Promxy** (có thêm native histogram, tối ưu fan-out) cho query và alert xuyên cluster.

## Vì sao
- Theo Airbnb: tin cậy thật cần nghĩ lại tenancy, failure domain và phụ thuộc từ đầu đến cuối; nguyên tắc là cô lập, tự động hoá, guardrail, và đường riêng cho tín hiệu quan trọng.

## Bài học cho SWE
- **Query cross-cluster đắt gấp 5–10 lần** query trong một cluster; vài query đắt đủ làm hỏng đọc trên nhiều cluster, nên Airbnb phải gom lại tenant theo mẫu đọc nóng. Chia cluster để giảm blast radius thì phải trả giá ở read path chéo.
- Đặt khoá tenant theo thứ ổn định (service) thay cho thứ hay đổi (team).
- Lộ ít núm, suy ra phần còn lại; người vận hành không phải biết hàng chục tham số.
- Cluster tự điều chỉnh được thì thêm/thay cluster rẻ: "cattle, not pets".

## Liên quan
- [[multi-tenancy-va-co-lap-tenant]]
- [[observability-va-monitoring]] · [[do-tin-cay-va-multi-region]]
- Cùng đợt chuyển observability: [[airbnb-2026-monitoring-reliably]] · [[airbnb-2026-tu-vendor-den-tu-van-hanh-observability]]
- Cell và blast radius ở Slack: [[slack-2023-kien-truc-cell]]
