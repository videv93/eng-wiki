---
type: "company"
name: "Nubank"
years: "2019–2024"
sources: 4
---
# Nubank

## Mạch tiến hoá
Năm 2019: thay vì mỗi team nhỏ (2–8 người) tự trực, họ gộp nhiều team vào một lịch trực chung để mỗi người trực ít ngày hơn, với điều kiện mọi alert có runbook thử với người ngoài team và không còn alert chập chờn; team sở hữu là lớp hai best-effort [[nubank-2019-on-call-dung-chung]]. Năm 2023, đơn vị bảo hiểm NuSeguros mô tả vòng vận hành: vi phạm SLO tự sinh ticket, họp mỗi ca trực và theo dõi nguyên nhân gốc tạo mới so với đã giải [[nubank-2023-operational-excellence]]. Năm 2022, kinh nghiệm alert cho model real-time (sai mà không lỗi) được tổng hợp thành quy tắc viết alert [[nubank-2022-alert-ml-realtime]]. Năm 2024, team công cụ cho data scientist tổng kết cách làm công cụ nội bộ như một sản phẩm, thuyết phục người dùng bằng giá trị chứ không bằng mệnh lệnh [[nubank-2024-cong-cu-noi-bo-cho-ds-ml]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Lịch trực chung cho nhiều team: 5 ca/tuần, runbook bắt buộc, không alert chập chờn, lớp hai best-effort; dọn alert trước khi gộp. | [[nubank-2019-on-call-dung-chung]] |
| 2022 | 3. Quy mô lớn | Thực hành alert cho model real-time: giá trị kỳ vọng + khung thời gian, link hành động, chỉnh/ack tại alert, heartbeat, ngưỡng cỡ mẫu. | [[nubank-2022-alert-ml-realtime]] |
| 2023 | 3. Quy mô lớn | NuSeguros: SLO từ lúc thiết kế, vi phạm SLO tự mở ticket, trực theo tuần, playbook do người trực viết, metric nguyên nhân gốc tạo mới/đã giải. | [[nubank-2023-operational-excellence]] |
| 2024 | 3. Quy mô lớn | Bài học làm công cụ nội bộ cho DS/ML: quản lý như sản phẩm, đo cách dùng bằng log, ví dụ chạy như test, semver và API công khai. | [[nubank-2024-cong-cu-noi-bo-cho-ds-ml]] |

## Concept liên quan
- [[nen-tang-ml]]
- [[nen-tang-noi-bo-cho-service]]
- [[xu-ly-su-co-va-on-call]]
