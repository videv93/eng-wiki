---
type: "source"
company: "Meta"
year: 2023
year_note: "Bài đăng 2023-02-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Kiến trúc"
url: "https://engineering.fb.com/2023/02/21/video-engineering/av1-codec-facebook-instagram-reels/"
tags: "AV1, Video codec, SVT-AV1, dav1d, Adaptive bitrate, Reels, Convex hull, Android decoding"
concepts: ["he-thong-do-tre-thap", "chi-phi-ha-tang"]
fulltext: true
---
# How Meta brought AV1 to Reels (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/02/21/video-engineering/av1-codec-facebook-instagram-reels/)

> Số liệu là theo Meta, năm 2023 (rollout iPhone đầu 2022).

## Bối cảnh
- Meta coi AV1 là codec khả thi nhất cho vài năm tới: chuẩn royalty-free của AOM (Meta là thành viên sáng lập), hiệu quả nén hơn VP9 và HEVC khoảng 30%. Mục tiêu là cải thiện playback so với AVC và VP9 mà vẫn đưa giá trị thật cho user.
- Khó nhất là decode phía client.

## Thay đổi chính
1. **Encoder:** benchmark nhiều encoder (kết quả công bố cùng Intel) rồi dùng SVT-AV1: 13 preset phủ dải complexity hơn 1000 lần; preset M12 có complexity tương đương x264 veryfast nhưng hiệu quả hơn khoảng 30%; M8 hiệu quả ngang libvp9 preset 0 nhưng nhanh gần 10 lần; tuỳ chọn `-fast-decode` giúp software decode nhanh hơn với mất ít hiệu quả.
2. **Encode ABR hai giai đoạn (hybrid hardware/software):** lúc upload, hardware AVC encode và chỉ lưu thông tin quality và bit rate (không lưu bitstream); khi watch time dự kiến vượt ngưỡng thì encode giai đoạn hai bằng software AVC, VP9 hoặc AV1 tại các điểm (resolution, CRF) trên convex hull của 35 điểm rate-distortion. AV1 cắm vào giai đoạn hai; đã chạy cho Facebook Reels và có heuristic tương tự cho Instagram Reels.
3. **Decoder:** sau khi benchmark tài nguyên, crash, độ phản hồi và frame drop, chọn dav1d cho player iOS và Android. Trên iOS, hai đến bốn thread là đủ, thêm chỉ tốn memory và pin; một binary dav1d hỗ trợ cả 8 và 10 bit cho HDR.
4. **Android:** A/B test local và diện rộng trên nhiều model; logging lỗi decoder gửi về để debug; chạy hardware VP9 cùng software AV1 trong một stream (manifest hỗn hợp, đổi lane ABR giữa stream); xử lý khởi tạo decoder chậm làm trễ vài frame đầu, nhất là Reels vì user lướt liên tục.
5. **Rollout:** một số phone (Pixel 6 Pro, Galaxy S21) có hardware decode AV1, sẽ bật sau và test diện rộng khi nhiều máy hỗ trợ.

## Vì sao
- Với video độ phân giải thấp, AV1 giảm bit rate ít hơn nên khó thấy cải thiện ở phone Android yếu; cũng khó phân loại performance Android vì có hàng nghìn model, nên phải kiểm tra thiết bị đủ mạnh để decode real-time trước A/B test diện rộng. Meta đang thử manifest hỗn hợp codec để phone yếu vẫn xem được.
- Kết quả iPhone tuần đầu với Facebook Reels (2022): FB-MOS playback tăng khoảng 0,6 điểm, bit rate trung bình giảm 12%, watch time bằng AV1 lên khoảng 70%.
- Bài không nêu số liệu cho Android và chi phí encode.

## Bài học cho SWE
- Khi đổi codec ở quy mô lớn, chỉ encode bản tốn kém sau khi video chứng tỏ đáng (vì watch time dự kiến quyết định bù được chi phí encode).
- Khi decode phải chạy bằng software trên nhiều máy, kiểm tra năng lực thiết bị trước khi bật và đo thread, memory, pin (vì thêm thread chỉ tốn tài nguyên mà không tăng performance).

## Liên quan
- [[he-thong-do-tre-thap]] · [[chi-phi-ha-tang]]
- [[meta-2022-instagram-video-compute]] · [[meta-2024-video-delivery-system]]
