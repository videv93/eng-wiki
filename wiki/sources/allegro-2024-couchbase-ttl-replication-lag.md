---
type: "source"
company: "Allegro"
year: 2024
year_note: "Tháng 2/2024 theo URL."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.allegro.tech/2024/02/couchbase-expired-docs-tuning.html"
tags: "Couchbase, XDCR, TTL, Replication lag, Active-active"
concepts: ["data-retention-va-xoa-du-lieu", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Document hết hạn làm nghẽn replication giữa hai data center của Allegro (Allegro, 2024)

**[[allegro]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://blog.allegro.tech/2024/02/couchbase-expired-docs-tuning.html)

> Theo Allegro, 2024. Couchbase bản community v6.

## Bối cảnh
Khách của Allegro đổi kiểu xem danh sách nhưng trang tải lại vẫn hiện kiểu cũ, có lúc tới một phút. Lựa chọn được lưu trong Couchbase, chạy **active-active** ở hai data center, replicate hai chiều bằng XDCR. Request đổi lựa chọn và request tải trang đi qua hai domain, nên có thể rơi vào hai data center khác nhau.

Bình thường replication nhanh hơn một vòng request, nên không ai thấy gì.

## Tìm nguyên nhân
1. Metric của Couchbase và thời gian đọc ghi đều ổn định, kể cả lúc khách phàn nàn.
2. Team viết **cb-tracker**: ghi một document ở cluster A rồi đo bao lâu thì đọc được ở B, và ngược lại, giống `ping`.
3. Biểu đồ cho thấy lag tăng vọt **hai lần mỗi giờ**, cách nhau khoảng 20 phút.
4. Chu kỳ đó khớp với tiến trình dọn document hết hạn, chạy 60 phút một lần trên mỗi cluster.

## Vì sao
Couchbase không xoá document ngay khi hết TTL, chỉ bỏ qua lúc đọc. Tiến trình dọn xoá dồn cả lô, và mặc định **mỗi lần xoá cũng được replicate**. Cả giờ document hết hạn đổ vào XDCR cùng lúc, thay đổi thật của khách phải xếp hàng phía sau.

Việc replicate này là thừa, vì cluster bên kia cũng tự dọn document của nó.

## Thay đổi chính
- Đổi cờ `filterExpiration` để không replicate các lần xoá do hết hạn.
- Dọn thường xuyên hơn để mỗi lô nhỏ đi.

Sau đó không còn đợt lag nào.

## Cái giá
Bài không nêu số document, mức lag cụ thể hay chi phí của việc dọn thường xuyên hơn.

## Bài học cho SWE
- Khi dữ liệu có TTL thì hỏi việc xoá thật diễn ra lúc nào và có đi qua replication không (vì xoá dồn lô là tải ghi ẩn).
- Khi replication lag ảnh hưởng người dùng thì đo bằng một lần ghi rồi đọc thật ở đầu kia (vì metric của từng cluster không cho thấy khoảng giữa).

## Liên quan
- [[data-retention-va-xoa-du-lieu]] · [[do-tin-cay-va-multi-region]]
- [[discord-2017-billions-messages]] (xoá cũng để lại việc cho database)
