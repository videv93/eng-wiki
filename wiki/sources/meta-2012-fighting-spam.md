---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-01-26 (trong URL); kể các đợt tấn công năm 2011. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2012/01/26/security/my-first-year-fighting-spam/"
tags: "Site Integrity, Spam, Fake account, Self-XSS, Malicious extension, Real-time classification, On-call"
concepts: ["bao-mat-ha-tang-va-secret"]
fulltext: true
---
# My First Year Fighting Spam (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.fb.com/2012/01/26/security/my-first-year-fighting-spam/)

> Theo Facebook, 2011–2012. Bài kể chuyện cá nhân trong team Site Integrity, ít chi tiết hệ thống.

## Bối cảnh
- Site Integrity xây hệ thống real-time classification xử lý hàng triệu tương tác mỗi giây để chặn spam, scam, chiếm tài khoản. Sub-team Recon & Response (SI-RAR, lập đầu 2011) đứng tuyến đầu với các đợt tấn công lớn nhất.

## Thay đổi chính
- **Fake account:** một đợt không gửi friend request (thứ đã bị chặn) mà comment vào thread công khai để chờ người khác kết bạn. Attacker phản ứng với biện pháp mới trong vài giờ, nên phải chỉnh hệ thống liên tục.
- **Self-XSS (5/2011):** lừa user dán JavaScript vào console để đăng bài lên profile của họ và bạn bè. Không có lỗ hổng trong code để sửa; user bị lừa được đưa vào một flow giải thích chuyện gì đã xảy ra với browser và tài khoản.
- **Giám sát:** tấn công thường bắt đầu tối thứ Sáu, nên team dựa vào dữ liệu và automation để theo dõi mọi tương tác tiêu cực (friend request bị từ chối, tin bị báo spam); cả team luôn on-call.
- **Đầu 2012:** chặn self-XSS đủ tốt nên attacker chuyển sang browser extension độc hại, vector có nhiều friction hơn; làm cùng các browser vendor để chặn.

## Vì sao
- Theo tác giả, security phải thiết kế vào product từ đầu, vì không thể giả định user biết JavaScript là gì. Bài không nêu kiến trúc của hệ thống classification.

## Bài học cho SWE
- Khi đối thủ là attacker có chủ đích, giám sát tín hiệu tiêu cực của user bằng automation thay vì chờ người on-call, vì đợt tấn công được canh vào lúc team vắng mặt.

## Liên quan
- [[bao-mat-ha-tang-va-secret]]
