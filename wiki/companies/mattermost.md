---
type: "company"
name: "Mattermost"
years: "2020–2020"
sources: 1
---
# Mattermost

## Mạch tiến hoá
Phần mềm chat khách có thể tự chạy. Nguồn duy nhất trong wiki (2020) kể hai lần sửa một query MySQL chọn sai index ở database của khách [[mattermost-2020-mysql-index-merge]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 2. Tăng trưởng | Đổi `ORDER BY` để dẫn optimizer → index merge chậm hơn → `USE INDEX`. | [[mattermost-2020-mysql-index-merge]] |

## Concept liên quan
- [[query-planner-va-hieu-nang-truy-van]]
