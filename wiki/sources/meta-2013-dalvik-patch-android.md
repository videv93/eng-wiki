---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-03-04 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2013/03/04/android/under-the-hood-dalvik-patch-for-facebook-for-android/"
tags: "Android, Dalvik, dexopt, LinearAlloc, Multiple dex, Class loader, JNI, Device testing"
concepts: ["kien-truc-frontend", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Under the Hood: Dalvik patch for Facebook for Android (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2013/03/04/android/under-the-hood-dalvik-patch-for-facebook-for-android/)

> Hệ quả của bản viết lại native: [[meta-2012-rebuilding-android-app]].

## Bối cảnh
- Bản viết lại cuối 2012 chuyển nhiều code JavaScript sang Java với nhiều method nhỏ, nên số method tăng vọt. App vẫn hỗ trợ Froyo (Android 2.2).
- `dexopt` lúc cài app lưu thông tin mọi method vào buffer cố định LinearAlloc: 8 hoặc 16 MB ở bản mới, chỉ 5 MB ở Froyo/Gingerbread. Vượt buffer thì `dexopt` crash, cài app thất bại.

## Thay đổi chính
1. **Chia app thành nhiều file dex.** Nhiều class được framework gọi trực tiếp, nên team dùng reflection inject dex phụ vào system class loader.
2. **Lỗi thứ hai:** app đang chạy cũng có LinearAlloc cho các class đã load; vẫn vượt 5 MB nên crash ngay sau khởi động. ProGuard, giảm method, profiler LinearAlloc đều không đủ.
3. **JNI extension thay buffer 5 MB bằng buffer lớn hơn** lúc đầu chương trình: tìm `LinearAllocHdr` trong `DvmGlobals` (cách đầu hơn 700 byte) nhờ mốc `vmList` so được với con trỏ JavaVM qua JNI, lock header rồi thay buffer.
4. **Samsung Galaxy S II** đặt buffer lệch 4 byte: dò vài byte hai bên, đọc memory map để không tham chiếu sai địa chỉ, heuristic nhận diện buffer, cuối cùng quét toàn heap.
5. **App test** chạy đúng thủ tục và hiện ô xanh/đỏ, chạy trên 70 model qua test thủ công, DeviceAnywhere và lab Google cho mượn: đạt hết.

## Vì sao
- Lựa chọn còn lại là cắt tính năng hoặc chỉ phát hành cho ICS trở lên, theo bài đều không chấp nhận được.
- Sửa VM đang chạy rất nguy hiểm; team phân tích mọi chỗ dùng LinearAlloc và kết luận an toàn nếu làm lúc khởi động. Android open source nên mới làm được.
- Kết quả: phát hành cùng Facebook for Android 2.0 (12/2012), chạy trên hàng trăm model, chưa thấy model nào lỗi.

## Bài học cho SWE
- Khi patch nội bộ runtime theo offset, dò quanh vị trí kỳ vọng, kiểm địa chỉ trước khi đọc và có heuristic xác nhận, vì nhà sản xuất thiết bị sửa layout.
- Khi một bản sửa rủi ro phải chạy trên nhiều thiết bị, đóng gói nó thành app test cho kết quả nhị phân rồi chạy trên càng nhiều model càng tốt trước khi phát hành.

## Liên quan
- [[kien-truc-frontend]] · [[doi-ngon-ngu-va-runtime]]
- [[meta-2012-rebuilding-android-app]] · [[meta-2013-buck-android-build]]
