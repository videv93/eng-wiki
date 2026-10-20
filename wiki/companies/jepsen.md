---
type: "company"
name: "Jepsen"
years: "2020–2023"
sources: 2
---
# Jepsen

## Mạch tiến hoá
Jepsen là dự án kiểm thử độc lập về tính an toàn của database và hệ phân tán, không phải một công ty kể về hệ của mình; báo cáo 6/2020 áp công cụ Elle lên PostgreSQL một node và tìm ra chế độ "serializable" không serializable vì một bug có từ 2011, điều mà bộ test chọn tay lâu năm bỏ sót [[jepsen-2020-postgresql-12-3]]. Báo cáo 12/2023 về MySQL 8.0.34 cho thấy "Repeatable Read" mặc định của InnoDB yếu hơn tên gọi (lost update, đọc không lặp lại được) và "Serializable" của RDS vi phạm serializability khi đọc từ replica [[jepsen-2023-mysql-8-0-34]]: cùng một tên mức isolation, mỗi hệ một ngữ nghĩa.

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 3. Quy mô lớn | PostgreSQL 12.3: repeatable read là snapshot isolation; serializable có G2-item do bug phát hiện xung đột (có từ 2011), vá trong bản phụ 8/2020. | [[jepsen-2020-postgresql-12-3]] |
| 2023 | 3. Quy mô lớn | MySQL 8.0.34: Repeatable Read cho G2-item, G-single, lost update, lỗi nhất quán nội bộ trên một node khoẻ; RDS Serializable vi phạm khi replica không giữ thứ tự commit. | [[jepsen-2023-mysql-8-0-34]] |

## Concept liên quan
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[kiem-thu-do-tin-cay]]
