---
type: "source"
company: "Neon"
year: 2025
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://neon.com/blog/aws-cni-lessons-from-a-production-outage"
tags: "Postmortem, Kubernetes, AWS VPC CNI, IP exhaustion, Cấu hình"
concepts: ["su-co-va-postmortem", "deploy-va-release-an-toan", "dns-va-network"]
fulltext: true
---
# AWS CNI lessons from a Production Outage

**[[neon]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://neon.com/blog/aws-cni-lessons-from-a-production-outage)

> Bài cuối trong series postmortem về incident 16/5 và 19/5/2025 ở region us-east-1 của Neon; bài này chỉ về phần cấp phát IP.

## Bối cảnh
- Neon tách storage và compute cho Postgres serverless; mỗi compute là một VM nhẹ trong một **pod Kubernetes**. Cluster us-east-1 (2025): đỉnh khoảng 6.000 compute chạy mỗi ngày, khoảng **500 pod mới mỗi phút** và tốc độ tắt tương đương.
- Là một trong những region đầu, subnet chỉ /20 mỗi AZ, tổng khoảng **12.000 IP** (các region khác 24.000), vì load test cho thấy cluster chỉ cần tới 10.000 compute. Dịch vụ tăng nhanh hơn dự kiến.

## Diễn biến
1. **16/5:** job tắt compute rảnh của control plane hỏng; compute tăng từ khoảng 5.000 lên khoảng 8.100 trong vài phút và **subnet hết IP** dù mới gán khoảng 8.800/12.273 IP cho pod. Lý do nằm ở hành vi mặc định của AWS VPC CNI (`WARM_ENI_TARGET=1`): mỗi node giữ dư cả một ENI (49 IP); chỉ trả IP khi **cả ENI trống**, mà pod được gán ngẫu nhiên vào các ENI (map của Go duyệt ngẫu nhiên) nên ENI hầu như không bao giờ trống. Node cũ hết CPU/RAM vẫn ôm khoảng 3.400 IP không dùng được. Một node có thể chạy 200 pod mà giữ 450 IP.
2. Để giải phóng IP, đặt `WARM_IP_TARGET=1` (vì **đọc nhầm tài liệu**, tưởng mặc định là 5). IP được trả lại ngay, nhưng khi control plane bắt đầu tắt compute, tốc độ khởi động pod tụt mạnh: IP vừa thu hồi nằm **cooldown 30 giây** mà vẫn được tính vào "số IP dư", nên mỗi lần xoá pod có thể chặn mọi lần tạo pod trên node đó 30 giây. Control plane retry sau 2 phút timeout còn làm nặng thêm.
3. Đặt tất cả về 0: thực chất là tắt `WARM_IP_TARGET` và quay về logic ENI; node lại ôm nhiều IP và cluster ổn định.
4. **19/5:** như một việc dọn dẹp sau incident, họ **revert về `WARM_IP_TARGET=1`** vì không chắc hành vi của 0. Lỗi lặp lại; đặt về 0 cũng không hết, vì với `WARM_ENI_TARGET=0`, ipamd chỉ cấp thêm IP khi node không còn IP dư nào và 30 giây qua không pod nào bị xoá, điều không xảy ra khi pod churn cao. Giảm ảnh hưởng tới user bằng cách tăng pool compute dựng sẵn. Lỗi tự hết sau nhiều giờ, khi control plane tình cờ ngừng tắt pod **86 giây** (vì một query đắt, cũng chính là kiểu lỗi kích hoạt incident đầu).

## Bài học cho SWE
- Mở rộng một cluster vượt kích thước đã load test làm lộ những giới hạn chưa từng thấy; subnet của region cũ là một giả định ngầm ([[su-co-va-postmortem]]).
- **Đổi cấu hình trong incident dựa trên đọc tài liệu vội** có thể tạo incident thứ hai; "revert cho chắc" cũng là một thay đổi cần kiểm chứng ([[deploy-va-release-an-toan]]).
- Với plugin hạ tầng quan trọng, đọc mã nguồn để hiểu hành vi thật; Neon đã gửi PR cho AWS CNI.
- Pool tài nguyên dựng sẵn (compute ấm) mua được thời gian khi đường tạo mới đang lỗi.

## Liên quan
- [[su-co-va-postmortem]]
- [[deploy-va-release-an-toan]]
- [[dns-va-network]]
