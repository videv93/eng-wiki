---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-08-24 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/08/24/ios/reducing-fooms-in-the-facebook-ios-app/"
tags: "iOS, Out-of-memory, FOOM, BOOM, UIWebView, WKWebView, Memory leak, CT-Scan, Allocation tracker, Swizzling"
concepts: ["observability-va-monitoring", "kien-truc-frontend"]
fulltext: true
---
# Reducing FOOMs in the Facebook iOS app (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/08/24/ios/reducing-fooms-in-the-facebook-ios-app/)

> Theo Facebook, 2015. Hạ tầng đo dùng lại từ [[meta-2015-ct-scan-mobile-performance]].

## Bối cảnh
- Crash rate đo được giảm, nhưng review trên App Store vẫn kêu app tự tắt. Facebook nghi out-of-memory: OS kill app để lấy lại memory, ở foreground (FOOM, với user trông như crash) hoặc background (BOOM). iOS không đảm bảo gửi memory warning trước khi kill, nên không có tín hiệu nào báo OOM.

## Thay đổi chính
1. **Đo bằng loại trừ:** liệt kê mọi lý do app khởi động lại (upgrade, gọi `exit`/`abort`, crash, user force-quit, device restart hay nâng OS, OOM) và log chúng; lần khởi động không thuộc lý do nào là OOM, tách FOOM/BOOM theo trạng thái foreground/background. OOM cao hơn trên máy ít memory, khớp kỳ vọng; ban đầu sót vài lý do (như app upgrade) rồi bổ sung dần.
2. **Thử giải phóng memory sớm:** không đổi tỉ lệ OOM. Sửa leak và retain cycle: giảm một phần.
3. **UIWebView → WKWebView:** Instruments cho thấy UIWebView cấp phát nhiều và không trả lại sau khi đóng trang; WKWebView (iOS 8) làm phần lớn việc ở process riêng, nên memory không tính vào app. Đây là bước giảm OOM rõ nhất.
4. **Bỏ cấp phát tạm khoảng 30 MB:** giảm OOM tới 30% ở một số kịch bản; cấp phát một lần rồi giữ tốt hơn cấp phát/giải phóng lặp lại.
5. **Chặn regression:** CT-Scan log resident memory để báo regression ngay khi xuất hiện.
6. **In-app memory profiler:** swizzle `+alloc`/`-dealloc` để đếm số instance còn sống theo class (tracker viết bằng C++ cho overhead thấp), so giữa các release để tìm leak.

## Vì sao
- OOM là điểm mù vì không có API hay sự kiện để quan sát; muốn sửa phải tự dựng cách đo trước. Memory của web view chuyển sang process khác thì khi thiếu memory OS có thể kill process đó thay vì app. Bài không nêu số FOOM tuyệt đối trước/sau, chỉ nói giảm đáng kể.

## Bài học cho SWE
- Khi một kiểu lỗi không phát ra tín hiệu thì đếm nó bằng loại trừ: liệt kê mọi lý do đã biết, phần còn lại là lỗi đó (vì crash rate thấp có thể chỉ là chưa đo đúng thứ user gặp).
- Khi một leak nhỏ đã đủ làm tăng OOM trên máy yếu thì đưa memory vào hệ thống bắt regression theo từng commit (vì nhiều team cùng release thường xuyên sẽ đưa leak quay lại).

## Liên quan
- [[observability-va-monitoring]] · [[kien-truc-frontend]]
- [[meta-2015-ct-scan-mobile-performance]] · [[meta-2014-ios-file-corruption]] · [[pinterest-2021-su-co-oom-ios]]
