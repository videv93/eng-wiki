---
type: "source"
company: "Mercari"
year: 2025
year_note: "Ngày đăng 2025-12-18 (trong URL; Advent Calendar 2025 ngày 18)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.mercari.com/en/blog/entry/20251218-capturing-network-packets-in-kubernetes/"
tags: "Packet capture, tcpdump, Ephemeral container, kubectl debug, netshoot, Istio mTLS, Zero Touch Production, Carrier, GKE toolbox, Self-service runbook"
concepts: ["observability-va-monitoring", "xu-ly-su-co-va-on-call", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Capturing Network Packets in Kubernetes

**[[mercari]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.mercari.com/en/blog/entry/20251218-capturing-network-packets-in-kubernetes/)

## Bối cảnh
- Mercari chạy **vài trăm microservice**; đội Network (thuộc Platform) thường được nhờ điều tra network incident. Theo họ, khi không còn manh mối thì bắt gói tin là cách cuối, nhưng **quy trình phải định sẵn**, không thì vô dụng đúng lúc incident gấp.
- Khó trên Kubernetes: developer không có quyền vào node (lý do bảo mật), pod cách ly multi-tenant; service mesh **Istio mã hoá mTLS** nên bắt ở network card chỉ thấy dữ liệu đã mã hoá. Và đội Platform muốn developer **tự làm được** mà không cần quyền đặc biệt của Platform.

## Thay đổi chính
- **Mức pod (cách chính), dùng Ephemeral Container** (GA từ Kubernetes 1.25): gắn container debug tạm vào network namespace của pod đang chạy, không cần cài tcpdump vào image ứng dụng, không cần quyền node.
  1. Xin quyền tạm qua công cụ nội bộ **Carrier** (mô hình *Zero Touch Production*: bình thường không ai có quyền thao tác production); Role đã định sẵn quyền với `pods/ephemeralcontainers`.
  2. `kubectl debug` với image `netshoot`, chạy root (file `securityContext` riêng).
  3. `tcpdump -i any`: với Istio, lưu lượng đi qua cả interface ảo do iptables chuyển hướng; chỉ bắt `eth0` thì chỉ thấy bản mã hoá. Lọc bớt bằng tham số để dễ phân tích, nhưng lọc quá thì có thể thiếu dữ liệu.
  4. `kubectl cp` lấy file về; quen rồi thì gộp bước 2–4 thành một lệnh có giới hạn thời gian.
- **Mức node (dự phòng):** SSH vào node GKE (quyền cao, xin qua Carrier), vào CoreOS Toolbox, bắt theo IP của pod. Dùng cho vấn đề toàn node (CNI, iptables), nhưng chỉ thấy lưu lượng đã mã hoá. Họ chưa phải dùng trong điều tra thật nhưng đã có sẵn quy trình.

## Vì sao
- Công cụ chẩn đoán sâu phải nằm trong tầm của người sở hữu service (self-service) và cân bằng với mô hình least privilege; Ephemeral Container cho đúng điểm giữa đó ([[nen-tang-noi-bo-cho-service]], [[xu-ly-su-co-va-on-call]], [[observability-va-monitoring]]).

## Bài học cho SWE
- Viết và thử quy trình chẩn đoán trước khi cần nó.
- Với service mesh mã hoá, bắt gói ở phía pod (sau khi giải mã) mới thấy nội dung.
- Kết hợp quyền tạm thời (just-in-time) với Role định sẵn cho từng thao tác chẩn đoán.

## Liên quan
- [[asos-2021-aks-hieu-nang-phan-2]] (lỗi network trên Kubernetes) · [[clickhouse-2025-kubenetmon]] · [[mercari-2022-embedded-sre]] · [[mercari-2026-cache-ci-image-runner-tam]]
- [[observability-va-monitoring]] · [[xu-ly-su-co-va-on-call]] · [[nen-tang-noi-bo-cho-service]]
