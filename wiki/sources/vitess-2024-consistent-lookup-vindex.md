---
type: "source"
company: "Vitess"
year: 2024
year_note: "Ngày trong URL: 2024-04-29."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://vitess.io/blog/2024-04-29-consistent-lookup-vindex/"
tags: "Vindex, Global index, Commit order, Row lock, Sharding"
concepts: ["giao-dich-phan-tan", "sharding-va-tach-database"]
fulltext: true
---
# Giữ global index đúng mà không cần 2PC, nhờ thứ tự commit (Vitess, 2024)

**[[vitess]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://vitess.io/blog/2024-04-29-consistent-lookup-vindex/)

> Theo Vitess, 2024. Bài giải thích cơ chế, không nêu số đo hiệu năng.

## Bối cảnh
Bảng `user` shard theo `id`, nhưng query lại tìm theo `name`. Vitess giữ một bảng index riêng, shard theo `name`, trỏ tới đúng shard chứa dòng dữ liệu. Nhờ vậy query không phải hỏi mọi shard.

Cái khó là mỗi lần ghi chạm hai bảng nằm trên hai shard. Dùng 2PC thì đắt; không dùng thì có thể commit một nửa.

## Cơ chế: ba connection, commit theo thứ tự
Vitess mở ba transaction và luôn commit **Pre → Main → Post**. Một bước hỏng thì các bước còn lại rollback.

- **Insert:** ghi index ở Pre, ghi dữ liệu ở Main.
- **Delete:** xoá dữ liệu ở Main, xoá index ở Post.
- **Update:** là delete rồi insert.

## Vì sao đủ đúng
Với thứ tự này, hỏng giữa chừng chỉ để lại **index thừa**, không bao giờ để lại dữ liệu thiếu index. Query đi theo index thừa sẽ tới shard, không thấy dòng nào và trả về rỗng. Kết quả vẫn đúng dù hai bảng lệch nhau.

Index thừa chỉ gây chuyện khi cột là unique, vì lần insert sau bị báo trùng key. Khi đó Vitess:
1. Lock dòng index đang chắn.
2. Tìm và lock dòng dữ liệu tương ứng ở bảng chính.
3. Không có dòng nào thì đây là index thừa, nên cập nhật nó trỏ sang dòng mới.

## Cái giá
- Bảng index có thể còn dòng thừa. Bài không nói tới việc dọn chúng.
- Pre và Post là hai connection khác nhau, nên có thể chờ lock của nhau. Update không đổi giá trị được biến thành no-op để tránh việc này. Xoá rồi insert lại cùng giá trị trong một transaction thì vẫn bị `lock wait timeout`.

## Bài học cho SWE
- Khi phải dual write mà không có transaction chung thì chọn thứ tự sao cho lỗi giữa chừng để lại trạng thái vô hại (vì index thừa kiểm lại được bằng dữ liệu gốc).
- Khi đọc qua index có thể lệch thì luôn đối chiếu với bảng gốc trước khi tin (vì index chỉ là gợi ý đường đi).

## Liên quan
- [[giao-dich-phan-tan]] · [[sharding-va-tach-database]]
- [[uber-2024-ledgerstore-index]] (cùng bài toán, giải bằng index intent)
