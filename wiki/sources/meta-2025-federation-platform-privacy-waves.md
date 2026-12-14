---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-08-11 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/08/11/security/federation-platform-privacy-waves-meta-distributes-compliance-tasks/"
tags: "Federation Platform, Privacy Waves, Compliance, Workstream, Task distribution, Ownership resolution, Privacy flags"
concepts: ["tu-dong-hoa-van-hanh", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Federation Platform và Privacy Waves (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/08/11/security/federation-platform-privacy-waves-meta-distributes-compliance-tasks/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Đáp ứng nghĩa vụ privacy ở quy mô Meta cần hàng nghìn kỹ sư mỗi người làm các task nhỏ, chuyên biệt, theo hàng trăm áp lực pháp lý và chủ đề. Làm ad hoc gây mệt vì task, khó đạt tiến độ, khó ưu tiên và loại trùng task giữa các team, và làm giảm trải nghiệm developer.

## Thay đổi chính
Meta xây hai thành phần:
1. **Federation Platform**: chia các sáng kiến compliance lớn thành workstream nhỏ, phân task cho đúng team và theo dõi đến khi xong. Một workstream là file cấu hình bằng code mô phỏng vòng đời của một privacy issue: scrape cờ privacy (có thể chạy hằng ngày hoặc qua API intake), phân giải ownership (qua catalog trung tâm map asset tới chủ), gom nhóm cờ liên quan (cùng chủ hoặc cùng thư mục) để sửa hàng loạt, rồi phân phối, xử lý và xác minh.
2. **Privacy Waves**: gom task thành các batch hằng tháng với nhịp dự đoán được để team lập kế hoạch thay vì xử lý phản ứng.

## Vì sao
- Một nơi quản lý tập trung cho phép ưu tiên, theo dõi, loại trùng task giữa tổ chức và có hồ sơ nhất quán cho cơ quan quản lý và kiểm toán.
- Nhịp theo tháng cải thiện chất lượng và trách nhiệm giải trình khi phân task.
- Kết quả theo Meta: quản lý hơn 100.000 task mỗi năm trong thời hạn; survey nội bộ cho thấy cảm nhận tích cao hơn nhiều với task Privacy Waves so với task ad hoc; ước tính tiết kiệm hàng trăm nghìn giờ kỹ sư. Cách này mở rộng sang security, accessibility và các mảng khác.
- Cái giá: bài không nêu chi phí xây và duy trì nền tảng; số tiết kiệm là ước tính của Meta.

## Bài học cho SWE
- Khi hàng nghìn team phải làm nhiều task nhỏ cùng loại, gom thành nhịp cố định (batch hằng tháng) kèm nền tảng phân phối chung (vì ad hoc gây mệt và khó theo dõi).
- Khi định nghĩa một loại task mới, buộc workstream mô tả cả detect, ownership, remediate và verify bằng code (vì phát hiện không đi kèm xác minh thì không biết đã xong).

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2025-data-understanding-pai]] · [[meta-2023-automating-data-removal]]
