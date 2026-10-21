---
type: "source"
company: "WhatsApp"
year: 2021
year_note: "Ngày đăng 2021-09-10 (trong URL). Bài ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://engineering.fb.com/2021/09/10/security/whatsapp-e2ee-backups/"
tags: "E2EE backup, HSM, Backup Key Vault, ChatD, Password attempt limit, 64-digit key, iCloud, Google Drive, Geo-distributed"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "bao-mat-ha-tang-va-secret", "do-tin-cay-va-multi-region"]
fulltext: true
---
# How WhatsApp is enabling end-to-end encrypted backups

**[[whatsapp]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2021/09/10/security/whatsapp-e2ee-backups/)

> Phần tiếp năm 2026 về đội HSM: [[whatsapp-2026-e2ee-backup-hsm]].

## Bối cảnh
- Tin nhắn đã mã hoá đầu cuối, nhưng bản sao lưu lịch sử chat lên Google Drive hay iCloud thì chỉ được bảo vệ bởi chính nhà cung cấp lưu trữ. Đó là lỗ hổng lớn nhất còn lại của lời hứa "chỉ hai đầu đọc được".
- WhatsApp phục vụ hơn 2 tỉ người (2021).

## Thay đổi chính
- Bản sao lưu được mã hoá bằng một khoá ngẫu nhiên riêng. User tự giữ khoá (chuỗi 64 chữ số) hoặc dùng mật khẩu.
- Nếu chọn mật khẩu, khoá được cất trong **Backup Key Vault dựng trên HSM**. HSM kiểm mật khẩu, giới hạn số lần thử, sai quá số lần thì khoá bị khoá vĩnh viễn (chống dò mật khẩu). WhatsApp chỉ biết là có một khoá trong HSM, không biết khoá.
- **ChatD**, dịch vụ front-end giữ kết nối client và xác thực client-server, chuyển các tin mã hoá giữa client và HSM mà không đọc được nội dung.
- Bản sao lưu được sinh như một luồng dữ liệu liên tục, mã hoá đối xứng bằng khoá trên, rồi mới đẩy lên iCloud hay Google Drive.
- **Độ sẵn sàng:** vault phân tán theo địa lý ở nhiều data center để chạy tiếp khi một data center hỏng.

## Vì sao
- Theo WhatsApp: để cả WhatsApp lẫn nhà cung cấp lưu trữ đều không truy cập được bản sao lưu hay khoá của nó.

## Bài học cho SWE
- Khi dữ liệu phải phục hồi được bằng mật khẩu người dùng nhớ, phần cứng chống can thiệp (HSM) là nơi thực thi giới hạn số lần thử mà chính nhà vận hành không vượt qua được.
- Một dịch vụ quan trọng như vậy phải có độ sẵn sàng của hạ tầng chính (đa data center), vì mất vault là mất khả năng khôi phục của mọi user.

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[bao-mat-ha-tang-va-secret]]
- [[do-tin-cay-va-multi-region]]
