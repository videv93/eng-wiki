---
type: "source"
company: "Monzo"
year: 2019
year_note: "Ngày 3/4/2019 theo URL bài gốc."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://monzo.com/blog/2019/04/03/deploying-envoy-proxy"
tags: "Service mesh, Linkerd, Envoy, Kubernetes, Sidecar"
concepts: ["service-mesh-va-load-balancing", "migration-khong-downtime", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Đổi Linkerd sang Envoy mà service không biết (Monzo, 2019)

**[[monzo]] · 2019 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://monzo.com/blog/2019/04/03/deploying-envoy-proxy)

> Theo Monzo, 2019.

## Bối cảnh
Monzo dùng Linkerd 1.0 từ 2016, mỗi node Kubernetes một bản. Discovery, retry, load balancing và circuit breaking nằm ngoài process của service, nên viết service bằng ngôn ngữ nào cũng được.

Khi chuẩn bị cho đợt gọi vốn cộng đồng, họ thấy Linkerd không chịu nổi tải nếu không cấp cho nó lượng CPU quá lớn. Ngay cả ngày thường, Linkerd cũng là **phần đóng góp lớn nhất vào latency p99**.

## Thay đổi chính
Họ so Linkerd 2.0, Istio và Envoy, rồi chọn Envoy vì hiệu năng, độ chín và nhiều nơi lớn đã dùng. Envoy không biết gì về Kubernetes, nên Monzo viết một control plane nhỏ: theo dõi pod thay đổi rồi đẩy cập nhật sang Envoy.

Cách đổi để quay lại được:

1. Envoy nhận và chuyển HTTP **y như Linkerd**, cũng mỗi node một bản.
2. Load test cả hai bằng công cụ làm cho đợt gọi vốn. Envoy nhanh hơn ở mọi bài và tốn ít tài nguyên hơn.
3. Chạy ở staging vài tháng. Trong lúc đó hoàn thiện phần xuất số liệu Prometheus của Envoy, để có dashboard trước khi lên production.
4. Lên production dần trong vài ngày. Latency ở edge giảm.

## Bước tiếp: sidecar
Dùng chung một proxy mỗi node thì mọi traffic đều tới từ proxy đó, nên không thể chặn theo pod nguồn. Đưa Envoy vào từng pod thì đặt được network policy, ví dụ chỉ vài service được gọi `service.account`. Làm được vì Envoy đủ nhẹ để chạy hàng nghìn bản.

## Cái giá
Envoy lúc đó thiếu hai thứ Linkerd có: load balancing theo latency và error budget theo service. Bài không nêu số đo trước và sau.

## Bài học cho SWE
- Khi thay proxy thì giữ nguyên giao diện và cách đặt trước (vì đổi từng thứ một thì quay lại được).
- Khi cần phân quyền theo service ở network thì proxy phải nằm trong pod (vì proxy chung che mất ai đang gọi).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[migration-khong-downtime]] · [[bao-mat-ha-tang-va-secret]]
- [[allegro-2020-service-mesh-envoy-control]] · [[monzo-2020-autoscaling]]
