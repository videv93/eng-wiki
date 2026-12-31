---
type: "source"
company: "Uber"
year: 2024
year_note: "Năm lấy từ danh sách nguồn; công việc bắt đầu năm 2020."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.uber.com/us/en/blog/load-balancing-handling-heterogeneous-hardware/"
tags: "Load balancing, Hardware heterogeneity, Power of two choices, Capacity"
concepts: ["service-mesh-va-load-balancing", "chi-phi-ha-tang", "observability-va-monitoring"]
fulltext: true
---
# Request chia đều tới 0,1% mà CPU vẫn lệch (Uber, 2024)

**[[uber]] · 2024 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/us/en/blog/load-balancing-handling-heterogeneous-hardware/)

> Số liệu là theo Uber, 2024.

## Bối cảnh
Năm 2020, Uber muốn chạy ít máy hơn. Các team không chịu nâng mức dùng CPU, vì vài container luôn nóng hơn trung bình và sẽ chết trước khi failover. Vì vài phần trăm container nóng mà **mọi** container phải chạy dưới sức.

Ai cũng nghĩ lỗi ở load balancer.

## Đo trước đã
Họ thống nhất chỉ số: CPU p99 chia CPU trung bình, tính bằng số core bị phí theo từng phút. Vì là số core nên cộng được theo service, cluster hay tuần. Lấy trung bình tỉ lệ của từng cluster thì sai: hai cluster cùng 110% gộp lại có thể thành 140%.

Kết quả đo bác bỏ giả định. Request được chia gần như hoàn hảo, lệch dưới 0,1%. CPU lệch vì:
- service chạy trên nhiều đời máy;
- máy cùng loại cũng khác nhau do firmware, driver, cấu hình OS trôi dần theo năm;
- traffic theo thành phố, mà mỗi thành phố chỉ thuộc một region;
- chính pipeline số liệu tạo ra đỉnh giả.

## Thay đổi chính
**Giữa các cluster:** discovery biết từng container nằm trên loại máy nào, nên traffic chia theo tổng sức thật thay vì số container.

**Trong một cluster** (Assisted Load Balancing):
1. Backend gắn vào mỗi response số request nó đang xử lý, khoảng 8 byte.
2. Proxy giữ trung bình trượt cho từng backend.
3. Proxy bốc ngẫu nhiên hai backend, chọn bên nhẹ hơn.
4. Điểm giảm dần theo thời gian, nửa đời 5 giây. Nếu không, backend từng nặng sẽ không bao giờ được chọn lại để cập nhật.
5. Thêm trọng số tĩnh theo loại máy, vì lúc tải thấp máy cũ vẫn trả lời nhanh nên tín hiệu động không thấy gì.

Họ chọn hai lựa chọn ngẫu nhiên thay vì weighted round-robin vì nó dễ tính: middleware báo sai cũng không gây incident.

## Kết quả và cái giá
CPU p99 giảm trung bình 12%, có service hơn 30%. Làm 100 service lớn nhất trong hơn 4.000 là được gần hết lợi ích.

Backend phải hợp tác, nên cách này dựa vào việc hầu hết service dùng chung framework. Service trộn stream dài với request ngắn phải quay lại cách cũ. Tinh chỉnh cần hơn 300 lần mô phỏng trên production với một service giả.

## Bài học cho SWE
- Khi máy không đồng đều thì cân theo CPU, không theo số request (vì cùng một request tốn khác nhau trên từng máy).
- Khi ai cũng chắc nguyên nhân thì vẫn đo trước (vì ở đây load balancer không phải thủ phạm).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[chi-phi-ha-tang]] · [[observability-va-monitoring]]
- [[uber-2022-dynamic-subsetting]] (phần trước) · [[dropbox-2019-bandaid-load-balancing]] (cùng ý backend tự báo tải)
