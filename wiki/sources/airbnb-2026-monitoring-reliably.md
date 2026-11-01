---
type: "source"
company: "Airbnb"
year: 2026
year_note: "Trang không ghi ngày; bản Wayback sớm nhất 2026-06-06."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://airbnb.tech/infrastructure/monitoring-reliably-at-scale/"
tags: "Observability, Metrics, Circular dependency, Kubernetes, Istio, Envoy, Meta-monitoring, Dead man's switch, Fault domain"
concepts: ["observability-va-monitoring", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Monitoring Reliably at Scale

**[[airbnb]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://airbnb.tech/infrastructure/monitoring-reliably-at-scale/)

## Bối cảnh
- Airbnb có hơn **1.000 service** chạy trên hạ tầng chung (Kubernetes, service mesh Istio). Team Observability (nhỏ) dựng metrics platform trên chính những nền tảng đó, nên có **circular dependency**: hệ để phát hiện incident hạ tầng lại chết theo hạ tầng; khi cần nhất thì dashboard tắt, alert im.
- Mục tiêu tự đặt: observability phải **tin cậy hơn hệ nó quan sát**. Giới hạn trách nhiệm rõ: chỉ bảo đảm cho khách nội bộ, không thiết kế dự phòng cho các miền lỗi bên ngoài.

## Thay đổi chính
- **Compute: cluster Kubernetes riêng nhưng vẫn do team Cloud vận hành.** Hai cực bị loại: chạy chung cluster production (circular dependency) và tự vận hành Kubernetes (quá nặng cho team nhỏ). Phối hợp với Cloud để mỗi lần chỉ một thay đổi lớn, thử trên cluster ít quan trọng trước.
- **Network: tách khỏi service mesh.** Theo Airbnb, traffic observability lớn hơn traffic nghiệp vụ **nhiều bậc độ lớn** và cần ưu tiên cao hơn; đi chung data plane thì metric của data plane phụ thuộc chính nó, và đỉnh telemetry có thể ăn capacity của traffic nghiệp vụ. Dựng tầng ingress L7 riêng trên **Envoy**, định tuyến theo **header tenant** (mỗi service một tenant, ánh xạ tới backend cụ thể); có thêm mirror metric sang đích thử nghiệm, kiểm soát truy cập chi tiết.
- Lý do tự giữ network mà không tự giữ compute: Kubernetes đã là nền tảng chín muồi được vận hành sẵn, thêm vài cluster là phần tăng nhỏ; còn ưu tiên và cô lập telemetry thì mesh không làm được và nằm trong chuyên môn của team.
- **Meta-monitoring:** một bộ Prometheus riêng giám sát chính stack observability, chạy trên node tách biệt và **AZ khác**, cả Prometheus lẫn Alertmanager đều theo cặp HA, không cặp nào cùng hạ tầng chung.
- **Dead man's switch** để tránh hồi quy vô hạn: một rule luôn bắn khi Prometheus còn scrape đúng; Alertmanager gửi liên tục tới AWS SNS; một alarm CloudWatch đo tốc độ tin đến, **tắt tin thì page on-call**.

## Bài học cho SWE
- Vẽ dependency graph của **chính hệ giám sát**; mọi thành phần chung với hệ được giám sát là một lỗ hổng đúng lúc incident ([[observability-va-monitoring]]).
- Cô lập không nhất thiết là tự làm hết: chọn tách ở tầng mà nền tảng chung không đáp ứng được (network), dùng lại nền tảng ở tầng nó đáp ứng được (compute) ([[do-tin-cay-va-multi-region]]).
- Ở tầng cuối cùng, kiểm tra bằng **tín hiệu phải luôn có**: im lặng mới là cảnh báo.

## Liên quan
- Cùng công ty: [[airbnb-2022-incident-management-slack]] · [[airbnb-2026-adaptive-traffic-kv-store]]
- [[observability-va-monitoring]] · [[do-tin-cay-va-multi-region]] · [[upstash-2026-uptime-monitoring]]
