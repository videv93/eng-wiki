---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-06-11 (trong URL); MobileConfig chạy production từ 2015 theo bài. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hạ tầng phát triển"
url: "https://engineering.fb.com/2024/06/11/core-infra/mobileconfig-meta-mixed-reality-mr/"
tags: "MobileConfig, Feature flag, Configuration, Mixed reality, Meta Quest, Ray-Ban Meta, Microcontroller, A/B test"
concepts: ["deploy-va-release-an-toan", "thu-nghiem-ab-va-experimentation", "feature-flag-va-dynamic-config"]
fulltext: true
---
# MobileConfig cho Meta Quest và kính Ray-Ban Meta (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2024/06/11/core-infra/mobileconfig-meta-mixed-reality-mr/)

> Theo Meta, 2024. Bài mô tả quyết định tái dùng hệ thống; không có số đo.

## Bối cảnh
MobileConfig (production từ 2015) cho phép đổi tham số app từ server trung tâm mà không cần update app; dùng cho A/B testing, feature flag, release management. Thiết bị Reality Labs có chu kỳ release dài; khi hệ mixed reality (MR) thêm nhiều app, mỗi nơi tự dựng cách lấy config, và có app cần giá trị ngay lúc boot (2024).

## Thay đổi chính
1. Meta tái dùng MobileConfig vì đã chứng minh độ tin cậy, performance, có tool debug và cách release an toàn.
2. Mọi request config đi qua một Android service (MobileConfigService): client không phải fetch, báo telemetry hay hiểu giao thức backend; service cũng tập trung authentication và hỗ trợ session-based config. Nhiều app trên cùng thiết bị tham gia chung một experiment.
3. Thiết bị low-power như Ray-Ban Meta (nhiều kiến trúc microcontroller): thư viện thành thin client bỏ bớt dependency; nơi không chạy được thư viện lõi thì dùng lại thiết kế cache và cấu trúc dữ liệu, sync qua IPC và SPI.
4. Thiết bị không luôn online dùng companion app với cùng thư viện; service chỉ sync khi đang sạc hoặc có Wi-Fi để không tốn pin.

## Vì sao
Tái dùng nền tảng có sẵn tránh việc mỗi app tự dựng cách lấy config và giữ trải nghiệm developer giống các app khác.

## Cái giá
Bài thừa nhận chưa từng định dùng thư viện trên microcontroller, nên phải cắt dependency; không nêu số về memory footprint.

## Bài học cho SWE
- Khi nhiều app trên một thiết bị cần config và experiment thì đặt một service trung tâm giữ fetch, auth và telemetry (vì client nhẹ và các app thấy cùng một giá trị).
- Khi thiết bị thiếu pin và kết nối thì giới hạn sync theo điều kiện (đang sạc, có Wi-Fi) (vì pin là tài nguyên hiếm hơn app điện thoại).

## Liên quan
- [[feature-flag-va-dynamic-config]]
- [[deploy-va-release-an-toan]] · [[thu-nghiem-ab-va-experimentation]]
- [[meta-2020-quic]]
