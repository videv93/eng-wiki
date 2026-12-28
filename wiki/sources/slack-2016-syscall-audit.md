---
type: "source"
company: "Slack"
year: 2016
year_note: "Đăng tháng 11/2016 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://slack.engineering/syscall-auditing-at-scale/"
tags: "Linux Audit, Syscall, go-audit, Netlink, Detection, Elasticsearch"
concepts: ["audit-log-va-compliance", "bao-mat-ha-tang-va-secret", "observability-va-monitoring"]
fulltext: true
---
# Ghi lại syscall trên 5.500 máy để biết ai đã chạy gì (Slack, 2016)

**[[slack]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://slack.engineering/syscall-auditing-at-scale/)

> Theo Slack, 2016. Slack là tác giả của go-audit, công cụ được nói tới.

## Bối cảnh
Thiết bị nghe ở network trả lời được server đã mở bao nhiêu kết nối ra ngoài. Nó không trả lời được **process nào, user nào** mở. Thông tin đó nằm ở kernel: Linux Audit có sẵn, ghi lại syscall như `connect` hay `execve`.

Phần khó là daemon `auditd` đi kèm. Log của nó là các cặp key=value, một event trải nhiều dòng, các event xen vào nhau và đến sai thứ tự. Công cụ đọc có sẵn hợp với điều tra sau khi việc đã xảy ra, không hợp với theo dõi liên tục.

## Đường đi của một event
1. Kernel khớp syscall với rule rồi gửi event qua netlink socket.
2. **go-audit**, bản Slack viết để thay `auditd`, gom các dòng thành một JSON.
3. rsyslog gửi JSON ra khỏi máy ngay, và ghi tạm xuống đĩa khi đầu nhận không trả lời.
4. Elasticsearch lưu; ElastAlert query liên tục để tạo alert.

Năm 2016 có khoảng **5.500 instance** gửi dữ liệu, tổng cộng hàng trăm GB mỗi ngày.

## Vì sao gần như không lọc trên máy
Giả sử máy chỉ báo khi có người chạy `curl`. Kẻ tấn công đọc được rule ngay trên máy đó và dùng cách khác, còn người dùng `curl` hợp lệ thì gây alert giả. Gửi hết về một nơi thì rule nằm ngoài tầm mắt kẻ tấn công, nhiều event ghép được với nhau, và rule mới chạy thử được trên dữ liệu cũ.

Slack không chọn osquery cho server vì nó chụp trạng thái theo chu kỳ, dễ sót process chạy xong giữa hai lần chụp. Sysdig thì cần nạp kernel module.

## Cái giá
- Lượng log lớn, và cluster nhận log phải dư công suất để kẻ tấn công khó làm nó quá tải.
- Kẻ có quyền trên máy có thể tắt go-audit. Slack khuyên cho mỗi server sinh event mẫu và kiểm tra đầu nhận có thấy.

## Bài học cho SWE
- Khi thu log để phát hiện xâm nhập thì đưa log ra khỏi máy ngay và đặt rule ở nơi nhận (vì máy bị chiếm thì rule trên máy cũng lộ).
- Khi một nguồn log có thể bị tắt thì theo dõi cả sự im lặng của nó (vì không có log trông giống như không có chuyện gì).

## Liên quan
- [[audit-log-va-compliance]] · [[bao-mat-ha-tang-va-secret]] · [[observability-va-monitoring]]
- [[monzo-2022-security-detection-sigma]] (viết và thử rule trên dòng audit event)
