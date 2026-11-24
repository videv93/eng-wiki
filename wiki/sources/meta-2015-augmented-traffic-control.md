---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-03-23 (trong URL); team đọc bài trên 2600 magazine 1/2013, chuyển sang Wi-Fi ở hackathon 5/2013 theo bài; bài không ghi ngày dựng network 2G. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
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
- Tính năng được build và test trên Wi-Fi mạnh ở văn phòng Bắc Mỹ, còn phần lớn người dùng vào qua network chậm, kém ổn định. A/B test trên mobile mất hàng tuần vì app phát hành thưa.

## Thay đổi chính
1. **Thử dựng network 2G thật:** sau khi đọc bài trên 2600 magazine (1/2013) về network di động ở DEF CON, team thử với base station cũ ở một hackathon; gọi điện, SMS, data được, nhưng sau hai tháng radio giá hợp lý chạy ổn định vẫn khó kiếm.
2. **Chuyển sang Wi-Fi có shaping** (5/2013): dùng số đo từ dự án 2G, mở trên Wi-Fi campus cho mọi engineer.
3. **Profile theo thị trường:** 2G, Edge, 3G, LTE theo kết nối phổ biến ở các thị trường như Ấn Độ, Brazil, Nigeria.
4. **Automation qua API:** team Messenger cho test tự động đổi bandwidth để chọn timeout và số lần retry khi gửi tin, rồi chỉ chạy vài A/B test nhỏ. Team download nhờ ATC giảm A/B test; một số developer tái hiện được lỗi chỉ xảy ra trên network rất chậm.

## Vì sao
- Đổi profile ngay lập tức trên Wi-Fi chung thay cho chờ A/B test nhiều tuần, nên các team giảm A/B test và tìm điểm yếu sớm hơn. Bài không nêu số liệu thời gian tiết kiệm.

## Bài học cho SWE
- Khi timeout và retry phụ thuộc chất lượng network của người dùng, quét chúng trên network mô phỏng trước rồi mới A/B test vài phương án, vì A/B test trên mobile chậm.
- Khi mô phỏng cần hardware hiếm, chuyển sang lớp dễ kiểm soát hơn, vì theo bài, radio 2G tốt giá hợp lý quá khó kiếm, còn Wi-Fi thì engineer tự đặt được tốc độ.

## Liên quan
- [[kiem-thu-do-tin-cay]]
- [[meta-2015-android-device-network-classes]] · [[meta-2014-messenger-mobile-first]]
