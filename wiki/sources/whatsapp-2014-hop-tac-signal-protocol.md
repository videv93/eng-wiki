---
type: "source"
company: "WhatsApp"
year: 2014
year_note: "Ngày đăng 18/11/2014 (trên trang signal.org). Bài của Open Whisper Systems, không phải của WhatsApp; ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://signal.org/blog/whatsapp/"
tags: "End-to-end encryption, TextSecure protocol, Signal Protocol, Rollout theo nền tảng, Android trước, Mã hoá mặc định"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "migration-khong-downtime"]
fulltext: true
---
# Open Whisper Systems partners with WhatsApp to provide end-to-end encryption

**[[whatsapp]] · 2014 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://signal.org/blog/whatsapp/)

> Bài thông báo ngắn của Open Whisper Systems (sau là Signal), đối tác chứ không phải WhatsApp; nhận định ghi "theo Open Whisper Systems". Bài sau của cùng chuỗi: [[whatsapp-2016-e2ee-hoan-tat]].

## Bối cảnh
- Open Whisper Systems đã phát triển giao thức mã hoá mở cho nhắn tin bất đồng bộ (TextSecure, sau đổi tên Signal Protocol) trong ba năm. Hai bên đã làm việc với nhau nửa năm trước khi thông báo.

## Thay đổi chính
- Bản WhatsApp Android mới nhất đã có giao thức TextSecure và **mặc định** mã hoá đầu cuối; theo bài, "hàng tỉ tin nhắn mã hoá" đã được trao đổi mỗi ngày.
- Phạm vi bước đầu: chỉ tin 1:1 trên Android. Group chat, media và các nền tảng client khác chưa có; xác minh khoá (key verification) sẽ có sau.
- Triển khai theo từng nền tảng vì WhatsApp chạy trên rất nhiều hệ điều hành di động.

## Vì sao
- Theo Open Whisper Systems: đây là triển khai mã hoá đầu cuối lớn nhất lịch sử tính tới lúc đó, và họ học được nhiều điều khi đưa giao thức lên quy mô hàng trăm triệu user.

## Bài học cho SWE
- Một thay đổi giao thức trên client không thể bật một lần: phải đi theo từng nền tảng, từng loại tin (1:1 trước, group và media sau), trong lúc hệ vẫn phải nói chuyện được với client cũ.
- Dùng giao thức mở đã được giới mật mã xem xét thay vì tự thiết kế.

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[migration-khong-downtime]]
