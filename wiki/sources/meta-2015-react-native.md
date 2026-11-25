---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-03-26 (trong URL), ngay sau F8 2015. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/03/26/android/react-native-bringing-modern-web-techniques-to-mobile/"
tags: "React Native, React, ComponentKit, WebView, JavaScriptCore, Bridge, Asynchronous messaging, Batching, Learn once write anywhere"
concepts: ["kien-truc-frontend", "batching-va-round-trip"]
fulltext: true
---
# React Native: Bringing modern web techniques to mobile (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/03/26/android/react-native-bringing-modern-web-techniques-to-mobile/)

> Theo Facebook, 2015: bài ra mắt React Native cho iOS. Trước đó Facebook đã rời HTML5 sang native: [[meta-2012-rebuilding-ios-app]]; về sau là kiến trúc mới LightSpeed: [[meta-2020-messenger-lightspeed]].

## Bối cảnh
- Web của Facebook phát hành hai lần một ngày, sửa xong reload trình duyệt là thấy, có React và Relay. Native thì sửa vài pixel cũng phải compile lại, kết quả A/B test chờ hàng tuần hay hàng tháng, và hai stack Android/iOS chia đôi tổ chức.
- Native vẫn cần vì UI component của platform, gesture recognizer và threading (decode ảnh, đo text ngoài main thread) mà web chưa có.

## Thay đổi chính
- Ba hướng đã cân nhắc:
  1. **WebView trong vỏ native:** đã thử vài năm trước; developer experience tốt nhưng không đạt hiệu năng và không ra trải nghiệm native.
  2. **Port React sang native (ComponentKit, iOS):** UI khai báo, layout flexbox, render bất đồng bộ; nhưng chỉ iOS, không dùng lại Relay và vẫn phải compile mỗi lần sửa.
  3. **Script native bằng JavaScript:** chọn hướng này, với điều kiện thiết kế lại cách gọi.
- **React Native:** giữ React làm mô hình lập trình, runtime là JavaScriptCore nhúng trong app, đích render là view native thay cho DOM. Hai phía không gọi nhau synchronous: JavaScript ở thread riêng, message được gom theo từng frame.
- Áp dụng dần: Facebook Groups là app hybrid native + React Native, Ads Manager viết hoàn toàn bằng React Native. Mục tiêu "learn once, write anywhere", không phải một code cho mọi platform.

## Vì sao
- Gọi qua lại synchronous giữa native và JavaScript làm UI thread chờ JavaScript; đọc tài nguyên của thread khác (kích thước view) cần lock gây giật; mỗi round-trip qua ranh giới có chi phí cố định. React phù hợp vì component là hàm thuần trả về view, không bao giờ phải đọc view đã render để ghi, nên mọi lời gọi có thể bất đồng bộ và batch được.
- Cái giá: vẫn viết app riêng cho từng platform ("learn once, write anywhere"); bản open source đầu chỉ có iOS, theo Facebook còn nhiều chỗ hỏng hoặc chưa làm.

## Bài học cho SWE
- Khi hai runtime nói chuyện qua một ranh giới tốn kém, thiết kế giao tiếp một chiều, bất đồng bộ và batch theo nhịp (ví dụ mỗi frame), vì synchronous API kiểu imperative sẽ trả chi phí round-trip và lock cho từng lời gọi.
- Khi chọn nền tảng cross-platform, so cả vòng sửa–xem của developer chứ không chỉ hiệu năng runtime, vì phải compile mỗi lần sửa là một lý do làm team mobile chậm hơn team web.

## Liên quan
- [[kien-truc-frontend]] · [[batching-va-round-trip]]
- [[meta-2012-rebuilding-ios-app]] · [[meta-2014-news-feed-ios-faster]] · [[meta-2020-messenger-lightspeed]]
