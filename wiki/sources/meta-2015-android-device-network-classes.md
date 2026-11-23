---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-03-26 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/03/26/android/classes-performance-and-network-segmentation-on-android/"
tags: "Android, Year Class, Connection Class, Device segmentation, Bandwidth estimation, Adaptive quality, Proxygen"
concepts: ["kien-truc-frontend", "observability-va-monitoring"]
fulltext: true
---
# Classes: Performance and network segmentation on Android (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2015/03/26/android/classes-performance-and-network-segmentation-on-android/)

> Số liệu là theo Facebook, 2015. Bài thông báo open source hai thư viện kèm cách dựng. Ý tưởng gần: [[meta-2010-crowdsource-mobile-device-capabilities]].

## Bối cảnh
- Hàng trăm triệu người dùng Android trên hơn 10.000 model; Facebook không tách được hiệu năng theo máy và network, và không thể bắt mọi engineer hiểu chi tiết phần cứng.

## Thay đổi chính
- **Year Class:** map RAM, số core, clock speed thành năm mà cấu hình đó được coi là cao cấp; dùng cho analytics và để code chọn hành vi (animation đầy đủ, đơn giản hoặc tắt).
- **Connection Class:**
  1. Proxygen gửi round-trip time về client qua HTTP header; client đo tốc độ mọi response trên 10 KB.
  2. Bandwidth qua low-pass filter, giữ geometric mean suốt session, kèm trung bình lịch sử theo quốc gia, nhà mạng, công nghệ.
  3. Bốn class: Poor, Moderate, Good, Excellent (ngưỡng 150, 550, 2.000 kbps), mỗi ngưỡng gấp khoảng 3,6 lần ngưỡng trước.
- Ứng dụng: tắt autoplay video trên network chậm, chỉnh chất lượng ảnh, đổi logic fetch ảnh và comment.

## Vì sao
- Metric network không tương quan rõ với Year Class: cùng HSPA mà tốc độ chênh tới 5 lần giữa các nước. Ngưỡng cách xa nhau để bandwidth dao động trong session mà user không nhảy class liên tục.

## Bài học cho SWE
- Khi nhiều team cần quyết định theo năng lực thiết bị hay network, gom chi tiết thành vài class dùng chung cho cả analytics lẫn code, vì engineer khi đó làm đúng mặc định mà không cần hiểu từng model.
- Khi phân loại tín hiệu nhiễu như bandwidth radio, lọc và đặt ngưỡng cách xa nhau, vì ngưỡng sát làm class đổi liên tục.

## Liên quan
- [[kien-truc-frontend]] · [[observability-va-monitoring]]
- [[meta-2010-crowdsource-mobile-device-capabilities]] · [[meta-2015-augmented-traffic-control]] · [[meta-2014-proxygen]]
