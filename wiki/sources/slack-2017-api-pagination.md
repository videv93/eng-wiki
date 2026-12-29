---
type: "source"
company: "Slack"
year: 2017
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://slack.engineering/evolving-api-pagination-at-slack/"
tags: "API design, Pagination, Cursor, Backward compatibility"
concepts: ["api-design-va-graphql"]
fulltext: true
---
# Phân trang bằng một cursor mà client không cần hiểu (Slack, 2017)

**[[slack]] · 2017 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://slack.engineering/evolving-api-pagination-at-slack/)

> Theo Slack, 2017.

## Bối cảnh
Nhiều endpoint của Slack ra đời khi kết quả chỉ vài trăm bản ghi. Giờ có endpoint trả hàng trăm nghìn. Ứng dụng bên ngoài thường cần **lấy hết** một danh sách, ví dụ mọi user của team hay mọi message của một channel.

## Hai cách phổ biến
**Offset** (`LIMIT 20 OFFSET 40`) dễ làm và cho nhảy tới trang bất kỳ. Nhưng:
- Database vẫn đọc cả phần bị bỏ qua, nên trang càng xa càng chậm.
- Có message mới giữa hai lần gọi thì các trang bị lệch, và client nhận trùng hoặc sót.

**Cursor** trả về mốc của bản ghi kế tiếp, lần sau lấy từ mốc đó. Database dùng được index và các trang không bị lệch. Đổi lại, không biết tổng số trang và không nhảy trang được.

## Slack chọn gì
Cursor, nhưng là một chuỗi **opaque**: client không đọc, chỉ việc gửi lại.

1. Client gọi kèm `limit`.
2. Server lấy dư một bản ghi. Có bản ghi dư nghĩa là còn trang sau.
3. Server mã hoá mốc bằng Base64, ví dụ `user:W07QCRPA4`, trả trong `next_cursor`.
4. Client gửi lại chuỗi đó. Chuỗi rỗng là hết.

Vì client không nhìn vào trong, mỗi endpoint tự chọn cách làm. Endpoint cũ còn dùng offset chỉ cần mã hoá `offset:10`. Dữ liệu nằm trên hai shard thì gói hai mốc vào một cursor.

Slack tham khảo cách của Relay, nhưng không theo trọn đặc tả vì sẽ phá tương thích ngược.

## Cái giá
Chỉ đi tới, không đi lùi, không có tổng số. Cursor cần một cột duy nhất và có thứ tự. Bài không nêu số đo trước và sau.

## Bài học cho SWE
- Khi trả danh sách thì phân trang ngay từ đầu, dù danh sách đang nhỏ (vì thêm sau là phải giữ tương thích với client cũ).
- Khi đưa token cho client thì làm nó opaque (vì server đổi được cách lấy dữ liệu mà không đổi API).

## Liên quan
- [[api-design-va-graphql]]
- [[stripe-2017-api-versioning]] · [[meta-2017-relay-modern]]
