---
type: "source"
company: "Uber"
year: 2022
year_note: "Năm lấy từ danh sách nguồn; bài nói hệ thống đã chạy gần hai năm."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/better-load-balancing-real-time-dynamic-subsetting/"
tags: "Load balancing, Subsetting, Service mesh, Control plane"
concepts: ["service-mesh-va-load-balancing", "he-thong-do-tre-thap"]
fulltext: true
---
# Mỗi proxy nên nối tới bao nhiêu backend? Để traffic tự quyết (Uber, 2022)

**[[uber]] · 2022 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/better-load-balancing-real-time-dynamic-subsetting/)

> Số liệu là theo Uber, 2022.

## Bối cảnh
Mỗi host ở Uber có một proxy dùng chung cho mọi container trên đó. Proxy giữ sẵn kết nối tới backend. Nếu service 10.000 instance gọi service 10.000 instance khác và ai cũng nối với ai, sẽ có 100 triệu kết nối TCP.

Nên mỗi proxy chỉ nối tới một **subset** ngẫu nhiên. Cỡ subset ban đầu là số cố định, chủ service chỉnh tay nếu cần.

## Vì sao cỡ cố định không ổn
- Ít bên gọi thì ngẫu nhiên không đều: có backend được nhiều proxy chọn, có backend không ai chọn.
- Trên thực tế, service càng lớn cũng không tự đều ra, vì số instance hai bên lệch nhau và request nặng nhẹ khác nhau.
- Nhiều container cùng host gọi cùng một service thì dồn vào cùng một subset.
- Số đúng hôm nay có thể sai tháng sau, nên team mesh phải chỉnh lại liên tục cùng chủ service.

## Thay đổi chính
Proxy gửi nhiều request thì phải nối rộng hơn. Muốn vậy nó cần biết mình chiếm bao nhiêu phần của tổng.

1. Mỗi proxy báo lượng traffic của mình lên control plane, vốn đã có sẵn cho việc khác.
2. Control plane cộng lại toàn cục, gửi tổng về mọi proxy trong vài giây.
3. Proxy tính cỡ subset = số backend × phần traffic của mình × một hằng số.

Các proxy không phối hợp với nhau, và backend vẫn được chọn ngẫu nhiên.

## Kết quả
Từ khi xong, không còn chủ service nào phàn nàn về subset. Trong 36 service khó nhất, vốn đã được chỉnh tay, 17 service giảm hơn 10% CPU p99, có cái tới 40%. Uber nói họ không có con số tổng đáng tin: không đặt A/B test từ đầu, và COVID làm lệch mọi số liệu.

## Cái giá
- Phải đặt mức tối thiểu cho subset, vì có bên gọi ít mà mỗi request rất nặng.
- Vài tháng sau, khi các service chuyển sang HTTP/2, một số ít host có hàng nghìn kết nối và proxy ngốn bộ nhớ. Họ đặt trần số kết nối.
- Rollout mất khoảng 6 tháng, phần cuối lâu nhất.

## Bài học cho SWE
- Khi một thông số phải chỉnh tay cho từng service thì tìm tín hiệu để nó tự tính (vì traffic đổi thì số cũ sai).
- Khi tối ưu cả hệ thống thì đặt nhóm đối chứng trước (vì sau đó không tách được phần mình làm ra).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[he-thong-do-tre-thap]]
- [[uber-2024-can-tai-hardware-khac-nhau]] (phần tiếp) · [[dropbox-2019-bandaid-load-balancing]] · [[stripe-2026-data-plane-proxy]]
