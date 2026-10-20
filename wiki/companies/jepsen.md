---
type: "company"
name: "Jepsen"
years: "2020–2020"
sources: 1
---
# Jepsen

## Mạch tiến hoá
Jepsen là dự án kiểm thử độc lập về tính an toàn của database và hệ phân tán, không phải một công ty kể về hệ của mình; nguồn duy nhất trong wiki (6/2020) áp công cụ Elle lên PostgreSQL một node và tìm ra chế độ "serializable" không serializable vì một bug có từ 2011, điều mà bộ test chọn tay lâu năm bỏ sót [[jepsen-2020-postgresql-12-3]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | PostgreSQL 12.3: repeatable read là snapshot isolation; serializable có G2-item do bug phát hiện xung đột (có từ 2011), vá trong bản phụ 8/2020. | [[jepsen-2020-postgresql-12-3]] |

## Concept liên quan
- [[giao-dich-phan-tan]]
- [[kiem-thu-do-tin-cay]]
