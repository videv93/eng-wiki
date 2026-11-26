---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-09-14 (trong URL), ngày ra mắt React Native cho Android. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/09/14/developer-tools/react-native-for-android-how-we-built-the-first-cross-platform-react-native-app/"
tags: "React Native, Android, iOS, Ads Manager, Cross-platform, Code reuse, Repo sync, Source of truth, InteractionManager, Relay"
concepts: ["kien-truc-frontend", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# React Native for Android: How we built the first cross-platform React Native app (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/09/14/developer-tools/react-native-for-android-how-we-built-the-first-cross-platform-react-native-app/)

> Theo Facebook, 2015. Tiếp bài ra mắt cho iOS: [[meta-2015-react-native]]; hiệu năng startup sau đó: [[meta-2016-react-native-performance]].

## Bối cảnh
- Ads Manager (2014–2015) là app React Native hoàn toàn đầu tiên của Facebook và là app cross-platform đầu tiên. Lý do chọn khi nền tảng chưa được chứng minh ở production: ba kỹ sư ban đầu đã biết React; logic nghiệp vụ (định dạng quảng cáo, múi giờ, tiền tệ) phần lớn đã viết bằng JavaScript, không muốn viết lại bằng Objective-C rồi Java; UI chủ yếu là list, bảng, biểu đồ.

## Thay đổi chính
- **iOS trước** (team từ 3 lên 8 người): kỹ sư iOS của team React Native bridge tính năng còn thiếu (camera roll) và gói sẵn thư viện iOS nội bộ (auth, analytics, crash report, push). Dùng lại Relay/GraphQL và thư viện i18n bằng cách export JSON locale vào bundle.
- **Navigation:** component `Navigator` giữ stack component, animation tính trong JavaScript vẫn đạt 60 fps; giật chỉ khi JS thread bận xử lý dữ liệu mới, nên dời xử lý tới sau animation bằng `InteractionManager` (hiện placeholder trước).
- **Android:** file `.ios.js`/`.android.js` được packager lọc theo platform, phần khác biệt tách thành component riêng thay vì `if/else`; khoảng 85% app code dùng chung lúc ra mắt.
- **Hai repo:** code iOS và Android ở hai repo riêng (thư viện, build, CI của Android gắn với repo Android). Facebook chọn repo iOS làm source of truth:
  1. Cron job sync JavaScript từ repo iOS sang repo Android nhiều lần mỗi ngày.
  2. Commit JS thẳng vào repo Android chỉ được phép kèm commit tương ứng bên iOS; script phát hiện lệch thì tạo task.
  3. Packager chạy được code Android từ repo iOS; script tải binary native từ CI để developer chỉ viết JS khỏi cần clone repo Android.
- iOS mất 5 tháng, Android thêm 3 tháng.

## Vì sao
- Logic và UI giống nhau giữa hai platform nên dùng chung JavaScript rẻ hơn viết hai lần; theo Facebook, kể cả nếu phải tự viết vài component thì vẫn đáng, vì component đó cũng dùng lại được cho team khác.
- Cái giá: làm việc qua hai repo khó dù có nhiều tool (Facebook đang chuyển sang repo hợp nhất); mỗi thay đổi phải test cả hai platform, dễ sai do người; CI ban đầu không chạy test Android trên revision iOS và ngược lại, sửa xong vẫn có lúc làm hỏng app.

## Bài học cho SWE
- Khi một codebase dùng chung phải sống trong hai repo thì chốt một repo làm source of truth và sync một chiều tự động kèm cảnh báo khi lệch (vì fork và merge qua lại liên tục là không chấp nhận được).
- Khi code dùng chung chạy trên nhiều platform thì cho CI chạy test của mọi platform trên mỗi revision (vì kỹ sư quen một platform hiếm khi tự test platform kia).

## Liên quan
- [[kien-truc-frontend]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2015-react-native]] · [[meta-2015-graphql]] · [[meta-2016-react-native-performance]]
