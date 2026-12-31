---
type: "source"
company: "Mattermost"
year: 2020
year_note: "Ngày ghi trên bài: 17/11/2020."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://developers.mattermost.com/blog/mysql-index-merge/"
tags: "MySQL, Index merge, Covering index, USE INDEX, ORDER BY"
concepts: ["query-planner-va-hieu-nang-truy-van"]
fulltext: true
---
# Mẹo dẫn dụ optimizer MySQL phản tác dụng, cuối cùng phải dùng USE INDEX (Mattermost, 2020)

**[[mattermost]] · 2020 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://developers.mattermost.com/blog/mysql-index-merge/)

> Số liệu là theo Mattermost, 2020, đo trên database của một khách.

## Bối cảnh
Mattermost là phần mềm chat mà khách tự chạy, nên query chậm xảy ra ở database của khách. Query lấy post mới nhất của một kênh mất vài phút, dù có index ghép đúng cho cả ba cột lọc.

## Lần sửa thứ nhất
MySQL chọn index theo thời gian tạo. Tác giả đoán nó làm vậy để khỏi phải sort, và thêm hai cột lọc vào `ORDER BY` để dẫn nó về index ghép. Kết quả query không đổi, vì hai cột đó đều so sánh bằng. Khách chạy thử thấy nhanh.

## Lần hỏng thứ hai
Vài tháng sau, khách nâng lên bản có thay đổi này và mọi thứ chậm hơn cả trước.

1. MySQL giờ chọn **index merge**: quét hai index đơn rồi lấy phần giao.
2. Một trong hai điều kiện là "chưa bị xoá", đúng với gần như cả bảng.
3. Optimizer tính chi phí theo số dòng **sau khi giao**, khoảng 195.000.
4. Thực tế nó phải quét gần 13 triệu dòng để có phần giao đó.

`ANALYZE TABLE` và `OPTIMIZE TABLE` không giúp gì.

## Chọn cách sửa cuối
| Cách | Vì sao |
|---|---|
| Tắt index merge quanh query | Tác động ở mức session, không phải từng query, và code xấu |
| `USE INDEX` | Rõ ràng, nhưng giành quyền quyết định của MySQL, có lúc sẽ sai |

Họ chọn `USE INDEX`, và query ổn định trong nhiều tháng sau đó.

## Bài học cho SWE
- Khi buộc phải ép optimizer thì ép công khai bằng hint (vì mẹo gián tiếp có thể mở đường cho một plan khác còn tệ hơn).
- Khi một cột cờ như "chưa xoá" có index riêng thì coi nó là nghi phạm (vì gần như mọi dòng đều khớp).

## Liên quan
- [[query-planner-va-hieu-nang-truy-van]]
- [[invision-2017-mysql-mrr]] · [[gocardless-2019-postgres-query-planner]] (cũng là `ORDER BY … LIMIT 1`, trên Postgres)
