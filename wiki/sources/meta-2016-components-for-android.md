---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-10-26 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2016/10/26/android/components-for-android-a-declarative-framework-for-efficient-uis/"
tags: "Components for Android, C4A, Android, RecyclerView, Declarative UI, React, ComponentKit, Flexbox, css-layout, Async layout, Incremental mount, View recycling, News Feed, Facebook Lite"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Components for Android: A declarative framework for efficient UIs (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/10/26/android/components-for-android-a-declarative-framework-for-efficient-uis/)

> Theo Facebook, 2016. Facebook Lite, app đã chạy hoàn toàn trên C4A: [[meta-2016-facebook-lite]]; cùng programming model React: [[meta-2015-react-native]].

## Bối cảnh
- News Feed trên Android là `RecyclerView` scroll vô hạn với item rất phức tạp, nội dung đủ loại, và nhiều kỹ sư từ nhiều product team land code vào đó mỗi ngày. Facebook thấy dựa vào mỗi team tự làm giải pháp riêng cho scroll mượt và recycle tiết kiệm memory là không bền, nên cần infrastructure dùng chung.

## Thay đổi chính
- **Component là pure function của prop immutable:** lấy cảm hứng từ React và ComponentKit, C4A dùng data flow một chiều. Developer viết component spec (class Java có annotation), annotation processor sinh class component và builder lúc build. Layout dùng Flexbox qua css-layout.
- **Tách layout khỏi mount:** bước layout không dính tới Android view, trả về danh sách component kèm kích thước, vị trí; bước mount mới tạo view khi item hiện trong `RecyclerView`.

## Vì sao
- Component pure, input immutable nên thread-safe; framework không bị Android view system ràng buộc nên tính layout trước ở background thread, không chặn UI thread.
- Layout tree chỉ là bản thiết kế, nên framework bỏ container sau layout và cho widget như `Text`, `Image` mount drawable thay vì view; view hierarchy phẳng hơn, đỡ memory và thời gian vẽ. Biết trước bounds nên mount dần khi nội dung hiện ra, chia việc render qua nhiều frame, ít jank hơn.
- Recycle theo view type của `RecyclerView` không scale khi có nhiều view type, vì phải liên tục inflate view mới cho từng type. C4A pool riêng từng leaf component, nên `Text`, `Image` vừa ra khỏi màn hình được item khác dùng lại ngay.
- Cái giá: view phẳng không phải giải pháp cho mọi thứ; khi cần touch event, accessibility hay giới hạn invalidation thì framework tự "unflatten", bọc lại phần đó trong view. Bài không đưa số đo hiệu năng, chỉ nói Facebook Lite (Jelly Bean trở lên) đã chạy hoàn toàn trên Components và scroll mượt hơn nhiều kể cả máy yếu.

## Bài học cho SWE
- Khi nhiều team cùng build một list phức tạp thì gói tối ưu (layout nền, mount dần, recycle) vào framework dùng chung với API declarative (vì theo Facebook, dựa vào mỗi team tự làm giải pháp riêng không bền ở quy mô đó).
- Khi list có rất nhiều loại item thì recycle ở mức thành phần lá thay vì theo view type (vì theo view type thì phải liên tục inflate view mới, tốn memory và làm scroll kém).

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2016-facebook-lite]] · [[meta-2015-react-native]] · [[meta-2016-react-native-performance]]
