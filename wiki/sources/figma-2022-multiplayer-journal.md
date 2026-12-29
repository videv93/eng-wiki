---
type: "source"
company: "Figma"
year: 2022
year_note: "Ngày đăng 2022-10-20 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.figma.com/blog/making-multiplayer-more-reliable/"
tags: "Write-ahead log, DynamoDB, Checkpoint, Fencing, Dark launch"
concepts: ["collaborative-editing", "failover-va-replica", "migration-khong-downtime"]
fulltext: true
---
# Figma thêm journal để server sập không mất một phút làm việc (Figma, 2022)

**[[figma]] · 2022 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.figma.com/blog/making-multiplayer-more-reliable/)

> Theo Figma, 2022.

## Bối cảnh
Server multiplayer giữ file trong RAM và chỉ ghi cả file lên S3 mỗi 30–60 giây. Hệ quả:
- Server sập thì mất tới **60 giây** việc của mọi người.
- Mỗi lần deploy, mọi file đang mở phải ghi cùng lúc, đẩy tải database lên đột ngột.

## Thay đổi chính
Thêm một **journal** trên DynamoDB, ghi phần thay đổi khoảng 0,5 giây một lần. Mỗi thay đổi có số thứ tự; bản ghi cả file cũng mang số đó.
1. Server mở file, đọc bản ghi cả file gần nhất từ S3.
2. Đọc các dòng journal có số lớn hơn.
3. Áp lên và tiếp tục.

## Giữ journal không hỏng
- **Hai server cùng giữ một file:** server phải ghi lock vào một bảng, và mỗi lần ghi journal đều kiểm lock còn là của mình.
- **Bỏ sót một write path:** code Rust gói file trong một kiểu dữ liệu, muốn sửa thì phải qua journal.
- **Sao chép sang region khác:** bảng toàn cầu của DynamoDB sẽ làm chi phí tăng gấp 6. Họ bảo đảm journal luôn được ghi thành file trong 30 phút, vì S3 đã có bản sao ở region khác.

## Kiểm trước khi tin
Journal chạy ở chế độ chỉ ghi. Một job lấy bản A, áp journal rồi so từng byte với bản B. Sau khoảng 400.000 lần khớp liên tiếp mới bắt đầu đọc từ journal.

## Vì sao
Kích thước thay đổi nhỏ hơn cả file nhiều bậc, nên ghi được thường xuyên. Deploy cũng chỉ còn phải chờ phần chưa ghi, dưới một giây ở p99.

## Kết quả
95% thay đổi được lưu trong khoảng 600 ms, với hơn 2,2 tỉ thay đổi mỗi ngày.

## Cái giá
Gom nhiều thay đổi vào một dòng làm một dòng có thể chồng lên bản ghi cả file. Áp lại vẫn đúng chỉ vì luật "người sau thắng".

## Bài học cho SWE
- Khi giữ state trong RAM thì ghi phần thay đổi thường xuyên và bản đầy đủ thưa hơn (vì mỗi loại có chi phí tỉ lệ với một thứ khác nhau).
- Khi thêm đường khôi phục mới thì so nó với dữ liệu thật trước khi đọc từ nó (vì lỗi ở đây chỉ lộ ra lúc đã sập).

## Liên quan
- [[collaborative-editing]] · [[failover-va-replica]] · [[migration-khong-downtime]]
- [[figma-2019-multiplayer]] (hệ multiplayer gốc)
