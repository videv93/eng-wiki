---
type: "source"
company: "Meta"
year: 2022
year_note: "Bài đăng 2022-06-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Kiến trúc"
url: "https://engineering.fb.com/2022/06/09/web/cloud-gaming-infrastructure/"
tags: "Cloud gaming, Edge computing, GPU, Twine, WebRTC, SRTP, UDP, Jitter buffer, Latency"
concepts: ["he-thong-do-tre-thap", "realtime-va-fan-out", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Under the hood: Meta's cloud gaming infrastructure (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2022/06/09/web/cloud-gaming-infrastructure/)

> Số liệu là theo Meta, năm 2022. Bài không nêu con số latency, số site edge hay số game.

## Bối cảnh
- Facebook Gaming chạy game stream từ cloud để user chơi không cần phần cứng mạnh. Bài nêu ba yêu cầu: end-to-end latency thấp với jitter tối thiểu của video và audio; nhiều game chạy chung một server cho kinh tế; an toàn trước tấn công network mà vẫn bền và hiệu quả.

## Thay đổi chính
1. **Edge:** data center của Meta không đủ latency thấp cho game, nên hạ tầng đặt ở các edge site trong thành phố lớn, gần người chơi về network distance.
2. **Hosting:** mỗi edge site dùng chung một môi trường host trên GPU NVIDIA thế hệ Ampere; Twine (cluster management) điều phối game server, cùng các orchestration service quản lý streaming signal. Container riêng cho game Windows (tích hợp PlayGiga) và Android, nhưng một orchestration system hợp nhất để quản lý capacity linh hoạt giữa hai nền tảng.
3. **Streaming:** chọn WebRTC với SRTP để gửi input của user và frame video/audio. Luồng đầu: bắt click, game server render frame, copy frame ra, encode, đóng gói vào gói UDP, gửi về, client có jitter buffer rồi decode và hiển thị.
4. **Luồng hiện tại:** encode bằng GPU, nên frame render xong nằm trong GPU memory tới khi encode, không tốn bandwidth PCI bus, frame mã hoá còn nhỏ hơn frame thô. Phía client dùng hardware decode, gửi video sớm hơn audio một chút, và tận dụng khoảng trống giữa hai frame của màn hình (30 hay 60 fps) để hấp thụ jitter.
5. **Bảo mật:** threat modeling, security code review, fuzz testing; hạ tầng cloud gaming cô lập hoàn toàn khỏi core data infrastructure của Meta để không thành điểm vào tấn công hệ thống khác.

## Vì sao
- Bài so sánh: đưa site edge lại gần người chơi giảm latency video và audio nhiều hơn cả việc chuyển toàn bộ streaming pipeline sang GPU.
- Mỗi bước trong chuỗi click → render → encode → gửi → decode tốn một ít thời gian và cộng dồn thành lag; bỏ bước copy qua main memory bằng GPU encode là cách cắt bớt.
- WebRTC/SRTP được chọn sau khi cân nhắc độ trưởng thành và tương thích của công nghệ.
- Cái giá: kết hợp edge, GPU virtualization và streaming làm hệ thống rất phức tạp, kế thừa luôn rủi ro bảo mật của Windows và Android cùng nguy cơ DDoS. Bài không nêu số liệu đo trước/sau.

## Bài học cho SWE
- Khi latency end-to-end là yêu cầu cứng, hãy đặt compute gần user trước rồi mới tối ưu pipeline (vì theo bài, khoảng cách network cắt latency nhiều hơn tối ưu GPU).
- Khi pipeline xử lý frame gồm nhiều bước copy, giữ dữ liệu trong GPU memory đến lúc encode (vì mỗi lần copy qua PCI bus vừa tốn bandwidth vừa cộng thêm latency).

## Liên quan
- [[he-thong-do-tre-thap]] · [[realtime-va-fan-out]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2019-twine]] · [[meta-2020-live-streaming]] · [[meta-2020-twine-shared-infrastructure]]
