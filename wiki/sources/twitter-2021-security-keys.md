---
type: "source"
company: "Twitter"
year: 2021
year_note: "Ngày đăng 27/10/2021 (hiện trên trang). Toàn văn lấy từ Wayback 2026 (blog.x.com chặn crawler)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://blog.x.com/engineering/en_us/topics/insights/2021/how-we-rolled-out-security-keys-at-twitter"
tags: "Security key, WebAuthn, FIDO, Phishing-resistant 2FA, SSO, YubiKey, Platform authenticator, Cutover, Enrollment tracking"
concepts: ["xac-thuc-va-phan-quyen", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# How we rolled out security keys at Twitter

**[[twitter]] · 2021 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://blog.x.com/engineering/en_us/topics/insights/2021/how-we-rolled-out-security-keys-at-twitter)

> Đối chiếu với [[dropbox-2022-su-co-phishing]]: Dropbox chuyển sang WebAuthn **sau** khi OTP bị phishing; Twitter làm trước, sau incident tài khoản năm 2020.

## Bối cảnh
- Sau incident bảo mật năm 2020 (bài nhắc tới, không kể chi tiết), Twitter đẩy nhanh dùng **security key** (FIDO/WebAuthn) cho nhân viên. Khác SMS hay OTP, security key phân biệt được trang thật và trang giả nên chặn được phishing.
- Hệ nội bộ đang dùng nhiều kiểu 2FA có thể bị phishing; mục tiêu là security key thành **kiểu 2FA duy nhất** trên hệ nội bộ.

## Thay đổi chính
- **Chọn khoá:** YubiKey 5 NFC và 5C NFC (USB cho laptop, NFC cho điện thoại).
- **Mua và gửi** cho hơn **5.500** người trên thế giới, giữa COVID không có văn phòng làm điểm phát: dùng API của Yubico tự động hoá từ thu địa chỉ tới gửi hàng ở Mỹ, Canada, phần lớn châu Âu; nơi khác gửi sỉ qua đối tác phân phối khu vực. Mất hàng thì cho tự mua ở nhà cung cấp địa phương; hướng dẫn kiểm khoá thật bằng công cụ của Yubico.
- **Hỗ trợ ở hệ nội bộ:** phần lớn hệ nằm sau **SSO**, nhà cung cấp SSO đã hỗ trợ WebAuthn; bật cả khoá rời lẫn **platform authenticator** (TouchID, Windows Hello). Giai đoạn đầu **cho phép nhưng không bắt buộc**, nên ai nhận khoá thì đăng ký ngay mà không mất quyền truy cập.
- **Theo dõi đăng ký:** dashboard nội bộ cho mỗi người xem trạng thái đăng ký trên từng hệ xác thực, manager xem cả team; dùng nó để dự đoán tác động khi cắt.
- **Cắt:** báo trước một tháng ngày tắt các kiểu 2FA cũ; tới hạn đạt khoảng **90%**, đạt **100% trong vòng một tháng** sau đó (người đi nghỉ về). Toàn bộ dưới ba tháng.
- Mỗi người hai khoá (chính, dự phòng); nhân viên được giữ khoá khi nghỉ việc và được khuyến khích dùng cho tài khoản cá nhân, vì tài khoản cá nhân bị chiếm cũng là đường tấn công vào công ty.

## Vì sao
- Theo Twitter, chỉ xác thực gắn với tên miền mới chống được phishing; OTP và SMS thì không.

## Bài học cho SWE
- Rollout bắt buộc theo mẫu: bật song song (cho phép) → đo tỉ lệ đăng ký theo người và theo team → hạn chót báo trước → tắt cách cũ. Giống cách đổi mặc định ở hạ tầng.
- Điểm nghẽn còn lại nằm ở hệ sinh thái: ứng dụng desktop dùng trình duyệt nhúng không hỗ trợ WebAuthn; thay khoá phải đi từng dịch vụ; gom về SSO để giảm số nơi phải đăng ký.

## Liên quan
- [[dropbox-2022-su-co-phishing]] · [[slack-2023-migrate-imdsv2]] (cùng mẫu cho phép → đo → bắt buộc) · [[netflix-2021-edge-authentication-passport]]
- [[xac-thuc-va-phan-quyen]] · [[bao-mat-ha-tang-va-secret]]
