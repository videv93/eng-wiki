---
type: "source"
company: "Dropbox"
year: 2022
year_note: "Trang không ghi ngày; bản Wayback sớm nhất 2022-11-01. Incident được GitHub báo ngày 14/10/2022."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://dropbox.tech/security/a-recent-phishing-campaign-targeting-dropbox"
tags: "Phishing, CircleCI giả mạo, GitHub, OTP, Hardware key, WebAuthn, Credential rotation, Source code exfiltration, API key trong code"
concepts: ["bao-mat-ha-tang-va-secret", "su-co-va-postmortem"]
fulltext: true
---
# How we handled a recent phishing incident that targeted Dropbox

**[[dropbox]] · 2022 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://dropbox.tech/security/a-recent-phishing-campaign-targeting-dropbox)

> Bài công bố incident ngắn của chính Dropbox; ít chi tiết kỹ thuật về điều tra.

## Chuyện gì đã xảy ra
- Đầu 10/2022, nhiều nhân viên nhận email giả làm **CircleCI** (Dropbox dùng CircleCI cho một số deploy nội bộ, và đăng nhập CircleCI được bằng tài khoản GitHub). Một phần email bị cách ly tự động, phần còn lại vào hộp thư.
- Trang đăng nhập giả lấy username, mật khẩu GitHub, rồi bảo nhân viên dùng **khoá phần cứng sinh mã OTP** và nhập vào trang giả. Kẻ tấn công vào được một GitHub organization và chép **130 repo**: thư viện bên thứ ba có sửa, prototype nội bộ, công cụ và cấu hình của đội bảo mật; không có code của app lõi hay hạ tầng (quyền vào các repo đó hẹp và kiểm soát chặt hơn).
- Trong code có **credential, chủ yếu là API key** của developer, cùng vài nghìn tên và email (nhân viên, khách, đầu mối bán hàng, nhà cung cấp); không chạm tới nội dung, mật khẩu hay thông tin thanh toán của user.

## Phản ứng
- GitHub báo hành vi bất thường ngày 14/10; quyền truy cập bị tắt cùng ngày; **xoay vòng mọi credential developer bị lộ**; rà log không thấy bị lạm dụng; thuê chuyên gia điều tra bên ngoài; báo cơ quan quản lý.
- Đẩy nhanh việc chuyển toàn bộ môi trường sang **WebAuthn** (khoá phần cứng hoặc sinh trắc), vốn đang làm dở.

## Vì sao (theo Dropbox)
- MFA không ngang nhau: push, OTP, TOTP đều có thể bị lừa nhập vào trang giả; WebAuthn gắn với tên miền nên chống được phishing. Con người không thể phát hiện mọi email lừa đảo, nên **biện pháp kỹ thuật** mới là phòng tuyến chính.

## Bài học cho SWE
- Khoá phần cứng dùng ở chế độ OTP vẫn bị phishing; chỉ khi xác thực gắn tên miền (WebAuthn) mới chặn được.
- Dịch vụ CI/CD bên thứ ba đăng nhập bằng tài khoản source control là một mồi nhử tốt cho kẻ tấn công.
- Secret nằm trong repo biến một lần lộ code thành lần lộ credential; phân tầng quyền theo độ nhạy của repo giới hạn thiệt hại.

## Liên quan
- [[stackoverflow-2021-su-co-bao-mat-2019]] (cũng lộ mã nguồn qua hệ build/source control) · [[dropbox-2021-incident-management]]
- [[bao-mat-ha-tang-va-secret]] · [[su-co-va-postmortem]]
