---
type: "source"
company: "Slalom Build"
year: 2017
year_note: "Ngày đăng 22/6/2017 hiện trên trang (bản Wayback của Medium). Sheet không ghi năm."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://medium.com/slalom-build/secret-management-architectures-finding-the-balance-between-security-and-complexity-d857ceaa2300"
tags: "Secret management, git-crypt, AWS KMS, envelope encryption, Chef Vault, HashiCorp Vault, TTL, ACL, audit, Jenkins"
concepts: ["bao-mat-ha-tang-va-secret"]
fulltext: false
read_via: webfetch
---
# Secret Management Architectures: Finding the balance between security and complexity

**[[slalom]] · 2017 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://medium.com/slalom-build/secret-management-architectures-finding-the-balance-between-security-and-complexity-d857ceaa2300)

> Bài của một công ty tư vấn, kể hai kiến trúc đã làm cho khách (không nêu tên). Đọc qua bản Wayback bằng WebFetch; `raw/` chỉ là placeholder. Mọi nhận định là "theo tác giả".

## Bối cảnh
- Secret (mật khẩu, API key) thường nằm dạng plain text trong code hoặc file cấu hình, có khi chỉ được che bằng repo private. Tác giả đề nghị bắt đầu bằng các câu hỏi: người nghỉ việc thì xoay vòng secret có dễ không, lộ thì bao lâu mới khoanh được, có audit ai đọc secret không, có tách quyền dev/prod không, nhiều cloud và ứng dụng có cùng lấy được không.

## Thay đổi chính
- **Ba mức phức tạp** để đo hiện trạng và đặt đích: (1) chỉ giới hạn quyền truy cập (repo private), (2) mã hoá secret trước khi lưu, (3) có hệ quản lý (ai được đọc, audit log, TTL).
- **Các mảnh ghép:**
  - *git-crypt:* mã hoá file trong repo qua git hook, nhiều key cho nhiều nhóm secret (dev/prod cùng repo, khác key). Nhược: conflict trên file mã hoá không hiện marker, nên tác giả khuyên để secret ở repo riêng, ít người đóng góp.
  - *AWS KMS:* mã hoá chính key mã hoá rồi lưu bản đã mã hoá cạnh secret (envelope encryption); rẻ và đơn giản, đổi lại phụ thuộc availability của AWS.
  - *Chef Vault:* node Chef lấy secret lúc provisioning theo query; danh sách quyền là tĩnh, node mới không tự có quyền mà phải chạy lại query.
  - *HashiCorp Vault:* ACL, audit, TTL, nhiều backend; đổi lại cần người vận hành chính Vault.
- **Kiến trúc 1 (khách ở mức 1, ít nguồn lực):** secret trong repo riêng mã hoá bằng git-crypt; Jenkins giải mã và đẩy lên Chef Vault, kèm job 5 phút một lần làm mới danh sách quyền. Chưa giải quyết xoay vòng.
- **Kiến trúc 2:** instance trên AWS chạy một app nhỏ (tải từ S3 qua user-data) xác thực với Vault và lưu token trước khi chef-client chạy; recipe đọc secret qua gem Ruby. Vì khách muốn "vá" instance tại chỗ thay vì dựng lại, thêm cron lấy token mới trước khi TTL hết.

## Vì sao
- Theo tác giả, càng an toàn càng phức tạp; mục tiêu là mức an toàn chấp nhận được với dự án, đi từng bậc theo kỹ năng của team. Câu hỏi "key mã hoá cất ở đâu" cuối cùng là chọn một bên tin cậy (AWS, hay cơ chế của Vault).

## Bài học cho SWE
- Đặt bậc hiện tại và bậc kế tiếp của quản lý secret thay vì nhảy thẳng lên công cụ phức tạp nhất.
- Cơ chế quyền tĩnh (Chef Vault) sinh việc bù bằng job định kỳ; TTL ngắn cộng instance sống lâu sinh việc làm mới token. Vòng đời instance quyết định thiết kế secret.

## Liên quan
- [[slalom-2016-lego-monolith]] · [[slalom-2018-aws-multi-account]] · [[monzo-2019-quan-ly-secret]] · [[uber-2025-quan-ly-secret-multi-cloud]]
- [[bao-mat-ha-tang-va-secret]]
