---
type: "source"
company: "WhatsApp"
year: 2024
year_note: "Ngày đăng 2024-10-22 (trong URL). Bài ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://engineering.fb.com/2024/10/22/security/ipls-privacy-preserving-storage-for-your-whatsapp-contacts/"
tags: "IPLS, Identity Proof Linked Storage, Key transparency, AKD, HSM Key Vault, Cloudflare witness, Epoch signature, S3 WORM, Contact sync, NCC Group"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "xac-thuc-va-phan-quyen"]
fulltext: true
---
# IPLS: Privacy-preserving storage for your WhatsApp contacts

**[[whatsapp]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2024/10/22/security/ipls-privacy-preserving-storage-for-your-whatsapp-contacts/)

## Bối cảnh
- Danh bạ trước đây chỉ nằm trong điện thoại: mất máy là mất danh bạ, chỉ thêm được liên hệ từ điện thoại. Multi-device và nhiều account trên một máy (công việc, cá nhân) cần danh bạ riêng cho WhatsApp, đồng bộ qua thiết bị và khôi phục được.
- Lưu danh bạ trên server thì server có thể đọc; phải tìm cách để chỉ chủ account khôi phục được.

## Thay đổi chính
- **IPLS (Identity Proof Linked Storage):** client sinh khoá đối xứng, mã hoá tên liên hệ; khoá được cất trong **Key Vault dựng trên HSM** (cùng loại với sao lưu E2EE, [[whatsapp-2021-e2ee-backup]]). Lấy khoá ra phải chứng minh danh tính thiết bị chính.
- Ghép hai hạ tầng sẵn có: **key transparency** ([[whatsapp-2023-key-transparency]]) công bố mọi lần đổi identity key của thiết bị chính vào AKD; HSM kiểm identity key của client mới bằng AKD và yêu cầu client chứng minh có private key tương ứng, rồi mới trả khoá danh bạ qua kênh mã hoá giữa client và HSM.
- **Cloudflare làm nhân chứng:** ký mỗi epoch và root hash của AKD; HSM kiểm chữ ký bằng public key của Cloudflare. WhatsApp **không cập nhật AKD được nếu thiếu chữ ký**, tức phụ thuộc vào độ sẵn sàng của dịch vụ ký của Cloudflare. Proof nhất quán giữa các epoch đưa lên S3 dạng ghi một lần đọc nhiều, ai cũng lấy được. Mục tiêu: chỉ có **một** bản thư mục, được bên thứ ba xác nhận.
- Hệ thống được nhà nghiên cứu ngoài và NCC Group xem xét.

## Vì sao
- Theo WhatsApp: gắn mọi truy cập dữ liệu nhạy cảm với việc đổi identity key mà ai cũng kiểm được, giống cách quét QR phát hiện public key bị tráo.

## Bài học cho SWE
- Các primitive bảo mật đã có (HSM vault, log minh bạch) có thể ghép thành tính năng mới thay vì làm lại từ đầu.
- Thêm nhân chứng bên ngoài là thêm một phụ thuộc cứng vào độ sẵn sàng của bên đó; phải chấp nhận và thiết kế cho nó.

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[xac-thuc-va-phan-quyen]]
