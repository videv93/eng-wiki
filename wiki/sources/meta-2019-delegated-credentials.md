---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-11-01 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2019/11/01/security/delegated-credentials/"
tags: "Delegated credentials, TLS, Certificate, Certificate authority, Certificate revocation, OCSP, CRLsets, Fizz, Proxygen, IETF, Defense in depth"
concepts: ["bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Delegated credentials: Improving the security of TLS certificates (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2019/11/01/security/delegated-credentials/)

> Theo Facebook, 2019. Số liệu là theo bài.

## Bối cảnh
- Một certificate có thể nằm trên hàng nghìn server khắp thế giới; lộ certificate cho phép man-in-the-middle.
- Facebook đã offload việc ký sang certificate service riêng (private key không nằm trong memory của Proxygen) và rút lifetime certificate từ chuẩn một năm xuống vài tháng.
- Revoke không đủ: browser hiện đại không dựa vào OCSP vì có thể bị chặn và thêm latency khi thiết lập connection, mà dùng cơ chế như CRLsets của Chrome.

## Thay đổi chính
Facebook cùng Cloudflare và Mozilla phát triển extension TLS "delegated credentials" cho IETF (2019):
1. Server tạo một credential gồm public key và hạn dùng, ngắn tới vài giờ.
2. Server ký credential bằng leaf certificate lấy từ CA, nên không phải hỏi CA mỗi lần tạo credential mới.
3. Client báo hỗ trợ extension, kiểm tra credential được leaf certificate ký đúng, rồi dùng public key của credential làm key cho TLS connection.

Facebook đã cài trong Fizz (TLS 1.3 của họ) và dự định deploy rộng trong vài tuần.

## Vì sao
- Lifetime certificate ngắn vài giờ giảm thời gian attacker dùng được certificate bị lộ, nhưng nếu network giữa CA và server hoặc CA down vài giờ thì server không có certificate hợp lệ và website coi như sập; vì thế dịch vụ như của Facebook thường chọn lifetime dài.
- Credential do server tự sinh và ký nên không phụ thuộc CA lúc cấp mới; credential có public key riêng nên server có thể thử thuật toán mới (như Ed25519) trước khi CA hỗ trợ.

## Cái giá
Cần cả client lẫn server hỗ trợ extension, và lúc bài viết extension còn đang được IETF xem xét. Bài nhắc Firefox, Cloudflare và DigiCert (cấp certificate loại cần thiết) là các bên đã tham gia.

## Bài học cho SWE
- Khi muốn credential sống ngắn hơn mức CA cấp ổn định thì cho server tự cấp credential ngắn hạn, ký bằng certificate dài hạn (vì cách đó bỏ phụ thuộc CA trên đường cấp lại).

## Liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[meta-2018-fizz-tls13]] · [[meta-2019-service-encryption]] · [[meta-2019-partially-blind-signatures]]
