---
type: "source"
company: "Uber"
year: 2021
year_note: "Trang không ghi ngày; năm lấy từ kết quả tìm kiếm về bài này."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.uber.com/us/en/blog/dynamodb-to-docstore-migration/"
tags: "DynamoDB, Docstore, LedgerStore, Shadow write, Data sealing"
concepts: ["key-value-store", "migration-khong-downtime", "ledger-va-doi-soat-tien"]
fulltext: true
---
# Đổi database dưới sổ cái: 250 tỉ bản ghi, chứng minh bằng checksum (Uber, 2021)

**[[uber]] · 2021 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/us/en/blog/dynamodb-to-docstore-migration/)

> Số liệu là theo Uber.

## Bối cảnh
LedgerStore là kho sổ cái bất biến của Uber, ra đời 2018, chạy trên DynamoDB. Sau gần hai năm, DynamoDB trở nên đắt, và nuôi thêm một loại database làm vận hành rời rạc. Uber chuyển nền sang Docstore của mình. Bản ghi chiếm 75% dung lượng và chi phí nên đi trước; index để giai đoạn sau.

Yêu cầu: khách hàng nội bộ không phải làm gì, không downtime, đọc luôn thấy thứ vừa ghi, và lúc nào cũng quay lại được.

## Thứ có sẵn giúp việc chứng minh
LedgerStore chia thời gian thành cửa sổ 30 phút. Hết giờ thì **seal**: lập danh sách bản ghi kèm checksum và ký. Checksum tính từ bảng và từ change stream, ở cả hai region; bốn con số khớp mới được đóng.

Docstore thiếu change stream, nên Uber viết thêm một framework đẩy thay đổi vào Kafka.

## Các bước
1. **Backfill** hơn 250 tỉ bản ghi, khoảng 300 TB, theo từng cửa sổ đã seal, đọc từ cold storage cho rẻ. Mỗi cửa sổ là một checkpoint, nên lỗi không phải làm lại từ đầu. Xong trong vài tuần.
2. **Shadow write:** ghi DynamoDB, rồi ghi Docstore bất đồng bộ. Lần ghi phụ bị hỏng được ghi nhận bằng two-phase commit, và một job định kỳ chép bù.
3. **Dual read và gộp:** đọc cả hai bên rồi trộn, để khe lệch nhỏ không lộ ra ngoài.
4. **Đổi vai** khi manifest hai bên khớp nhau. Phép so toàn bộ dữ liệu chạy trong một tuần.
5. **Rút dần:** bỏ đọc DynamoDB, vẫn ghi thêm khoảng một tuần, rồi mới tắt.

Vai chính phụ nằm trong cấu hình, và job chép bù chạy được theo cả hai chiều.

## Kết quả
Không incident, không bảng nào phải rollback, hơn 6 tháng chưa thấy lệch. Ước tính tiết kiệm 6 triệu USD mỗi năm.

## Cái giá
Trong lúc chuyển, mỗi lượt đọc chạm cả hai database. Phải tự viết change stream và job chép bù.

## Bài học cho SWE
- Khi dời dữ liệu lớn thì cắt theo đơn vị đã đóng và có checksum (vì vừa làm checkpoint vừa làm bằng chứng).
- Khi ghi phụ là bất đồng bộ thì ghi lại lần hỏng và có job chép bù (vì client đã nhận thành công rồi).

## Liên quan
- [[key-value-store]] · [[migration-khong-downtime]] · [[ledger-va-doi-soat-tien]]
- [[uber-2024-ledgerstore-index]] (giai đoạn hai: index) · [[uber-2024-dynamodb-sang-ledgerstore]] (cuộc dời khác, vào LedgerStore)
