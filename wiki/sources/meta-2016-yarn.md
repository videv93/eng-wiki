---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-10-11 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2016/10/11/web/yarn-a-new-package-manager-for-javascript/"
tags: "Yarn, npm, JavaScript, Package manager, Lockfile, Deterministic install, node_modules, Shrinkwrap, Semver, Global cache, Offline install, CI, Open source"
concepts: ["ci-va-build-quy-mo-lon", "bao-mat-ha-tang-va-secret", "supply-chain-va-lo-hong"]
fulltext: true
---
# Yarn: A new package manager for JavaScript (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/10/11/web/yarn-a-new-package-manager-for-javascript/)

> Theo Facebook, 2016. Yarn được open source cùng Exponent, Google và Tilde; Sebastian McKenzie (văn phòng London) khởi đầu ý tưởng.

## Bối cảnh
- npm registry có hơn 300.000 package, hơn 5 triệu kỹ sư dùng, tới 5 tỷ lượt tải mỗi tháng. Facebook dùng npm client nhiều năm, nhưng khi codebase và số kỹ sư tăng thì gặp vấn đề consistency giữa các máy, thời gian kéo dependency, và security (npm tự chạy code của một số dependency). Các cách vá thường lại sinh vấn đề mới:
  1. **Chỉ check in `package.json`:** vỡ ở CI, vốn chạy sandbox, cắt internet vì security và reliability.
  2. **Check cả `node_modules` vào repo:** nâng minor version babel ra commit 800.000 dòng, vấp lint; merge thường mất cả ngày; metadata rất lớn. React Native khai 68 dependency nhưng `node_modules` có 121.358 file.
  3. **Zip `node_modules` lên CDN nội bộ:** bỏ được hàng trăm nghìn file khỏi source control, nhưng build cũng cần internet.
  4. **Shrinkwrap để khoá version:** không sinh mặc định nên lệch khi quên, JSON key không sort nên phải thêm tool kiểm và script sort. Theo semver, nâng một dependency còn kéo nhiều dependency khác.

## Thay đổi chính
- Facebook viết client mới, vẫn dùng npm registry. **Install tách ba bước để chạy song song:** Yarn resolve dependency đệ quy với registry, lấy tarball từ global cache (thiếu mới tải; có thể check tarball vào source control để install offline), rồi copy vào `node_modules`.
- **Lockfile và install algorithm deterministic:** mọi máy ra cùng cấu trúc `node_modules`; lockfile gọn, key có thứ tự, lưu checksum package. Developer chọn lifecycle script nào được chạy; mutex ngăn nhiều CLI instance làm bẩn nhau.

## Vì sao
- npm install không deterministic: thứ tự install đổi thì cấu trúc `node_modules` đổi, gây bug "works on my machine" khó tìm. Lockfile cố định version và cấu trúc; key có thứ tự nên diff nhỏ, review dễ.
- Ba bước tách bạch, kết quả deterministic nên chạy song song được: trên vài project của Facebook, install giảm một bậc, từ vài phút xuống vài giây. Mỗi project migrate xong thì build được offline.
- Bài không nêu nhược điểm nào của Yarn.

## Bài học cho SWE
- Khi CI chạy sandbox không có internet thì cache package thành tarball cục bộ thay vì kéo `node_modules` từ CDN (vì cách CDN bắt build cũng cần internet).
- Khi file khoá version được commit và review thì sinh nó mặc định, key có thứ tự (vì shrinkwrap lệch khi quên sinh, và JSON không sort tạo commit khổng lồ khó review).
- Khi các cách vá quanh một công cụ cứ sinh vấn đề mới thì nhắm vào cả bộ vấn đề gốc (vì mỗi lớp vá quanh npm client thường sinh vấn đề mới).

## Liên quan
- [[supply-chain-va-lo-hong]]
- [[ci-va-build-quy-mo-lon]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2013-buck-android-build]] · [[meta-2015-react-native]]
