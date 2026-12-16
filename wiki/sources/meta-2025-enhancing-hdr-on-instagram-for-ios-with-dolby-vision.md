---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-11-17 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2025/11/17/ios/enhancing-hdr-on-instagram-for-ios-with-dolby-vision/"
tags: "Dolby Vision, amve, HDR, AV1, FFmpeg, A/B test, AVSampleBufferDisplayLayer, Instagram"
concepts: ["thu-nghiem-ab-va-experimentation", "he-thong-do-tre-thap"]
fulltext: true
---
# Dolby Vision và amve trên Instagram iOS (Meta, 2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2025/11/17/ios/enhancing-hdr-on-instagram-for-ios-with-dolby-vision/)

> Theo Meta, 2025. Số đo bitrate (100 kbps, 25 kbps) là của Meta; đo độ sáng do Dolby thực hiện.

## Bối cảnh
Video HDR quay bằng iPhone mang hai loại metadata: amve (đặc tính môi trường xem) và Dolby Vision. Instagram và Facebook iOS hỗ trợ HDR từ 2022, nhưng các encoding phái sinh đều làm bằng FFmpeg, vốn không hỗ trợ hai loại metadata này, nên pipeline server làm rơi chúng; hình không đúng ý đồ, rõ nhất khi độ sáng màn hình thấp (2025). Vòng đời video có ba chặng: client encode HEVC Main 10 và sinh metadata; server transcode ra SDR, VP9 và (video phổ biến) AV1; player iOS đưa frame vào `AVSampleBufferDisplayLayer`.

## Thay đổi chính
Với amve, năm 2022 Meta thấy mọi frame có cùng giá trị nên hardcode vào player; 2024 đóng góp hỗ trợ amve vào FFmpeg và thêm logging để kiểm giả định này. Dolby Vision khó hơn:
1. iPhone dùng profile 8.4 (HEVC), nhưng Meta không phát HEVC. Meta chuyển sang profile 10 để mang Dolby Vision trong AV1, cùng nhà phát triển FFmpeg làm trọn profile 8 và 10 (HEVC 8.4 sang AV1 10.4 qua libaom và libsvtav1), sửa thêm dav1d và Shaka packager.
2. Player decode độc lập nên không nhận Dolby Vision miễn phí như HEVC gốc; Meta tự trích metadata từ AV1 và đóng gói đúng format Apple chờ.
3. Dolby đo độ sáng bài đăng có và không có metadata ở nhiều mức brightness: có metadata thì độ sáng nội dung bám theo cài đặt màn hình sát hơn.

## Vì sao
A/B test cần hai flavor của mỗi video, một có metadata. Test đầu trên Reels (2024) cho kết quả xấu: metadata tăng khoảng 100 kbps mỗi video, load chậm hơn nên user lướt sang video khác. Dolby có định dạng nén giảm overhead 4 lần, còn khoảng 25 kbps; Meta viết bitstream filter nén và decompress ở client (khoảng 2000 dòng). Test sau cho thấy user dành nhiều thời gian trong app hơn; Meta quy cho việc xem HDR trong môi trường tối đỡ mỏi mắt. Từ 6/2025 mọi AV1 phái sinh từ HDR iPhone đều mang metadata.

## Cái giá
Metadata cộng bitrate và code client (decompress). VP9 không có chỗ mang metadata, nên Dolby Vision chưa dùng được ở VP9.

## Bài học cho SWE
- Khi thêm payload vào mọi video thì A/B test cả chi phí tải (vì 100 kbps đủ làm engagement giảm ở biên).
- Khi toolchain nền (FFmpeg, packager) thiếu hỗ trợ thì đóng góp upstream thay vì vá nội bộ (vì cùng một thay đổi cần cho cả encode lẫn packaging).

## Liên quan
- [[thu-nghiem-ab-va-experimentation]] · [[he-thong-do-tre-thap]]
- [[meta-2023-av1-reels]] · [[meta-2026-ffmpeg-at-meta-media-processing-at-scale]]
