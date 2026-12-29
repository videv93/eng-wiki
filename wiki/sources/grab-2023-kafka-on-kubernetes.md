---
type: "source"
company: "Grab"
year: 2023
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/kafka-on-kubernetes"
tags: "Kafka, Kubernetes, EBS, Strimzi, Graceful shutdown"
concepts: ["event-driven-va-message-queue"]
fulltext: true
---
# Kafka trên Kubernetes tự hồi khi mất worker node (Grab, 2023)

**[[grab]] · 2023 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/kafka-on-kubernetes)

> Theo Grab, 2023.

## Bối cảnh
Grab chạy Kafka bằng Strimzi trên EKS, mỗi broker một worker node với đĩa NVMe instance store. Khi node bị thay, client lỗi kết nối vì leader không được chuyển trước; target group của load balancer vẫn trỏ node cũ; PVC vẫn gắn với đĩa đã biến mất nên broker không khởi động. Kỹ sư phải sửa tay.

## Thay đổi chính
- **Graceful shutdown:** AWS Node Termination Handler đọc sự kiện từ SQS, cordon và drain node; broker nhận SIGTERM và chuyển leadership (khoảng 60 giây cho 600 partition leader, grace period đặt 180 giây).
- **Sự kiện bảo trì của AWS:** Cluster Autoscaler dựng node mới, pod chỉ Pending khoảng bốn phút.
- **Load balancer:** AWS Load Balancer Controller tự cập nhật target theo IP pod; pod readiness gate bắt rolling update đợi health check qua mới sang pod kế.
- **Lưu trữ:** đổi NVMe sang EBS gp3, gắn lại được vào node mới; mỗi AZ một auto-scaling group vì EBS không gắn chéo AZ.

## Vì sao
Với đĩa gắn node, broker mới phải sao lại toàn bộ dữ liệu theo retention, mất hàng giờ. Với EBS chỉ phải bắt kịp phần ghi trong lúc ngừng, mất vài phút, và ít traffic liên AZ hơn. Số liệu lịch sử cho thấy gp3 vẫn dư so với đỉnh throughput và IOPS của họ.

## Cái giá
- EBS chậm hơn NVMe instance store.
- Tăng dung lượng volume có thời gian chờ từ 6 giờ trở lên giữa hai lần, và không thu nhỏ được, nên phải chừa dư.
- Lỗi phần cứng đột ngột vẫn làm client gặp lỗi.

## Bài học cho SWE
- Khi chạy hệ có state trên Kubernetes thì tính thời gian dựng lại một replica (vì nó quyết định cluster ở trạng thái thiếu dự phòng bao lâu).
- Khi có load balancer ngoài thì cho rolling update đợi nó nhận pod mới (vì pod Ready chưa chắc đã tới được).

## Liên quan
- [[event-driven-va-message-queue]]
