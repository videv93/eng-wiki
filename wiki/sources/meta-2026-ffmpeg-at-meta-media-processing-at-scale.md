---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-03-02 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hạ tầng phát triển"
url: "https://engineering.fb.com/2026/03/02/video-engineering/ffmpeg-at-meta-media-processing-at-scale/"
tags: "FFmpeg, Fork, Upstream, Multi-lane transcoding, In-loop decoding, MSVP, VOD, Livestream"
concepts: ["quan-ly-fleet-va-migrate-code", "chi-phi-ha-tang"]
fulltext: true
---
# Bỏ internal fork của FFmpeg, dùng upstream (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/03/02/video-engineering/ffmpeg-at-meta-media-processing-at-scale/)

> Theo Meta, 2026. Bài không nêu số đo hiệu năng cho phần upstream.

## Bối cảnh
Meta chạy `ffmpeg` và `ffprobe` hàng chục tỉ lần mỗi ngày, hơn 1 tỉ video upload mỗi ngày (2026). Nhiều năm Meta dùng một internal fork để có hai thứ chưa có upstream: threaded multi-lane encoding và real-time quality metrics. Fork lệch dần khỏi upstream, trong khi upstream thêm codec, format và độ tin cậy. Meta phải chạy cả hai, tính năng lệch nhau và rebase dễ gây regression.

## Thay đổi chính
Meta cùng developer FFmpeg, FFlabs và VideoLAN đưa hai tính năng lên upstream rồi bỏ fork cho mọi pipeline VOD và livestream:
1. Multi-lane transcoding: một command line decode một lần rồi đưa frame tới encoder từng lane (resolution, codec, framerate khác nhau cho DASH). Các encoder chạy song song theo frame từ FFmpeg 6.0, xong ở 8.0, đợt refactor phức tạp nhất của FFmpeg sau nhiều thập kỷ.
2. Real-time quality metrics: chèn decoder sau mỗi encoder để so frame sau nén với trước nén, ra PSNR, SSIM, VMAF trong một command line (in-loop decoding, từ 7.0). Cách cũ chạy command riêng sau khi encode, không hợp livestream.

## Cái giá
Patch cho MSVP (ASIC transcode của Meta) vẫn giữ nội bộ vì upstream không có phần cứng để test; Meta tự rebase và validate kỹ mỗi lần nâng cấp. MSVP đi qua API phần cứng chuẩn của FFmpeg. Bài không nêu số đo hiệu năng.

## Bài học cho SWE
- Khi internal fork lệch upstream thì đưa tính năng nền lên upstream rồi bỏ fork (vì mỗi lần rebase là một rủi ro regression).

## Liên quan
- [[quan-ly-fleet-va-migrate-code]] · [[chi-phi-ha-tang]]
- [[meta-2025-video-invisible-watermarking-at-scale]]
