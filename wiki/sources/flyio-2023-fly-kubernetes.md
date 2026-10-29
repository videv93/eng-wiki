---
type: "source"
company: "Fly.io"
year: 2023
year_note: "Ngày đăng 2023-12-18 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://fly.io/blog/fks/"
tags: "Fly Kubernetes, K3s, Virtual Kubelet, kine, Fly Machines API, Market-based scheduler, Global consensus, Nomad, Declarative reconcile"
concepts: ["nen-tang-noi-bo-cho-service", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Introducing Fly Kubernetes

**[[flyio]] · 2023 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://fly.io/blog/fks/)

> Bài ra mắt sản phẩm (beta). Đọc cùng [[flyio-2023-tach-scheduler-khoi-orchestrator]] (vì sao Fly.io bỏ scheduler toàn cục).

## Bối cảnh
- Fly.io chạy container dưới dạng microVM (Firecracker) trên máy tự đặt ở hàng chục region. Lúc đầu dùng **Nomad**, kèm proxy Anycast tự viết bằng Rust và private network WireGuard/IPv6 trên eBPF.
- Theo Fly.io, đặc trưng của orchestrator "chuẩn" là **scheduler toàn cục** biết chỗ trống trên mọi máy. Với **hơn 200.000 ứng dụng** trên mọi châu lục (2023), latency ánh sáng làm việc giữ một bức tranh toàn cục chính xác trở nên khó. Thêm nữa, scheduler muốn bin-packing tối ưu nên có khi đặt app ở Rio khi khách xin São Paulo.
- Họ đã thay đồng thuận toàn cục bằng **trạng thái cục bộ trên mỗi máy** (mỗi máy là source of truth cho app trên nó) và một "scheduler" kiểu thị trường đấu giá tài nguyên trong region. Lời gọi Fly Machines API có thể **thất bại** chứ không tự đi tìm chỗ khác như Nomad hay K8s.

## Thay đổi chính
- Phần "tìm chỗ khác, retry" được tách khỏi orchestrator và giao cho thành phần phía trên: thường là CLI `flyctl`, nhưng ai cũng có thể dựng orchestrator riêng trên API.
- **FKS = K3s + Virtual Kubelet:** Virtual Kubelet đăng ký với K8s như một node nhưng chuyển API của kubelet đi nơi khác; ở đây mỗi Pod thành một **Fly Machine** (`CreatePod` → `POST /apps/{app}/machines`). K3s dùng **kine** thay etcd bằng SQLite nên chạy được trên một máy không có trạng thái phân tán. Mỗi cluster là K3s + Virtual Kubelet trên **một Fly Machine**; không cần node cấp riêng, kube-proxy, CNI vì nền tảng đã lo.
- Người dùng được khai báo trạng thái đầy đủ (replica, autoscaling, volume) và để K8s **reconcile** (máy chết thì tự dựng lại), thay vì `fly.toml`.

## Vì sao
- Theo Fly.io, hệ đặt chỗ kiểu thị trường "nhanh hơn và ngu hơn" đồng thuận toàn cục; cái giá là nền tảng làm ít việc hơn cho người dùng. Đặt K8s lên trên như một plugin trả lại phần "robot reconcile" cho ai cần ([[nen-tang-noi-bo-cho-service]], [[tu-dong-hoa-van-hanh]]).

## Bài học cho SWE
- Tách lớp: một API đơn giản, dự đoán được, có thể thất bại; logic retry/đặt lại chỗ để ở lớp trên.
- Virtual Kubelet cho phép dùng công cụ K8s trên một nền tảng không phải K8s.
- Control plane nhỏ (một máy, SQLite) đủ cho cluster của một khách khi dữ liệu thật nằm ở nền tảng dưới.

## Liên quan
- [[flyio-2023-tach-scheduler-khoi-orchestrator]] · [[flyio-2024-tigris-object-storage]] · [[kubernetes-2026-controller-runtime-cache]]
- [[nen-tang-noi-bo-cho-service]] · [[tu-dong-hoa-van-hanh]]
