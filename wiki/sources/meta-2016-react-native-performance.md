---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-03-28 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2016/03/28/android/dive-into-react-native-performance/"
tags: "React Native, Startup time, CT-Scan, Performance markers, Lazy require, Relay cache, Bridge, Batching, De-batching, JavaScriptCore"
concepts: ["kien-truc-frontend", "batching-va-round-trip"]
fulltext: true
---
# Dive into React Native performance (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/03/28/android/dive-into-react-native-performance/)

> Theo Facebook, 2016. Thiết kế bridge bất đồng bộ ban đầu: [[meta-2015-react-native]]; đo bằng [[meta-2015-ct-scan-mobile-performance]].

## Bối cảnh
- Facebook chuyển Events Dashboard trong app iOS sang React Native để đo startup, vì bản native đã tối ưu kỹ và là trải nghiệm "list tương tác" điển hình. Lúc đầu startup mất hai giây trên iPhone 5.

## Thay đổi chính
- **Đo trước:** test CT-Scan tự động mở/đóng màn hình 50 lần, đo từ lúc chạm tới lúc event hiện, kèm marker cho sáu bước (khởi tạo native và JS VM, nạp bundle, chạy app code và dựng Relay query, đọc disk cache, JS render, layout FlexBox và tạo view). Quy tắc: không bao giờ để test regress; developer chạy được trên một commit trước khi push. Trace xem bằng catapult để thấy chỗ chặn giữa các thread.
- **Làm ít đi:** bỏ helper `require`/Babel chỉ dành cho website (tác động cao); nạp bundle dạng ASCII để JavaScriptCore khỏi chuyển UTF-8 sang UCS-2; bỏ code `__DEV__` bằng Babel transform; sinh câu mô tả "bạn nào sẽ đi" trên server.
- **Lên lịch lại:**
  - Lazy require, lazy native module, lazy touch binding trên text.
  - Relay đọc disk cache tăng dần, chỉ phần query cần, thay vì đọc cả cache (tác động cao).
  - **De-batching bridge call** (tác động cao): gom call JS → native tưởng giảm overhead, nhưng overhead đó không phải bottleneck; hoãn call UI hay đọc cache để chờ gom lại làm native thread chờ theo. Ngược lại, gom đọc nhiều key trong Relay cache lại thắng rõ.
  - Gửi layout ngay khi sẵn sàng để UI manager chạy song song với JS thread; hoãn query popular events để giảm tranh chấp lúc dựng màn hình đầu.
- Startup nhanh gấp đôi; phần lớn sửa ở tầng framework nên app khác được hưởng khi nâng version.

## Vì sao
- Mỗi call qua bridge đều bất đồng bộ; khi chi phí cố định của call nhỏ, việc hoãn để batch chỉ cộng thêm thời gian chờ cho thread phía bên kia, còn gom đọc nhiều key của Relay cache thì cải thiện rõ. Phần giảm I/O đến từ incremental cache read: chỉ đọc phần cache mà query cần. Bài không nêu cái giá của các thay đổi lazy.

## Bài học cho SWE
- Khi định batch call qua một ranh giới thì đo xem chi phí cố định mỗi call có thật là bottleneck không (vì hoãn để gom có thể làm phía nhận ngồi chờ).
- Khi tối ưu startup thì đặt một test tự động không được regress và cho developer chạy trên từng commit (vì test chạy liên tục bắt regression, và developer xem phân tích chi tiết của commit trước khi push).

## Liên quan
- [[kien-truc-frontend]] · [[batching-va-round-trip]]
- [[meta-2015-react-native]] · [[meta-2015-react-native-android]] · [[meta-2015-ios-start-time]]
