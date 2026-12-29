---
type: "source"
company: "Uber"
year: 2024
year_note: "Bài đăng một tuần trước phần hai (11/4/2024)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/how-ledgerstore-supports-trillions-of-indexes/"
tags: "LedgerStore, Secondary index, 2PC, DynamoDB, Docstore, Hot partition"
concepts: ["giao-dich-phan-tan", "ledger-va-doi-soat-tien", "hot-partition-va-thundering-herd"]
fulltext: true
---
# LedgerStore: ba loại index cho sổ cái, mỗi loại trả một giá khác nhau (Uber, 2024)

**[[uber]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/us/en/blog/how-ledgerstore-supports-trillions-of-indexes/)

> Số liệu là theo Uber, 2024.

## Bối cảnh
LedgerStore là kho sổ cái bất biến của Uber. Hàng trăm tỉ bản ghi cần được tìm theo nhiều cách, thành hơn **2 nghìn tỉ index**, cỡ petabyte.

## Index strongly consistent
Dùng cho khoản giữ tiền trên thẻ: nếu đọc không thấy khoản giữ vừa tạo, khách có thể bị trừ tiền thêm lần nữa.

1. Ghi **index intent** trước. Hỏng thì cả lệnh insert hỏng.
2. Ghi bản ghi.
3. Commit intent ở nền, để không làm chậm người dùng.
4. Ai đọc gặp intent chưa chốt thì xem bản ghi có tồn tại không: có thì commit, không thì xoá.

Nhờ bước 4, intent dở dang luôn có cách chốt: bản ghi chính là bằng chứng.

## Index eventually consistent
Dùng cho trang lịch sử thanh toán, trễ vài giây không sao. Index được dựng ở nền bằng materialized view của Docstore, nên không kéo dài write path và không làm hỏng lệnh ghi.

## Index theo thời gian
Dùng để đưa sổ cũ sang kho rẻ. Thời gian của bản ghi luôn quanh hiện tại, nên chia theo thời gian thì mọi lệnh ghi dồn vào một partition.

- **Trên DynamoDB:** ghi vào bảng đệm chia theo hash, rồi định kỳ chép sang bảng chia theo khoảng 10 phút cho dễ đọc. Có lần bảng đệm không được tạo kịp, và lệnh ghi hỏng.
- **Trên Docstore:** một bảng, partition theo timestamp đầy đủ. Số shard cố định và dữ liệu đã sort, nên đọc là quét một đoạn trên mỗi shard rồi trộn lại. Số request đọc biết trước được. DynamoDB không làm vậy được vì số partition cứ tăng.

## Đổi index an toàn
Một state machine lo tạo bảng, backfill, kiểm tra, đổi sang index mới rồi bỏ index cũ. Bước kiểm tra so checksum không phụ thuộc thứ tự theo từng khoảng thời gian.

## Kết quả
Sau hơn 6 tháng chưa phát hiện bản ghi nào lệch. Bỏ DynamoDB tiết kiệm ước tính hơn 6 triệu USD mỗi năm.

## Cái giá
Index strongly consistent ghi chậm hơn, và availability thấp hơn vì một intent hỏng là cả lệnh hỏng. Uber chỉ dùng khi thật sự cần.

## Bài học cho SWE
- Khi thêm index thì hỏi từng use case có cần đọc ngay thứ vừa ghi không (vì strong consistency trả bằng latency và availability của mọi lệnh ghi).
- Khi thiết kế key theo thời gian thì xem database chia partition thế nào trước (vì cùng một bài toán ra hai thiết kế khác hẳn).

## Liên quan
- [[giao-dich-phan-tan]] · [[ledger-va-doi-soat-tien]] · [[hot-partition-va-thundering-herd]]
- [[uber-2024-dynamodb-sang-ledgerstore]] (phần hai: chuyển dữ liệu)
