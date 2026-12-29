---
type: "source"
company: "Dropbox"
year: 2020
year_note: "Ngày đăng 2020-03-09 (trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://dropbox.tech/infrastructure/rewriting-the-heart-of-our-sync-engine"
tags: "Sync engine, Rewrite, Rust, Data model, Strong consistency"
concepts: ["embedded-database-va-local-first", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Dropbox viết lại sync engine vì data model, không phải vì code xấu (Dropbox, 2020)

**[[dropbox]] · 2020 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://dropbox.tech/infrastructure/rewriting-the-heart-of-our-sync-engine)

> Theo Dropbox, 2020.

## Bối cảnh
Sync engine đời đầu ra từ 2008, khi chưa có chia sẻ. Tới 2016 nó phục vụ hàng trăm triệu người và đã được sửa nhiều năm, nhưng mỗi thay đổi hành vi vẫn phải rollout rất vất vả, người mới mất nhiều năm để hiểu.

## Vì sao sửa dần không đủ
- **File không có ID.** Dời một file được ghi thành xoá ở chỗ cũ và thêm ở chỗ mới. Network đứt giữa hai bước thì file biến mất ở mọi thiết bị khác.
- **Data model quá dễ dãi.** Nhiều trạng thái sai vẫn hợp lệ, nên test không biết báo gì.
- **Thread tuỳ ý.** Thứ tự chạy do hệ điều hành quyết định, lỗi không tái hiện được.

Refactor, thêm type annotation hay tối ưu hotspot đều đã làm. Không cách nào đổi được khái niệm gốc của hệ.

## Câu hỏi trước khi viết lại
Dropbox rút ra một danh sách kiểm: đã hết cách sửa dần chưa, có hiểu hệ cũ không, có đủ người không, chịu được ít tính năng mới hơn không, và vì sao lần này sẽ tốt hơn.

## Hệ mới: Nucleus
- File và thư mục có ID; dời thư mục là một thao tác nguyên tử, bất kể bên trong có bao nhiêu file.
- Giao thức bảo đảm client và server cùng nhìn một trạng thái trước khi thay đổi. Lệch là bug.
- Viết bằng Rust, để compiler kiểm nhiều điều kiện.
- Gần như mọi logic chạy trên **một thread**; I/O và hash đẩy ra ngoài.

## Vì sao một thread
Cố định đầu vào và lịch chạy thì kết quả luôn giống nhau, nên lỗi ngẫu nhiên tái hiện được từ một con số.

## Cái giá
Khoảng bốn năm làm việc. Mỗi tính năng thêm vào hệ cũ đẩy đích của hệ mới xa hơn. Bài không nêu số liệu về lỗi hay hiệu năng trước và sau.

## Bài học cho SWE
- Khi cân nhắc viết lại thì hỏi vấn đề nằm ở code hay ở data model (vì chỉ data model mới không sửa dần được).
- Khi client có thể offline lâu thì cho mỗi đối tượng một ID cố định (vì dùng đường dẫn làm danh tính biến việc dời thành xoá).

## Liên quan
- [[embedded-database-va-local-first]] · [[doi-ngon-ngu-va-runtime]]
- [[dropbox-2020-test-sync-engine]] (cách họ dám thay) · [[meta-2020-messenger-lightspeed]] (cũng viết lại client)
