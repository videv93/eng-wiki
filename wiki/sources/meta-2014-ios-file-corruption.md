---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-08-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2014/08/12/ios/debugging-file-corruption-on-ios/"
tags: "iOS, Core Data, SQLite, File descriptor, Race condition, Honeypot file, lldb, fishhook, SPDY, SSL, Crash rate"
concepts: ["su-co-va-postmortem", "kien-truc-frontend", "hardware-failure-va-data-corruption"]
fulltext: true
---
# Debugging file corruption on iOS (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2014/08/12/ios/debugging-file-corruption-on-ios/)

> Số liệu là theo Facebook, 2014.

## Bối cảnh
- Một crash hàng đầu của app iOS nằm trong Core Data (ORM trên SQLite), nửa tá mã lỗi khác nhau, nhiều tháng chưa có hướng.
- Release hằng tháng: chỉ khoanh được vài nghìn commit, và A/B test làm không rõ lỗi do code hay cấu hình.

## Thay đổi chính
1. **Một đoạn code đổi sang SQLite trực tiếp**, truy cập tuần tự. Vẫn corruption, nên nghi thread hoặc process khác ghi đè file.
2. **Honeypot file** mở ngay trước file SQLite; ai ghi vào là thủ phạm, file hỏng được đính kèm crash report.
3. Phân tích hex: các file hỏng cùng prefix `17 03 03 00 28`. Breakpoint có điều kiện trong `lldb` trên `write()` dừng ở network stack SPDY.
4. **Bằng chứng trực tiếp:** dùng fishhook rebind `write` để abort ngay tại lời gọi khi ai ghi vào honeypot; ngày hôm sau có stack trace.
5. Nguyên nhân: SSL layer giữ file descriptor thô, còn SPDY dùng wrapper `CFSocket`. Socket SPDY đóng trước, SSL vẫn ghi vào descriptor đã được cấp lại cho file database.

## Vì sao
- Vòng đời descriptor của hai layer không sync nên có race window. Bug nằm trong code cũ, lộ ra khi bật kết nối bảo mật mặc định cho mọi user.
- Sửa trong vài giờ; crash rate app iOS giảm một nửa.

## Bài học cho SWE
- Khi file bị ghi hỏng không rõ ai ghi, mở honeypot file và hook system call ghi để abort kèm stack trace, vì ở codebase lớn đọc code không tìm ra thủ phạm.
- Khi một layer giữ file descriptor thô, gắn vòng đời của nó vào chủ sở hữu socket, vì descriptor đã đóng sẽ được cấp lại cho file khác.

## Liên quan
- [[hardware-failure-va-data-corruption]]
- [[su-co-va-postmortem]] · [[kien-truc-frontend]]
- [[meta-2012-rebuilding-ios-app]] · [[meta-2023-facebook-ios-architecture]]
