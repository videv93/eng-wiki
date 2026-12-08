---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-12-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2012/12/13/android/under-the-hood-rebuilding-facebook-for-android/"
tags: "Android, Native vs WebView, Garbage collection, Event bus, Native heap, Bitmap, ListView recycler"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Under the Hood: Rebuilding Facebook for Android (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2012/12/13/android/under-the-hood-rebuilding-facebook-for-android/)

> Bản iOS viết lại vài tháng trước: [[meta-2012-rebuilding-ios-app]]. Hệ quả về số method: [[meta-2013-dalvik-patch-android]].

## Bối cảnh
- Facebook for Android là hybrid native/WebView; Android đã chuyển sang release theo lịch cố định ([[meta-2012-timed-mobile-releases]]).

## Thay đổi chính
- News Feed và Timeline viết lại bằng native code.
- **Giảm GC:** bỏ hoặc hoãn allocation trên code nhạy hiệu năng; parse story (nặng allocation) đợi cuộn dừng và chạy ngoài UI thread.
- **Event bus tự viết** không reflection, không iterator, để đăng ký/huỷ ngay cả khi đang cuộn.
- **Ảnh sang native heap** bằng cờ `inPurgeable` của `BitmapFactory`, thay vì Java heap.
- **ListView recycler riêng:** tách content view nặng khi view vào heap tái sử dụng, recycle cả substory, vì recycler gốc kém với hàng cao thấp rất khác nhau.

## Vì sao
- Nhiều lần GC dừng app nhiều frame, gây giật khi cuộn; bitmap trên Java heap gây GC lớn và out-of-memory. Bài không nêu số đo trước/sau.

## Bài học cho SWE
- Khi UI giật lúc cuộn trên runtime có GC, dời allocation khỏi đường cuộn (hoãn tới khi dừng, chuyển sang thread khác), vì mỗi lần GC dừng nhiều frame.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2012-rebuilding-ios-app]] · [[meta-2013-dalvik-patch-android]] · [[meta-2013-buck-android-build]]
