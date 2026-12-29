---
type: "source"
company: "PlanetScale"
year: 2024
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://planetscale.com/blog/faster-backups-with-sharding"
tags: "Vitess, VTBackup, Sharding, S3"
concepts: ["backup-va-restore", "sharding-va-tach-database"]
fulltext: true
---
# Backup 20 TB trong 1 giờ 39 phút nhờ chia shard (PlanetScale, 2024)

**[[planetscale]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://planetscale.com/blog/faster-backups-with-sharding)

> Bài của nhà cung cấp; số đo lấy từ database production chạy trên PlanetScale.

## Bối cảnh
PlanetScale chạy MySQL sau Vitess, mặc định một primary và hai replica, backup mỗi 12 giờ. Database càng to thì một lần backup càng dễ dài hơn khoảng cách giữa hai lần.

## Thay đổi chính
Mỗi shard tự backup, không đụng tới node đang phục vụ:
1. Hệ quản lý dựng một máy riêng chạy VTBackup.
2. Máy này restore bản backup gần nhất từ object storage.
3. Nó bật MySQL trên dữ liệu đó và xin primary phần thay đổi từ lần trước.
4. Đuổi kịp mốc đã chọn thì dừng, rồi tải lên một bản full mới.

Các shard chạy song song, nên thời gian phụ thuộc vào cỡ một shard.

Bước 3 lấy từ primary thay vì replica: dữ liệu mới nhất, đổi lại primary chịu thêm tải. Họ chấp nhận vì phần cần chép chỉ là thay đổi của 12–24 giờ.

## Kết quả
| Database | Shard | Thời gian | Throughput tổng | Mỗi shard |
|---|---|---|---|---|
| 161 GB | 1 | khoảng 31 phút | 176 MB/s | 176 MB/s |
| 20 TB | 32 | 1 giờ 39 phút | 6,7 GB/s | 210 MB/s |
| lớn hơn một bậc | 256 | 3 giờ 37 phút | 35 GB/s | 137 MB/s |

Không chia shard, bản 20 TB ước tính mất 63 giờ. Từng shard không nhanh hơn; chỉ có nhiều shard hơn. Restore cũng hưởng lợi y như vậy.

## Backup còn để làm gì
Mất primary thì có replica. Backup vẫn cần để dựng replica mới mà không bắt primary chép lại từ đầu, và để cứu dữ liệu bị xoá nhầm. Bài kể một khách hàng đã lấy lại được dữ liệu theo cách này.

## Cái giá
Mỗi chu kỳ phải tải về rồi tải lên trọn dữ liệu và thuê máy tạm. Số throughput là ước lượng, không tính nén hay throttle.

## Bài học cho SWE
- Khi thời gian backup gần bằng chu kỳ backup thì chia nhỏ đơn vị backup (vì các lần chồng nhau tranh chính tài nguyên đang thiếu).
- Khi tạo backup mới từ backup cũ thì được luôn một lần thử restore (vì bản cũ hỏng thì chu kỳ này dừng lại).

## Liên quan
- [[backup-va-restore]] · [[sharding-va-tach-database]]
- [[planetscale-2026-backup-song-song-postgres]] (cùng cách, cho Postgres)
