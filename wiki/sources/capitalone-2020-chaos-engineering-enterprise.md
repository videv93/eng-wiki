---
type: "source"
company: "CapitalOne"
year: 2020
year_note: "Ngày đăng 2020-01-16, hiện trên trang Medium (đọc qua trình duyệt). Toàn văn từ Wayback 2026."
stage: "3. Quy mô lớn"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://medium.com/capital-one-tech/3-lessons-learned-from-implementing-chaos-engineering-at-enterprise-28eb3ffecc57"
tags: "Chaos engineering, Failure mode analysis, SLO, Observability, Baseline, Cascading failure"
concepts: ["kiem-thu-do-tin-cay"]
fulltext: true
---
# 3 Lessons Learned From Implementing Chaos Engineering at Enterprise

**[[capitalone]] · 2020 · 3. Quy mô lớn · Độ khó: Cơ bản** — [bài gốc](https://medium.com/capital-one-tech/3-lessons-learned-from-implementing-chaos-engineering-at-enterprise-28eb3ffecc57)

> Bài quan điểm của một enterprise architect về resiliency, không kể một hệ cụ thể hay số liệu; mọi nhận định dưới đây là theo CapitalOne (tác giả).

## Bối cảnh
- Tác giả hỗ trợ nhiều delivery team đưa chaos engineering vào các hệ cloud native phân tán của CapitalOne. Theo tác giả, chỉ performance và stress test là kỹ thuật cũ, không đủ để lộ điểm yếu; chaos engineering là chuỗi thí nghiệm có kiểm soát phá trạng thái ổn định.

## Thay đổi chính (ba bài học)
1. **Mục tiêu không phải 100% tin cậy:** đầu tư thời gian, công sức, công cụ cho chaos phải cân với SLO và độ quan trọng của hệ.
2. **Phủ rộng các kiểu lỗi, dựa trên failure mode analysis:** ngoài bốn nhóm công cụ hay nhắm (tài nguyên, network, dependency, ứng dụng/tiến trình) còn có:
   - *Môi trường:* cạn IP, đường truy cập để xử lý incident, và automation tự chữa phải được kiểm xem thứ nó dựa vào có sẵn khi cần.
   - *Bảo mật:* đổi chuỗi tin cậy của chứng chỉ có thể gây hậu quả bất ngờ.
   - *Con người:* phụ thuộc vào kiến thức trong đầu chuyên gia thay vì tài liệu tự phục vụ làm tăng MTTR.
   - *Quy trình:* quy trình khôi phục ít dùng phải được diễn tập định kỳ.
   - Kiểm nhiều lỗi cùng lúc để thấy hiệu ứng dây chuyền; luôn có đường rollback cho chính thí nghiệm; bắt đầu nhỏ.
3. **Observability là điều kiện tiên quyết:** cần baseline trạng thái ổn định theo từng phiên bản ứng dụng, sau một khoảng ổn định không thay đổi; đầu ra của chaos là chỉnh lại monitor, log, trace, alert.

## Vì sao
- Theo tác giả, giả định về độ tin cậy của dependency (nội bộ và bên ngoài) thường không được kiểm; chaos biến giả định thành bằng chứng.

## Bài học cho SWE
- Danh sách lỗi cần thử không dừng ở máy và network: chứng chỉ, quy trình khôi phục, on-call engineer cũng là điểm hỏng.
- Không có baseline thì không đọc được kết quả thí nghiệm.

## Liên quan
- [[capitalone-2020-active-active-shared-nothing]] · [[capitalone-2021-dynamodb-resiliency]] · [[riotgames-2019-fault-injection-testing]] (monitoring là nơi phán kết quả)
- [[kiem-thu-do-tin-cay]]
