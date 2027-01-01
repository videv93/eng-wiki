---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-11-17 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2019/11/17/video-engineering/copa/"
tags: "COPA, Congestion control, QUIC, CUBIC, BBR, Facebook Live, Goodput, RTT, Retransmission, Network policing, Adaptive bitrate, Userspace transport"
concepts: ["he-thong-do-tre-thap", "thu-nghiem-ab-va-experimentation", "transport-protocol"]
fulltext: true
---
# Evaluating COPA congestion control for improved video performance (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/11/17/video-engineering/copa/)

> Theo Facebook, 2019. Số liệu là theo bài (A/B test trên Facebook Live Android, delta cố định 0,04, encoder giới hạn 3 Mbps).

## Bối cảnh
- Tuỳ trải nghiệm video, đánh đổi giữa chất lượng và latency khác nhau: video tương tác chấp nhận chất lượng giảm để tránh stall, video chất lượng cao chấp nhận queueing delay. Facebook muốn một congestion control algorithm duy nhất có thể chỉnh cho nhiều nhu cầu.
- Đưa thuật toán nghiên cứu vào thực tế trước đây đòi sửa Linux kernel; với QUIC, cả transport stack chạy ở userspace nên thử nghiệm và deploy dễ hơn.

## Thay đổi chính
Facebook cài COPA (thuật toán congestion control dựa trên delay, thiết kế ở MIT) trên QUIC và thử trên Facebook Live Android (2019):
1. Phone quay video; adaptive bit rate đo goodput và chỉnh bit rate encode; QUIC đẩy video lên server Facebook để encode lại cho người xem.
2. COPA có một tham số delta: delta cao nhạy với delay hơn và cho throughput thấp hơn, delta thấp thì goodput cao hơn nhưng delay nhiều hơn. Bài dùng delta cố định 0,04, không có competitive mode.
3. A/B test so với CUBIC (mặc định của Linux) và BBR v1 trên các session toàn cầu, chủ yếu từ Mỹ, Mexico, Ấn Độ, Indonesia, Việt Nam, Thái Lan.

Kết quả so với CUBIC: RTT quan sát ở application P50 từ 499 ms còn 479 ms (COPA) và 462 ms (BBR); P90 từ 5,4 giây còn 3,9 giây với COPA (giảm 27%), BBR giảm ít hơn. Goodput P50 tăng 16,3% với COPA, 5,5% với BBR; P10 tăng 6,2% và 4,8%. Transport RTT P75 giảm 35% (COPA) và 10% (BBR); P95 giảm 45% và 16%.

## Vì sao
- COPA không coi packet loss là tín hiệu congestion; nó giảm CWND khi queueing delay tăng, nên thấy congestion trước khi packet loss. Do đó với khoảng 90% user COPA cho ít retransmission hơn: retransmission overhead bằng một phần tư CUBIC với khoảng 75% user.
- Với 10% user cuối, retransmission của COPA cao gấp 4–5 lần CUBIC trong khi RTT lại thấp. Facebook thấy loss tăng nhưng queueing delay giảm và retransmission thay đổi mạnh theo ASN, nên cho rằng đó là network policing (nhà mạng cắt tail packet vượt tốc độ cho phép); bài nói buffer ngắn cũng có thể gây ra tương tự.

## Cái giá
Test mới ở một cực: tối ưu throughput với delta rất thấp, chưa thử cực yêu cầu latency cực thấp. Bài không nêu tác động của COPA lên luồng cạnh tranh và độ TCP-friendly; còn nhiều retransmission ở tail. Hướng xử lý có competitive mode, giảm CWND theo loss (nguy cơ phản ứng với loss ngẫu nhiên và mất lợi thế throughput) hoặc nhận diện policing như BBR v1. Bài lưu ý BBR đang đổi nên so sánh có thể khác về sau.

## Bài học cho SWE
- Khi cần thử congestion control mới mà không muốn sửa kernel thì chạy transport ở userspace (QUIC) và A/B test trên traffic thật (vì deploy và rollback rẻ).
- Khi một thuật toán dựa trên delay cho retransmission tăng nhưng RTT giảm ở tail thì kiểm tra theo ASN trước khi kết luận lỗi (vì có thể là network policing chứ không phải congestion).

## Liên quan
- [[transport-protocol]]
- [[he-thong-do-tre-thap]] · [[thu-nghiem-ab-va-experimentation]]
- [[meta-2020-quic]] · [[meta-2020-live-streaming]]
