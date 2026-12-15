---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-06-22 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2026/06/22/video-engineering/adopting-av1-for-real-time-communication-rtc-meta/"
tags: "AV1, RTC, Rate control, VBV, Error resilience, Long-term reference, Temporal layer, Device eligibility, dav1d"
concepts: ["he-thong-do-tre-thap", "realtime-va-fan-out"]
fulltext: true
---
# Đưa AV1 vào real-time communication (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/06/22/video-engineering/adopting-av1-for-real-time-communication-rtc-meta/)

> Theo Meta, 2026. Số đo bitrate và power là của Meta, trên thiết bị và cấu hình sản phẩm cụ thể.

## Bối cảnh
Meta đưa AV1 vào video call trên thiết bị cao cấp từ 2023 và đến 2026 bật cho phần lớn thiết bị mobile trong Meta RTC. Động lực là cùng chất lượng hình với ít bandwidth hơn: offline, AV1 giảm ít nhất 20% bitrate so với H.264 trên thiết bị tầm thấp và trung với setting sản phẩm; ở 100 kbps hình AV1 rõ hơn nhiều, và palette mode với intra-block copy giúp nội dung màn hình. RTC cần latency end-to-end dưới khoảng 300 ms, nên không dùng được multi-pass encoding hay buffer lớn, và bitrate spike gây freeze.

## Thay đổi chính
1. Encoder: open-source encoder tốn thêm 14% điện trên Pixel 8, nên Meta dùng encoder nội bộ có preset ultra-low-complexity ngang H.264, chọn preset theo năng lực thiết bị. Decoder chọn dav1d sau A/B test vì tiết kiệm điện và ổn định. Binary size tăng 1,7 MB với libAOM; tải component riêng hay lỗi download, nên giảm trực tiếp (bỏ quantization matrix tiết kiệm 60 kB, đóng góp cho dav1d, dùng codec của platform).
2. Device eligibility: lọc theo memory, năm ra mắt, bản Android đều không đáng tin; Meta dùng model ML dựa trên thống kê hiệu năng thật, cho ra `rtc_score`; V1.1 (8/2025) mở rộng traffic rồi V2 tách hai tầng cao cấp và thấp.
3. Thích nghi lúc gọi: ngay cả máy 2023 tám nhân vẫn không encode nổi 320×180@15fps (nghi throttle CPU), nên có adaptive encoder preset theo encoding latency, và chuyển về H.264 khi encoding hoặc decoding latency của peer quá cao hoặc pin yếu. Máy tầm trung decode được AV1 nhưng không encode được thì dùng asymmetric codec.
4. Rate control: giữ VBV delay dưới khoảng 200 ms bằng cách giảm bitrate frame sau khi overshoot và khống chế bitrate của key frame; undershoot cũng hại vì làm bandwidth estimation sai và ramp-up chậm. Reference Picture Resampling đổi resolution mà không cần key frame.
5. Error resilience: temporal layer (FEC bảo vệ base layer) và long-term reference (LTR) để hồi phục mất packet mà không cần key frame lớn khoảng 10 lần frame P; LTR cần ACK qua RTP header extension riêng.

## Cái giá
Temporal layer kém hiệu quả nén hơn nên chỉ bật khi network mất packet hoặc không ổn định. LTR cũng giảm nhẹ hiệu quả nén. Group call khó hơn vì phải decode nhiều stream; bài cho rằng cần hardware AV1.

## Bài học cho SWE
- Khi thêm codec nặng hơn vào RTC thì quyết định codec theo encoding/decoding latency đo trong cuộc gọi (vì tên máy không đủ để dự đoán khả năng real-time).
- Khi rate control chạy cùng congestion control thì chặn cả overshoot lẫn undershoot (vì undershoot làm bandwidth estimation sai).

## Liên quan
- [[he-thong-do-tre-thap]] · [[realtime-va-fan-out]]
- [[meta-2023-av1-reels]] · [[meta-2024-optimizing-rtc-bandwidth-estimation-machine-learning]]
