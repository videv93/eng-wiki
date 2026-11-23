---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-03-23 (trong URL); dự án bắt đầu 1/2013, chuyển hướng 5/2013 theo bài. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2015/03/23/production-engineering/augmented-traffic-control-a-tool-to-simulate-network-conditions/"
tags: "Augmented Traffic Control, Network simulation, 2G, Wi-Fi, Mobile testing, Timeout, Retry, A/B test"
concepts: ["kiem-thu-do-tin-cay"]
fulltext: true
---
# Augmented Traffic Control: A tool to simulate network conditions (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2015/03/23/production-engineering/augmented-traffic-control-a-tool-to-simulate-network-conditions/)

> Theo Facebook, 2015: bài kể dự án từ hackathon và thông báo open source ATC. Cùng năm: [[meta-2015-android-device-network-classes]].

## Bối cảnh
- Tính năng được build và test trên Wi-Fi mạnh ở văn phòng Bắc Mỹ, còn phần lớn người dùng vào qua network chậm, kém ổn định. A/B test trên mobile mất hàng tuần, hàng tháng vì app phát hành thưa.

## Thay đổi chính
1. **Dựng network 2G thật** (1/2013): base station cũ chạy software open source, gọi điện, SMS, data được; bỏ sau hai tháng vì radio giá hợp lý chạy ổn định rất khó kiếm.
2. **Chuyển sang Wi-Fi có shaping** (5/2013): dùng số đo từ dự án 2G làm bộ mô phỏng, đưa vào Wi-Fi campus cho mọi engineer.
3. **Profile theo thị trường:** 2G, Edge, 3G, LTE theo kết nối phổ biến ở Brazil, Ấn Độ, Indonesia, Kenya, Nigeria, Philippines.
4. **Automation qua API:** Messenger chạy test tự động đổi bandwidth để chọn timeout và số lần retry khi gửi tin, rồi chỉ A/B test vài phương án đã lọc; team download tái hiện lỗi chỉ xảy ra trên network rất chậm.

## Vì sao
- Đổi profile ngay lập tức trên Wi-Fi chung (iOS, Android, feature phone) thay cho chờ A/B test nhiều tuần, nên các team giảm A/B test và tìm điểm yếu sớm hơn. Bài không nêu số liệu thời gian tiết kiệm.

## Bài học cho SWE
- Khi timeout và retry phụ thuộc chất lượng network của người dùng, quét chúng trên network mô phỏng trước rồi mới A/B test vài phương án, vì A/B test trên mobile chậm.
- Khi mô phỏng cần hardware hiếm, tìm lớp dễ kiểm soát hơn tái hiện cùng triệu chứng, vì shaping bandwidth và latency trên Wi-Fi đã đủ lộ đa số lỗi.

## Liên quan
- [[kiem-thu-do-tin-cay]]
- [[meta-2015-android-device-network-classes]] · [[meta-2014-messenger-mobile-first]]
