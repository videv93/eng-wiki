---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-11-22 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2016/11/22/android/keyframes-delivering-scalable-high-quality-animations-to-mobile-clients/"
tags: "Keyframes, Reactions, Animation, After Effects, Vector graphics, SVG, bodymovin, JSON, Core Animation, Android, iOS, Open source"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Keyframes: Delivering scalable, high-quality animations to mobile clients (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/11/22/android/keyframes-delivering-scalable-high-quality-animations-to-mobile-clients/)

> Theo Facebook, 2016. Keyframes ship cùng Reactions trước đó trong năm 2016; bài này là lúc open source.

## Bối cảnh
- Ảnh động của mỗi Reaction phải đổi kích thước được (to nhỏ khi người dùng hover trong dock), giữ chi tiết chuyển động khuôn mặt ở 60 fps trên máy cao cấp, và file nhỏ. File lớn thì đọc từ disk lên memory chậm, giữ trong memory thì tốn chỗ, còn nén lại thì giảm chất lượng.
- Format có sẵn đều vướng: PNG sequence, GIF, WebP phải đơn giản hoá animation nhiều và scale kém. SVG scale tốt, nhưng SMIL chỉ được hỗ trợ một phần trên một số browser, còn CSS animation thì phải tự parse sang native Android và iOS. Bodymovin (chuyển composition After Effects thành metadata) có quá nhiều feature không cần và chạy kém trên mobile.

## Thay đổi chính
1. **Team dump composition After Effects ra JSON** và đọc từ Reaction đơn giản nhất (Love) lên dần. Dữ liệu mỗi layer chia hai loại: shape (path gồm các lệnh vector) và animation (keyframe ở mốc thời gian quan trọng, cộng tangent mô tả cách chuyển giữa hai keyframe).
2. **Exporter chỉ giữ dữ liệu tối thiểu:** JSON chủ yếu là mảng số nên nén rất tốt, chứa cả vector lẫn transform.
3. **Thư viện client render từ JSON:** Core Animation trên iOS, Path và Matrix trên Android.

## Vì sao
- Có vector cộng transform nên animation chạy real time đúng ở mọi kích thước, và client điều khiển chi tiết tiến trình, tốc độ phát. Reactions chỉ cần vài shape và transform nên bỏ được phần lớn metadata.
- Bài không nêu cái giá của Keyframes, cũng không đưa số file size hay frame rate đo được.

## Bài học cho SWE
- Khi chọn format animation cho mobile thì loại từng format theo các ràng buộc (kích thước, chất lượng, file size) trước khi tự làm (vì mỗi format có sẵn đều vướng ít nhất một ràng buộc của Reactions).
- Khi tool có sẵn hỗ trợ nhiều hơn mức cần thì chỉ trích tập dữ liệu tối thiểu (vì bodymovin mang feature thừa và chạy kém trên mobile).

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2016-components-for-android]] · [[meta-2015-react-native]]
