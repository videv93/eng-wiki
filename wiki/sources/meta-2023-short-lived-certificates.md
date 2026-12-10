---
type: "source"
company: "Meta"
year: 2023
year_note: "Bài đăng 2023-08-07 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2023/08/07/security/short-lived-certificates-protect-tls-secrets/"
tags: "TLS, Short-lived certificates, Proxygen, OffloadService, Key rotation, Certificate rotation, CRL, OCSP, Delegated credentials, Staged rollout"
concepts: ["bao-mat-ha-tang-va-secret", "deploy-va-release-an-toan"]
fulltext: true
---
# Using short-lived certificates to protect TLS secrets (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/08/07/security/short-lived-certificates-protect-tls-secrets/)

> Số liệu là theo Meta, năm 2023.

## Bối cảnh
- Client bắt tay TLS với Proxygen (L7 load balancer) ở PoP. Proxygen từng giữ cả certificate lẫn private key trong memory, nên có nguy cơ kiểu Heartbleed. Meta chuyển các thao tác sign sang **OffloadService** chạy ở môi trường khoá chặt, không truy cập được từ internet; lúc đó rotation cert vẫn cần push Proxygen, nên chuyển luôn việc rotation sang OffloadService để làm lúc runtime.
- Câu hỏi tiếp theo là bảo vệ private key và phản ứng nhanh khi key bị lộ.

## Thay đổi chính
Meta chọn **short-lived certificate (SLC)**: giới hạn private key exposure ở 10 ngày và rotate cert mỗi ngày (trước đó cert 90 ngày, xin gia hạn 30–45 ngày trước hạn).
1. **CA** vẫn cấp cert dài vài tháng nhưng chỉ phân phối 10 ngày trước hạn, nên CA có incident thì cert đã có sẵn từ trước.
2. **Secret store** khoá chặt giữ private key lúc cấp; 10 ngày trước hạn mới chuyển sang store chỉ OffloadService ở edge đọc được. Cert cấp sớm cũng làm backup khi cần rotate gấp.
3. Cert gom thành **bundle** theo ngày hết hạn (ví dụ `expires_2023_04_11`); hệ thống quản lý cert tự bootstrap chuỗi SLC cho site mới, trong suốt với team không thuộc security.
4. **ConfigBuilder** mỗi ngày chọn bundle còn 10 ngày, validate, canary trên một số OffloadService và Proxygen, đẩy ra khoảng 100 máy, bake một ngày rồi mới rollout phần còn lại. OffloadService ký được bằng cả hai key trong lúc rotation để tránh lỗi sign tạm thời.

## Vì sao
- Revocation ở protocol layer (CRL, OCSP) thêm latency và failure mode mỗi lần dựng secure channel; theo bài, hệ thống có revocation phức tạp và kém tin cậy hơn hệ thống không có.
- Remote offload (private key ở data center, edge gọi RPC sign) tăng latency TLS handshake; Meta chạy sáu tháng trên vài cluster có đường tốt tới data center, nhưng nhìn chung latency là cái giá.
- Delegated credentials đã thử nhưng cần browser áp dụng rộng hơn mới đủ hiệu quả.
- SLC giữ lợi thế sign tại edge (capacity, latency) và rút exposure từ nhiều tháng xuống vài ngày.
- Cái giá: tải rotation tăng khoảng 10 lần; khi cả OffloadService cùng fetch key (khoảng 100 request đồng thời) thì secret store bị quá tải, phải cải thiện caching và dàn thời điểm fetch. Pipeline gần như không được phép lỗi vì mỗi ngày đều rotate. Clock skew được coi là ổn nhờ cấp sớm 10 ngày, và khi deploy không thấy tăng lỗi handshake.

## Bài học cho SWE
- Khi muốn giảm thiệt hại của key bị lộ mà không muốn gánh revocation, rút thời hạn cert xuống vài ngày và tự động hoá rotation (vì cửa sổ lạm dụng nhỏ lại mà không thêm network call).
- Khi rotate hàng ngày, đưa nhà cung cấp bên ngoài ra khỏi critical path bằng cách cấp sớm và chỉ phân phối khi gần hạn (vì incident CA khi đó không chặn rotation).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[deploy-va-release-an-toan]]
- [[meta-2014-proxygen]] · [[meta-2019-service-encryption]] · [[meta-2021-enforcing-encryption]]
