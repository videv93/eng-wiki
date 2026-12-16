---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-03-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2026/03/09/security/how-advanced-browsing-protection-works-in-messenger/"
tags: "Advanced Browsing Protection, Private information retrieval, OPRF, AMD SEV-SNP, Path ORAM, Oblivious HTTP, E2EE"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Advanced Browsing Protection trong Messenger: kiểm link mà server không biết link (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/03/09/security/how-advanced-browsing-protection-works-in-messenger/)

> Theo Meta, 2026. Bài không nêu số liệu về kích thước database hay latency.

## Bối cảnh
Messenger đã có Safe Browsing dùng model trên device để cảnh báo link độc hại trong chat E2EE. Advanced Browsing Protection (ABP) thêm một watchlist hàng triệu website nghi ngờ, cập nhật liên tục. Bài toán là private information retrieval (PIR): client hỏi server (giữ database) xem link có nằm trong watchlist không, còn server học càng ít về link càng tốt. Gửi cả database xuống client không được vì nó đổi thường xuyên, quá lớn và lộ cho kẻ tấn công cách né.

## Thay đổi chính
Điểm xuất phát là cách dùng OPRF và chia database thành bucket để chỉ quét một phần. Meta gặp hai vấn đề: OPRF chỉ khớp chính xác trong khi URL cần khớp theo prefix, và client vẫn phải nói bucket nào, nên đánh đổi giữa privacy và bandwidth.
1. Prefix: hỏi PIR riêng cho từng path prefix làm lộ gấp P lần thông tin (P là số prefix). Thay vào đó, gom link cùng domain vào một bucket để client chỉ hỏi một bucket rồi tự kiểm mọi prefix.
2. Bucket mất cân bằng (link shortener dồn nhiều URL vào một domain, response lại pad theo bucket lớn nhất): server tạo "ruleset" gồm hash prefix 8 byte ánh xạ tới số path segment cần nối thêm trước khi hash; server lặp tách bucket lớn nhất theo domain phổ biến nhất tới khi mọi bucket dưới ngưỡng, rồi gửi ruleset cho client trước.
3. Lookup: client tính bucket id bằng ruleset, gửi kèm một phần tử OPRF-blinded cho mỗi path segment, nhận nội dung bucket cùng phản hồi blinded, unblind rồi so exact match. Request và bucket đều pad về độ dài cố định.

## Vì sao
Client vẫn gửi bucket id, nên Meta giảm tiếp những gì server (hoặc admin giả định có ý xấu) học được:
- Confidential VM bằng AMD SEV-SNP: client verify attestation report (manifest container, public key, chuỗi certificate, chữ ký của transparency log witness) rồi mới gửi bucket id qua kênh mã hoá.
- Oblivious RAM: memory mã hoá chưa che được pattern truy cập, nên server đọc mọi bucket mỗi request (nhiều bản database trong memory để chạy song song) hoặc dùng Path ORAM để xuống sublinear.
- Oblivious HTTP: proxy bên thứ ba gỡ thông tin định danh khỏi request.

## Cái giá
Quét mọi bucket mỗi request tốn compute và là bottleneck khi database lớn. Cách PIR dùng lattice giảm sharding chưa đủ thực tế ở scale này (theo bài). Artifact để nhà nghiên cứu ngoài verify chưa được công bố.

## Bài học cho SWE
- Khi cần tra theo prefix mà không lộ truy vấn thì gom theo domain thay vì hỏi từng prefix (vì mỗi lần hỏi lộ thêm B bit).
- Khi bucket lệch tải thì tách bucket bằng ruleset phát trước cho client (vì response bị pad theo bucket lớn nhất).

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2023-end-to-end-security-messenger]] · [[meta-2023-how-meta-is-improving-password-security]]
