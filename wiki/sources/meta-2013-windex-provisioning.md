---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-07-11 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2013/07/11/core-infra/windex-automation-for-database-provisioning/"
tags: "Windex, MySQL Pool Scanner, MPS, Database provisioning, Spare pool, State machine, Retry, Failure pattern detection, Revalidation"
concepts: ["tu-dong-hoa-van-hanh", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Windex: Automation for database provisioning (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/07/11/core-infra/windex-automation-for-database-provisioning/)

> Số liệu là "theo Facebook", năm 2013. Đi cặp với MPS: [[meta-2013-mysql-pool-scanner]].

## Bối cảnh
- MPS tự phát hiện lỗi host MySQL và thay bằng host trong spare pool; nó chỉ làm được việc khi spare pool còn host. Windex lo phần cấp lại host: ban đầu chỉ wipe host rời production, cài lại từ OS tới MySQL rồi trả vào spare pool, về sau lo mọi provisioning host MySQL, kể cả host mới lắp rack.

## Thay đổi chính
- **Provisioning là một state machine, MPS và Windex chỉ nối nhau qua state:**
1. MPS thấy secondary lỗi, thay bằng spare, đặt host lỗi sang `re-image`. Host mới chỉ cần tạo ở state này.
2. Windex poll MPS lấy host `re-image`, kiểm tra an toàn: hostname hợp lệ, host không thuộc service tier MySQL nào, asset system không còn ghi "in use".
3. Windex hỏi hệ thống asset và repair: host đang bảo trì thì job vào `repair`, sạch rồi mới sang `queued`.
4. Hệ thống provisioning cài lại OS, sanity check; lỗi thì tự mở repair ticket.
5. Script post install cài và cấu hình MySQL; script check install chạy bộ kiểm tra đầy đủ rồi trả host vào spare pool.
- **Retry có giới hạn, rồi dừng theo pattern:** mỗi bước retry tối đa N lần (ví dụ 5 lần provision, 10 lần post install). Job fail thì Windex tạo job mới, nên có thể lặp vô hạn; Windex đếm lỗi liên tiếp theo host và quá ngưỡng thì đặt `needs review` để chặn job mới cho tới khi kỹ sư xử lý.
- **Kiểm tra lại trước mỗi bước, không chỉ lúc tạo job.**

## Vì sao
- State có thể đổi giữa lúc tạo job và lúc chạy. Ví dụ trong bài: nâng BIOS cho spare nhưng quên cập nhật danh sách hợp lệ của MPS, MPS đẩy cả loạt spare sang `re-image`; DBA trả chúng về spare, MPS lại dùng một số để thay host production. Job `queued` cũ lúc này trỏ vào host production. Vì Windex kiểm tra lại state MPS trước khi re-image, các job đó bị `rejected` mà không hỏng gì.
- `needs review` biến host lỗi lặp lại, trước đây nằm im trong rack, thành việc tìm root cause.

## Bài học cho SWE
- Khi automation tác động lên máy production dựa trên state có thể đổi giữa chừng thì kiểm tra lại điều kiện ngay trước mỗi bước, vì một quyết định đúng lúc tạo job có thể sai lúc chạy.
- Khi job tự tạo lại sau lỗi thì đếm lỗi liên tiếp theo đối tượng và chuyển sang một state chờ người xem, vì retry tự động không giới hạn thành vòng lặp vô hạn.

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2011-fbar-tu-sua-loi]] · [[meta-2011-mysql-backup-xtrabackup]]
