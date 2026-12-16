---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-11-04 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2025/11/04/video-engineering/video-invisible-watermarking-at-scale/"
tags: "Invisible watermarking, Content provenance, FFmpeg, GPU, CPU inference, BD-Rate, VMAF, VideoSeal"
concepts: ["chi-phi-ha-tang", "nen-tang-ml"]
fulltext: true
---
# Invisible watermarking cho video ở scale lớn (Meta, 2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/11/04/video-engineering/video-invisible-watermarking-at-scale/)

> Theo Meta, 2025. Số đo là của Meta: latency CPU so với GPU và BD-Rate ban đầu.

## Bối cảnh
Invisible watermarking nhúng tín hiệu mà mắt không thấy nhưng phần mềm đọc được, để gắn provenance cho nội dung: ai đăng video trước, video có phải do AI sinh ra không, quay bằng công cụ nào. Khác metadata, watermark sống qua transcode và chỉnh sửa (2025). Phía embed, Meta chạy FFmpeg với một custom filter tính watermark mask; filter dùng lại được trong pipeline video có sẵn nên không thể đổi sang inference service giữ model warm.

## Thay đổi chính
Meta chuyển phần embed từ GPU sang CPU. Trên GPU gặp ba bottleneck:
1. Data transfer: frame độ phân giải cao chuyển qua lại giữa CPU và GPU, utilization thấp.
2. Inference latency: chạy nhiều request song song trên nhiều GPU của cùng một host làm latency tăng mạnh.
3. Model loading: model nhỏ nhưng load chiếm phần lớn thời gian vì FFmpeg không giữ model warm.

GPU sẵn có cũng không có video encoder, nên frame phải về CPU cho software encoder. Frame batching và threading trong filter không cải thiện gì đáng kể. Benchmark đầu cho thấy CPU chậm hơn hơn 2 lần end-to-end; sau khi chỉnh threading của encoder, decoder, PyTorch và tham số sampling của filter, latency một process CPU nằm trong 5% so với GPU, và chạy nhiều FFmpeg process song song không tăng latency.

## Vì sao
Load test với pool CPU và pool GPU cùng tham số cho kết quả CPU scale tương đương, nên tính capacity và provision đơn giản hơn so với GPU. GPU vẫn nhanh hơn ở riêng phần inference model.

## Cái giá
Bốn metric kéo nhau: latency, bit-accuracy khi detect, visual quality, BD-Rate. Watermark mạnh hơn cho accuracy cao nhưng dễ lộ artifact và tăng bitrate. Bản đầu làm BD-Rate xấu đi khoảng 20%; Meta thêm cách chọn frame để watermark nên BD-Rate giảm nhiều. VMAF và SSIM vẫn cao dù có artifact nhìn thấy, nên phải dùng post-processing riêng và crowdsourced manual inspection; chưa có metric tự động.

## Bài học cho SWE
- Khi workload ML gắn chặt vào pipeline FFmpeg và GPU không có video encoder thì đo CPU trước khi mua thêm GPU (vì data transfer và encode trên CPU có thể làm GPU nghỉ, còn CPU tune đúng đạt gần bằng).
- Khi tối ưu một đặc tính cảm quan thì thêm đánh giá bằng người (vì VMAF và SSIM không bắt được artifact của watermark).

## Liên quan
- [[chi-phi-ha-tang]] · [[nen-tang-ml]]
- [[meta-2023-av1-reels]] · [[meta-2024-video-delivery-system]]
