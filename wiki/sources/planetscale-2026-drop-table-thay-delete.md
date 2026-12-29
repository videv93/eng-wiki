---
type: "source"
company: "PlanetScale"
year: 2026
year_note: "Năm theo queue; bài nhắc dữ liệu tháng 4/2026."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://planetscale.com/blog/the-only-scalable-delete"
tags: "PostgreSQL, DELETE, MVCC, Vacuum, Partitioning, TRUNCATE"
concepts: ["data-retention-va-xoa-du-lieu"]
fulltext: true
---
# Xoá nhiều dữ liệu trên Postgres: thiết kế để được DROP TABLE (PlanetScale, 2026)

**[[planetscale]] · 2026 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://planetscale.com/blog/the-only-scalable-delete)

> Theo PlanetScale, 2026 (nhà cung cấp Postgres).

## Bối cảnh
`DELETE` hàng loạt trên Postgres làm tăng việc cho database thay vì giảm.

## Vì sao DELETE đắt
- MVCC giữ dòng đã xoá thành **dead tuple** tới khi vacuum dọn; đĩa thường không được trả lại cho hệ điều hành.
- Index không được sửa ngay, nên query phải tự bỏ qua dòng chết.
- Mỗi dòng xoá vẫn là một lần ghi phải replicate, có thể làm writer khác chờ.
- Foreign key có `CASCADE` biến một lệnh nhỏ thành hàng gigabyte.

`DROP TABLE` và `TRUNCATE` bỏ cả file, không sinh dead tuple, gần như không phụ thuộc kích thước bảng.

## Thay đổi chính
Chọn cách theo tình huống:
- **Dọn định kỳ:** partition theo ngày, hết hạn thì drop partition.
- **Bảng đầy rác, phần giữ lại nhỏ:** trong một transaction, lấy lock trên bảng, chép phần cần giữ ra bảng tạm, `TRUNCATE`, chép lại. PlanetScale làm vậy khi một bug ghi hàng triệu dòng thừa; mất vài phút.
- **Không khoá được:** dùng trigger ghi song song sang bảng mới rồi đổi tên.
- **Phần giữ lại lớn hơn phần xoá:** `DELETE` từng lô, ví dụ 10.000 dòng, để vacuum theo kịp.

## Cái giá
`DROP` và `TRUNCATE` cần `AccessExclusiveLock`, chặn cả đọc. Partition phải được chọn từ lúc thiết kế schema.

## Bài học cho SWE
- Khi dữ liệu có hạn dùng thì partition theo hạn đó ngay từ đầu (vì drop partition rẻ hơn xoá từng dòng).
- Khi buộc phải `DELETE` nhiều thì chia lô (vì transaction dài giữ lock và làm vacuum tụt lại).

## Liên quan
- [[data-retention-va-xoa-du-lieu]]
- [[segment-2018-centrifuge]] (xoay vòng cả database rồi drop) · [[netflix-2024-timeseries-abstraction]]
