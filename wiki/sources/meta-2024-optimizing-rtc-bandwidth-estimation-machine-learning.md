---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-03-20 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2024/03/20/networking-traffic/optimizing-rtc-bandwidth-estimation-machine-learning/"
tags: "Bandwidth estimation, WebRTC, GCC, Congestion control, LSTM, Packet loss, Network characterization, Congestion prediction, RTC"
concepts: ["he-thong-do-tre-thap", "nen-tang-ml", "transport-protocol"]
fulltext: true
---
# ML cho bandwidth estimation trong RTC (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/03/20/networking-traffic/optimizing-rtc-bandwidth-estimation-machine-learning/)

> Theo Meta, 2024. Số liệu là delta của metric trong A/B test trên production client, kèm khoảng sai số; bài không nêu đơn vị hay baseline tuyệt đối.

## Bối cảnh
Module bandwidth estimation (BWE) của Meta dựa trên Google Congestion Controller (GCC) của WebRTC và đã được tune tham số nhiều lần, nên phức tạp dần (2024):
- Tune cho user bandwidth cao thường làm reliability của user bandwidth thấp tệ đi, và ngược lại.
- Thiếu điều kiện network thật khi thử nghiệm nên chỉnh tham số mất nhiều vòng; sau rollout không biết tham số còn hợp loại network đó không.
- Kết quả là nhiều nhánh logic cho engineer duy trì.

## Thay đổi chính
Meta thay luật tay bằng mô hình ML nhận diện loại network, rồi dùng cấu hình tune offline cho loại đó:
1. Train offline trên time series từ call production và simulation (dùng FBLearner), model PyTorch được gửi tới client khi bắt đầu call.
2. Model gồm LSTM cho time series (ra vector 16×1) ghép với dense layer cho feature tổng hợp, rồi qua một fully connected layer.
3. Phân loại packet loss ngẫu nhiên và congestion theo 10 giây gần nhất. Gặp loss ngẫu nhiên, BWE tăng ngưỡng chịu loss (giữ bitrate), ramp-up nhanh hơn ở link rộng, và gửi thêm gói forward-error correction.
4. Dự đoán congestion cho user bandwidth thấp: dự báo trong cửa sổ 4 giây tiếp theo việc RTT tăng vọt rồi packet loss, để phản ứng trước khi video đứng. Nhãn lấy từ log production vì simulation khó bao phủ các kiểu congestion thật.

## Kết quả (A/B test, delta metric)
- Congestion prediction: connection drop rate −0,33, peer video freeze −0,75.
- Loss ngẫu nhiên ở bandwidth cao: video freeze −0,38, total talk time +0,15.
- Phân loại cellular bandwidth thấp: connection drop −0,20, video freeze −0,65; cellular bandwidth cao: video sent bitrate +0,43.

## Vì sao
Ground truth cho congestion prediction có sẵn sau khi cửa sổ tương lai trôi qua, nên so được dự đoán 4 giây trước với thực tế; còn network characterization không có ground truth nên chỉ kiểm bằng kết quả A/B.

## Cái giá
Hiệu quả phụ thuộc chất lượng dữ liệu và nhãn. Mỗi model riêng khiến tải model và inference bị lặp; Meta định gộp thành một model multi-task với shared representation.

## Bài học cho SWE
- Khi hành vi tune tay phụ thuộc điều kiện network thì tách "nhận diện loại network" khỏi "tham số cho loại đó" và tune offline bằng simulation (vì từng loại được tối ưu và theo dõi riêng).
- Khi cần huấn luyện model dự đoán sự kiện sắp tới thì gán nhãn từ log production bằng cửa sổ quá khứ/tương lai (vì simulation không phủ hết các kiểu congestion thật).

## Liên quan
- [[transport-protocol]]
- [[he-thong-do-tre-thap]] · [[nen-tang-ml]]
- [[meta-2019-copa]] · [[meta-2020-quic]]
