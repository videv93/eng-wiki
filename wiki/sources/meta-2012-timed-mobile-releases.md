---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-09-20 (trong URL), cùng ngày phát hành Facebook và Messenger for Android. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2012/09/20/android/timed-releases-for-mobile-apps/"
tags: "Release train, Date-driven release, Mobile release, Branch cut, Cherry-pick, Code sharing"
concepts: ["deploy-va-release-an-toan"]
fulltext: true
---
# Timed releases for mobile apps (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2012/09/20/android/timed-releases-for-mobile-apps/)

> Theo Facebook, 2012.

## Bối cảnh
- Trước đó app mobile phát hành theo tính năng: chọn một bó tính năng, làm, test, ship. Bản cập nhật đã xong vẫn phải chờ tính năng khác bị trễ.

## Thay đổi chính
- Mang quy trình release của Facebook.com sang mobile: ngày cố định cắt từ phát triển sang test và ổn định; chu kỳ 4–8 tuần cho các app Android, iOS, Camera, Messenger.
- Sau khi cắt chỉ nhận fix có mục tiêu, duyệt từng thay đổi ("cần lý do để nhận, không phải lý do để từ chối"); thứ rủi ro hoặc chưa xong thì gỡ hoặc tắt.
- Dùng chung code và test: messaging trong app Facebook là code của app Messenger.

## Vì sao
- Mobile dễ crash và không rollout dần rồi sửa được như web, nên chuẩn chất lượng cao hơn; theo lịch thì bản ổn định không phải chờ tính năng khác.
- Cái giá theo bài: cập nhật app làm phiền user hơn reload trang; 4–8 tuần là điểm cân bằng tạm thời.

## Bài học cho SWE
- Khi không rollout dần được (app phải qua store), đổi sang release theo lịch và chỉ nhận fix có mục tiêu sau khi cắt, vì bản đã xong không phải chờ tính năng đang trễ.

## Liên quan
- [[deploy-va-release-an-toan]]
- [[meta-2012-rebuilding-ios-app]]
