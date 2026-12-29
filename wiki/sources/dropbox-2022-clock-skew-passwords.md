---
type: "source"
company: "Dropbox"
year: 2022
year_note: "Ngày đăng 2022-05-17 (trên trang)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://dropbox.tech/application/dropbox-passwords-clock-skew-payload-sync-merge"
tags: "Clock skew, Three-way merge, Sync, Zero-knowledge encryption"
concepts: ["dong-ho-va-thoi-gian", "embedded-database-va-local-first"]
fulltext: true
---
# Dropbox Passwords: mật khẩu cũ đè mật khẩu mới vì lệch giờ (Dropbox, 2022)

**[[dropbox]] · 2022 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://dropbox.tech/application/dropbox-passwords-clock-skew-payload-sync-merge)

> Theo Dropbox, 2022. Bài không nêu bao nhiêu người dùng gặp lỗi.

## Bối cảnh
Dropbox Passwords mã hoá để server không đọc được nội dung. Vì vậy server không thể quyết định bản nào mới hơn; việc gộp phải làm ở client.

Bản đầu so hai bên: bản trên máy và bản trên server, mục nào có timestamp mới hơn thì thắng. Đôi khi một mục cũ lại đè lên mục vừa sửa.

## Vì sao
Timestamp do **thiết bị** đặt. Pin CMOS chết, sai múi giờ hay malware đều làm giờ lệch. Sửa trên điện thoại rồi sửa lại trên laptop chạy chậm mười phút thì bản sửa sau mang giờ sớm hơn, và thua.

## Thay đổi chính
Client giữ thêm bản **base**: trạng thái ở lần sync gần nhất, người dùng không sửa được. Đây là three-way merge như trong Git.
1. Client so bản trên máy với base, ra danh sách thay đổi phía mình.
2. Client so bản trên server với base, ra danh sách thay đổi phía kia.
3. Mục chỉ đổi ở một bên thì lấy luôn, không cần xem giờ.
4. Mục đổi ở cả hai bên mới dùng timestamp để chọn.

Khác base nghĩa là chắc chắn mới hơn base, nên phần lớn trường hợp không còn phụ thuộc đồng hồ.

## Cái giá
Lỗi vẫn có thể xảy ra nếu hai thiết bị lệch giờ cùng sửa một mục giữa hai lần sync. Dropbox chấp nhận vì hiếm.

## Bài học cho SWE
- Khi cần biết bên nào đã đổi thì so với bản chung gần nhất (vì timestamp của client chỉ nói giờ của client).
- Khi vẫn phải dùng timestamp thì thu hẹp nó về đúng các ca xung đột thật (vì khi đó lệch giờ gây hại ít nhất).

## Liên quan
- [[dong-ho-va-thoi-gian]] · [[embedded-database-va-local-first]]
- [[figma-2019-multiplayer]] (người sau thắng, nhưng thứ tự do server định)
