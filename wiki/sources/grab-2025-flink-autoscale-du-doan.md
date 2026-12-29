---
type: "source"
company: "Grab"
year: 2025
year_note: "Ngày trong metadata: 2025-10-30."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.grab.com/ml-predictive-autoscaling-for-flink"
tags: "Flink, HPA, Predictive autoscaling, Time series forecast, Regression"
concepts: ["stream-processing", "chi-phi-ha-tang", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Autoscale Flink bằng dự báo, vì chính việc scale làm tải tăng (Grab, 2025)

**[[grab]] · 2025 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.grab.com/ml-predictive-autoscaling-for-flink)

> Số liệu là theo Grab, 2025.

## Bối cảnh
Trong một năm, số ứng dụng Flink ở Grab tăng 2,5 lần, một phần nhờ Flink SQL. Nhiều người viết job không biết nên đặt bao nhiêu CPU, thường thử dần rồi đặt dư.

## Vì sao HPA không hợp
Flink đổi parallelism thì phải khởi động lại từ checkpoint gần nhất, rồi đọc lại phần đã xử lý và phần dồn lúc dừng. Do đó mỗi lần scale đều tạo một đỉnh tải **giả**: CPU từ 0,5 lên gần 2,5 core, latency lên tới 3 phút dù traffic không đổi.

HPA thấy đỉnh đó thì scale tiếp. Trong một ca thật:
1. Traffic tăng, latency tăng, HPA thêm máy.
2. Job khởi động lại, tải tăng thêm, HPA lại thêm máy.
3. Latency P99 lên gần **một giờ**.
4. Vòng lặp chỉ dừng khi chạm trần 300 slot, bằng số partition của topic. Không còn bị khởi động lại, job mới đuổi kịp.
5. Latency đẹp rồi thì HPA lại giảm máy dù traffic đang lên, gây 6 lần khởi động lại trong 30 phút.

## Predictive Resource Advisor
Mấu chốt là chọn tín hiệu không bị chính việc scale làm nhiễu: **throughput của topic nguồn**. Nó chỉ phụ thuộc bên ghi.

1. Model thứ nhất học throughput theo thời gian và dự báo khoảng sắp tới.
2. Model thứ hai là hồi quy từ throughput ra CPU, chỉ học từ những lúc job chạy ổn định.
3. Ghép hai model, cộng khoảng an toàn, ra số CPU cần.
4. Controller chỉnh CPU của **từng TaskManager**, không thêm máy, vì số máy đã bị chặn bởi số partition.

Nhờ dự báo, việc scale xảy ra trước khi tải tới, và mỗi lần đi thẳng tới con số cần.

## Kết quả
Dùng cho hơn 50% ứng dụng phù hợp, chi phí cloud giảm trung bình hơn 35%.

## Cái giá
Mỗi lần chỉnh vẫn là một lần khởi động lại. Trong thử nghiệm, pipeline có autoscale khởi động lại 9 lần một ngày, latency có lúc hơn 4 phút; pipeline cố định luôn dưới một giây. Vì vậy chỉ hợp với job đọc Kafka, tải theo mùa và chịu được gián đoạn. Bộ nhớ vẫn phải chỉnh tay.

## Bài học cho SWE
- Khi autoscaler dùng một số đo thì kiểm xem chính việc scale có làm số đó xấu đi không (vì nếu có, nó sẽ tự đuổi theo mình).
- Khi scale tốn một lần khởi động lại thì tính trước và làm ít lần (vì đi từng bước nhỏ nhân chi phí đó lên).

## Liên quan
- [[stream-processing]] · [[chi-phi-ha-tang]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2020-turbine]] (autoscaler có dự đoán cho stream) · [[zalando-2026-thundering-herd-circuit-breaker]] (HPA cũng nhìn sai tín hiệu)
