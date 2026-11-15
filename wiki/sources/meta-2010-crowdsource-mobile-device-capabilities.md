---
type: "source"
company: "Meta"
year: 2010
year_note: "Ngày đăng 2010-10-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2010/10/18/core-infra/crowdsourcing-mobile-device-capabilities/"
tags: "WURFL, Mobile web, Device capability detection, Crowdsourcing, Point estimation, Cross validation, False positive, Data URI, CSS sprite"
concepts: ["kien-truc-frontend"]
fulltext: true
---
# Crowdsourcing Mobile Device Capabilities (2010)

**[[meta]] · 2010 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2010/10/18/core-infra/crowdsourcing-mobile-device-capabilities/)

> Theo Facebook, 2010. Site dùng dữ liệu này: [[meta-2011-one-mobile-site]].

## Bối cảnh
- Browser mobile khác nhau xa (màn 128×96 tới 800×480; khoảng nửa smartphone chạy JavaScript). Facebook render theo máy và dựa vào WURFL, database open source map user agent sang capability, nhưng WURFL không theo kịp máy mới.

## Thay đổi chính
- **Dữ liệu:** survey hỏi user (hàng triệu câu trả lời) và experiment tự dò capability như AJAX; thêm trường mới: image inlining, CSS sprite, Unicode.
- **Ước lượng từ dữ liệu nhiễu:**
  1. Gom theo WURFL device ID, chạy point estimation từng nhóm.
  2. Nhóm không nhất quán thì có thể gộp nhiều máy; chia thành sub-device, ước lượng lại.
  3. Dừng khi nhất quán hoặc hết chia; kết quả là patch cho WURFL, đóng góp lại cho dự án.
- **Chọn tham số:** ground truth chỉ vài chục máy test tay, nên dùng survey làm ground truth gần đúng với cross validation, ưu tiên ít false positive.

## Vì sao
- Inlining và sprite giảm số HTTP request, nhưng báo nhầm "có hỗ trợ" thường làm vỡ trang. Bài không nêu độ chính xác đạt được.

## Bài học cho SWE
- Khi đoán năng lực client từ dữ liệu nhiễu, tối ưu cho ít false positive, vì bật nhầm làm vỡ trang còn bỏ sót chỉ chậm hơn.

## Liên quan
- [[kien-truc-frontend]]
- [[meta-2011-one-mobile-site]]
