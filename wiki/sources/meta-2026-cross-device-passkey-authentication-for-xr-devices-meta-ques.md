---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-02-04 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2026/02/04/security/cross-device-passkey-authentication-for-xr-devices-meta-quest/"
tags: "Passkey, WebAuthn, FIDO CTAP hybrid, QR code, Companion app, Meta Quest, Push notification"
concepts: ["xac-thuc-va-phan-quyen", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Passkey cross-device cho thiết bị không màn hình (Meta Quest, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/02/04/security/cross-device-passkey-authentication-for-xr-devices-meta-quest/)

> Theo Meta, 2026. Bài không nêu số đo.

## Bối cảnh
Flow passkey cross-device chuẩn dùng QR code để điện thoại quét và mở luồng hybrid của FIDO CTAP. Thiết bị XR hoặc thiết bị không màn hình (2026) không có màn hình cho camera quét; proximity qua Bluetooth hoặc NFC thì được, nhưng thiếu phản hồi trực quan nên user khó chắc mình duyệt đúng giao dịch.

## Thay đổi chính
Meta thay QR bằng companion app cùng tài khoản (Meta Horizon app) làm đường truyền, giữ nguyên phần WebAuthn hybrid:
1. Browser trên Quest dựng payload như nội dung QR (ECDH public key mới, secret của session, thông tin routing) và mã hoá thành FIDO URL.
2. Headset gửi URL trong push notification qua kênh đã xác thực của Horizon app; app kiểm tra đúng user.
3. User chạm notification, app mở FIDO URL và gọi giao diện passkey của OS.
4. Điện thoại phát BLE advertisement, dựng tunnel mã hoá, tạo assertion sau bước user verification; headset chuyển response cho relying party như thiết bị có màn hình.

## Vì sao
Hành động chạm notification hoặc mở app đã là ý định của user, và hybrid trên iOS, Android còn có bước user verification riêng, nên flow chạy ngay khi mở app. Nếu tắt notification, mở app sẽ hỏi backend về yêu cầu đang chờ; yêu cầu hết hạn sau năm phút.

## Cái giá
Cần companion app đăng nhập cùng tài khoản. Bài không nêu failure mode của push delivery.

## Bài học cho SWE
- Khi kênh xác thực mặc định cần màn hình mà thiết bị không có thì chuyển URL qua một app tin cậy cùng tài khoản (vì phần mật mã của hybrid không đổi).

## Liên quan
- [[xac-thuc-va-phan-quyen]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2023-how-meta-is-improving-password-security]]
