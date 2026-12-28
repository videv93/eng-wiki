---
type: "source"
company: "Slack"
year: 2025
year_note: "Đăng 2025-04-14 theo ngày trên trang; tính năng ra mắt 2/2025 theo bài. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://slack.engineering/building-slacks-anomaly-event-response/"
tags: "Anomaly Event Response, AER, audit log, anomaly, Tor exit node, data exfiltration, session fingerprint, ngưỡng theo tổ chức, chấm dứt session tự động, async job, thông báo dedup"
concepts: ["bao-mat-ha-tang-va-secret", "xac-thuc-va-phan-quyen", "tu-dong-hoa-van-hanh", "audit-log-va-compliance"]
fulltext: true
---
# Building Slack's Anomaly Event Response

**[[slack]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://slack.engineering/building-slacks-anomaly-event-response/)

> Bài giới thiệu tính năng bảo mật cho khách Enterprise Grid; ít số liệu vận hành.

## Bối cảnh
- Slack đã có audit log loại `anomaly` (đăng nhập bất thường, tải malware, truyền dữ liệu bất thường) nhưng khách phải tự xem hoặc tích hợp vào công cụ bảo mật; nhiều tổ chức không đủ nguồn lực. Khoảng cách phát hiện → phản ứng có thể là ngày hoặc giờ.

## Thay đổi chính
- **AER** tự động chấm dứt mọi session của user khi phát hiện hành vi rủi ro cao; mục tiêu rút khoảng cách xuống vài phút.
- Bộ phát hiện chọn theo độ phổ biến: truy cập từ Tor exit node, tải quá nhiều (dấu hiệu exfiltration), scraping bằng công cụ không phải của Slack, session fingerprint không khớp, khối lượng/mẫu API bất thường, user agent lạ. Tổ chức tự chọn phát hiện nào kích hoạt phản ứng, phát hiện nào chỉ ghi log.
- Ba thành phần: **engine phát hiện** trên hàng tỉ event/ngày, kết hợp luật và **ngưỡng động tính theo lịch sử từng tổ chức** (cái bất thường ở tổ chức này là bình thường ở tổ chức khác); **khung quyết định** kiểm cấu hình khách và xem các payload trước đó để phát hiện kẻ tấn công vẫn tiếp tục sau khi bị cắt session, đồng thời tránh vòng lặp cắt session user hợp lệ; **điều phối phản ứng** chạy qua job bất đồng bộ.
- Mỗi lần phản ứng ghi audit log riêng (`user_sessions_reset_by_anomaly_event_response`) kèm loại anomaly và `session_id` gốc; email cho user, thông báo cho Org Owner/Security Admin theo cấu hình, gộp khi một người giữ nhiều vai trò.

## Vì sao
- Theo Slack, đưa phản ứng tự động vào nền tảng cho mọi khách, khách lớn vẫn tự xây thêm lớp riêng.

## Bài học cho SWE
- Ngưỡng phát hiện nên theo baseline của từng tenant để giảm báo giả.
- Hành động tự động cần dấu vết nối về tín hiệu gốc và chặn vòng lặp phản ứng.

## Liên quan
- [[audit-log-va-compliance]]
- [[bao-mat-ha-tang-va-secret]] · [[xac-thuc-va-phan-quyen]] · [[tu-dong-hoa-van-hanh]]
