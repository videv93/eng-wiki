---
type: "source"
company: "Dropbox"
year: 2014
year_note: "Đăng 2014-01-12 theo metadata trang (incident từ tối thứ Sáu 2014-01-10). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://dropbox.tech/infrastructure/outage-post-mortem"
tags: "Incident, nâng cấp OS, script bảo trì, MySQL master-replica, khôi phục từ backup, replay binlog song song, kiểm trạng thái cục bộ"
concepts: ["su-co-va-postmortem", "failover-va-replica", "tu-dong-hoa-van-hanh", "backup-va-restore"]
fulltext: true
---
# Outage post-mortem

**[[dropbox]] · 2014 · 3. Quy mô lớn · Độ khó: Cơ bản** — [bài gốc](https://dropbox.tech/infrastructure/outage-post-mortem)

## Bối cảnh
- Dropbox chạy hàng nghìn database, mỗi DB một master và hai replica, cộng backup full và incremental ở môi trường riêng. Các DB này giữ metadata cho tính năng (chia sẻ album, camera upload, một số API), không giữ nội dung file.

## Thay đổi chính (diễn biến)
- Tối thứ Sáu, bảo trì nâng cấp OS: script phải kiểm máy không còn dữ liệu đang dùng trước khi cài lại. Một bug nhỏ làm script cài lại cả vài máy đang phục vụ, trúng cả cặp master-replica, site sập.
- Phục hồi bằng **backup** vì cả replica cũng mất: phần lớn chức năng trở lại sau khoảng 3 giờ, nhưng vài DB lớn khôi phục chậm nên tới 16:40 Chủ nhật mới đầy đủ.

## Vì sao (bài học Dropbox rút ra)
- Script kiểm trạng thái **từ xa** đã sai; Dropbox thêm lớp kiểm **trên chính máy đích**: máy tự nhận biết đang chạy process quan trọng thì từ chối lệnh có tính phá huỷ.
- Công cụ chuẩn khôi phục MySQL từ backup chậm với dữ liệu lớn; họ viết công cụ **replay binlog song song** (hẹn open source).

## Bài học cho SWE
- Replica bảo vệ khỏi hỏng phần cứng, không bảo vệ khỏi automation chạy nhầm lên cả master lẫn replica; thời gian khôi phục từ backup mới là RTO thật.
- Lệnh phá huỷ nên bị chặn ở đích (máy tự biết vai trò của nó), không chỉ dựa vào kiểm tra phía công cụ gọi.

## Liên quan
- [[backup-va-restore]]
- [[su-co-va-postmortem]] · [[failover-va-replica]] · [[tu-dong-hoa-van-hanh]]
- Dropbox về sau loại kịch bản phục hồi lâu hơn 20 phút: [[dropbox-2021-incident-management]]
