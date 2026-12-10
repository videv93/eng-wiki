---
type: "source"
company: "Meta"
year: 2023
year_note: "Bài đăng 2023-12-06 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://engineering.fb.com/2023/12/06/security/building-end-to-end-security-for-messenger/"
tags: "E2EE, Messenger, Labyrinth, Multi-device, Signal protocol, Encrypted storage, Anonymous credentials, Telemetry"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Building end-to-end security for Messenger (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/12/06/security/building-end-to-end-security-for-messenger/)

> Số liệu là theo Meta, năm 2023. Bài là thông báo kèm hai white paper nên phần kỹ thuật chỉ ở mức tổng quan.

## Bối cảnh
- Meta bắt đầu nâng cấp hội thoại cá nhân trên Messenger sang E2EE mặc định; dự án bắt đầu từ 2019. Messenger đã có E2EE từ 2016 qua Secret Conversations. Hai mục tiêu: chỉ người gửi và người nhận đọc được nội dung; không ai (kể cả Meta) giả mạo người gửi.
- Bài gom thành tám khía cạnh: confidentiality khi truyền, confidentiality khi lưu, kiểm soát endpoint, thiết kế tính năng riêng tư (device-to-device), giới hạn logging, application security, rõ ràng về thứ được bảo vệ, và kiểm chứng bởi bên thứ ba.

## Thay đổi chính
Xuất phát từ kinh nghiệm của WhatsApp và Secret Conversations, rồi giải bốn vấn đề lớn:
1. **Multi-device:** Messenger cho đăng nhập thiết bị mới bằng username và password, khác WhatsApp dựa vào một primary device xác thực companion device.
2. **Tính năng:** một số tính năng viết lại từ đầu, một số dùng công nghệ privacy mới (OHAI, Anonymous Credentials).
3. **Lịch sử tin nhắn:** Messenger vốn giữ lịch sử ở database server và client chỉ giữ cache nhỏ, nên Meta thiết kế hệ thống lưu trữ mã hoá mới tên **Labyrinth**: tin nhắn mã hoá nằm trên server của Meta, chỉ đọc được bằng khoá do user nắm. Labyrinth và giao thức truyền tin có hai white paper riêng.
4. **Web:** phải hỗ trợ E2EE trên web (trong đó có site Facebook chính), nơi ràng buộc khác app native và user thêm bớt thiết bị theo kiểu khác, làm multi-device phức tạp hơn.

## Vì sao
- Messenger quen lưu hộ tin nhắn và xử lý nhiều tính năng ở server, nên E2EE buộc "xây lại nhiều phần của application protocol" mà vẫn giữ tính năng.
- Bài nêu thẳng hai cái giá: telemetry cần thiết để vận hành và debug nhưng không được rò nội dung; E2EE vừa giảm khả năng nhà cung cấp bảo vệ user vừa mở rộng threat model sang chính nhà cung cấp.
- Bài không nêu số liệu rollout hay latency.

## Bài học cho SWE
- Khi thêm E2EE vào sản phẩm đang lưu lịch sử ở server, thiết kế kho lưu trữ mã hoá riêng thay vì bắt user giữ mọi thứ ở thiết bị (vì nếu không, trải nghiệm đa thiết bị và lịch sử sẽ mất).
- Khi dữ liệu phải đi device-to-device, rà lại mọi tính năng và telemetry dựa vào xử lý server (vì chúng là chỗ rò nội dung).

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2018-messenger-storage]] · [[meta-2019-service-encryption]] · [[meta-2020-messenger-lightspeed]]
