---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-11-04 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/11/04/video-engineering/instagram-video-processing-encoding-reduction/"
tags: "Instagram, Video encoding, ABR, Progressive encoding, Transcoding, DASH, Compute efficiency, A/B test, Capacity"
concepts: ["chi-phi-ha-tang", "thu-nghiem-ab-va-experimentation"]
fulltext: true
---
# Reducing Instagram's basic video compute time by 94 percent (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2022/11/04/video-engineering/instagram-video-processing-encoding-reduction/)

> Số liệu là theo Meta, năm 2022.

## Bối cảnh
- Đầu 2021, dự báo cho thấy trong 12 tháng Instagram sẽ không đủ capacity để xử lý video upload.
- Mỗi video có hai loại encoding: loại "minimum functionality" chạy trên mọi client (ABR cơ bản và progressive cho app cũ không hỗ trợ ABR), và loại advanced nén tốt hơn. Hơn 80% compute dành cho loại minimum, trong khi advanced chỉ phủ 15% watch time.

## Thay đổi chính
Hai bộ encoding cơ bản dùng cùng codec, chỉ khác profile và preset. Thay vì transcode ABR từ file gốc, Instagram lấy frame của bản progressive rồi đóng gói lại thành cấu trúc ABR kèm manifest. Ví dụ của bài: transcode video 23 giây sang 720p mất 86 giây CPU, đóng gói lại chỉ mất 0,36 giây.
Để chứng minh trước khi ship, team dựng framework nhân bản một phần nhỏ traffic qua pool test và pool control cùng sức xử lý, lưu encoding vào namespace riêng, và lúc phát mỗi người chỉ thấy encoding của một catalog.

## Vì sao
- So ABR cơ bản trước và sau sẽ chỉ thấy regression, vì bản đóng gói lại nén kém hơn. Phải đo hiệu ứng ròng: compute dư ra được dùng cho thêm encoding advanced.
- Kết quả: chi phí tạo ABR cơ bản giảm 94%, watch time phủ bởi encoding advanced tăng 33%.
- Cái giá theo bài: ABR cơ bản mất một phần hiệu quả nén.

## Bài học cho SWE
- Khi hai output gần như cùng setting, thử tái dùng output này cho output kia thay vì tính lại từ đầu, vì việc đắt thường là encode chứ không phải đóng gói.
- Khi thay đổi làm một metric cục bộ xấu đi để metric toàn cục tốt lên, A/B test bằng hai pool tách biệt cả lúc tạo lẫn lúc phát, vì so trước và sau trên metric cục bộ chỉ cho thấy regression.

## Liên quan
- [[chi-phi-ha-tang]] · [[thu-nghiem-ab-va-experimentation]]
- [[meta-2020-live-streaming]]
