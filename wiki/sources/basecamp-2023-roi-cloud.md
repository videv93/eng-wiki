---
type: "source"
company: "Basecamp"
year: 2023
year_note: "Ngày đăng 2023-03-21 (trên trang); blog của 37signals, công ty làm Basecamp."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://dev.37signals.com/bringing-our-apps-back-home/"
tags: "Cloud exit, mrsk, Docker, KVM, Chef, MySQL replication, F5"
concepts: ["cloud-migration", "migration-khong-downtime", "chi-phi-ha-tang"]
fulltext: true
---
# 37signals đưa ba ứng dụng từ Kubernetes trên cloud về máy của mình (Basecamp, 2023)

**[[basecamp]] · 2023 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://dev.37signals.com/bringing-our-apps-back-home/)

> Theo 37signals, 2023. Họ là tác giả của mrsk, công cụ được nói tới. Bài không đưa con số tiền, và chỉ kể ba ứng dụng cũ, nhỏ.

## Bối cảnh
37signals từng dời các ứng dụng cũ từ data center sang ECS, rồi GKE, rồi EKS. Mỗi lần thêm công cụ, giám sát, phân quyền. Tadalist, một ứng dụng Rails đơn giản, cần cả một cluster với ingress, autoscaler, storage driver, VPC peering. Theo họ, lời hứa cloud làm mọi thứ đơn giản hơn chưa từng thành thật.

Ý đầu tiên là chạy Kubernetes có hỗ trợ của nhà cung cấp trên máy của mình. Họ bỏ vì quá đắt và khó vận hành.

## Thay đổi chính
- **mrsk** deploy container Docker thẳng lên server, không có control plane. Container giữ nguyên, chỉ bỏ phần điều phối.
- VM tạo bằng KVM và cloud-init: từ khoảng 20 phút còn **dưới một phút**.
- Cloudflare thay CloudFront và Route53; MySQL tự vận hành thay RDS. MySQL và postfix không chạy trong container.

## Thứ tự và cách cắt
Dời ứng dụng ít quan trọng nhất trước: Tadalist (dưới sáu tuần, gồm cả việc dựng nền), Writeboard (dưới hai tuần), Backpack (khoảng ba tuần).

Với ứng dụng có khách trả tiền:
1. MySQL ở data center replicate từ RDS, kèm một replica nữa phía sau.
2. Bật maintenance window, RDS chuyển sang chỉ đọc.
3. Database ở nhà mở ghi, ngắt replication, đổi DNS.

Writeboard mất **16 phút** cho cả lượt cutover.

## Vì sao làm được
Họ đã tự vận hành MySQL và data center hàng chục năm, và ứng dụng đã đóng container sẵn. Theo họ, phần lớn ứng dụng của mình không cần tới những gì cloud và Kubernetes đem lại.

## Cái giá
- Phải viết lại phần quản lý cấu hình và cấp VM, vì mấy năm tập trung vào cloud đã để chúng cũ đi.
- Job định kỳ từng dựa vào file lock trên một máy; chạy nhiều máy thì phải chuyển lock sang Redis.

## Bài học cho SWE
- Khi tính rời cloud thì liệt kê những gì dịch vụ managed đang làm hộ (vì backup, DNS, cấp máy đều quay về tay mình).
- Khi dời nhiều ứng dụng thì bắt đầu từ cái ít quan trọng nhất và dùng lại nền đó (vì lần đầu tốn nhất).

## Liên quan
- [[cloud-migration]] · [[migration-khong-downtime]] · [[chi-phi-ha-tang]]
- [[stackoverflow-2025-great-unracking]] (đi hướng ngược lại, cùng thời kỳ)
