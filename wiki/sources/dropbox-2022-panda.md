---
type: "source"
company: "Dropbox"
year: 2022
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://dropbox.tech/infrastructure/panda-metadata-stack-petabyte-scale-transactional-key-value-store"
tags: "Panda, Edgestore, MVCC, Two-phase commit, Range transfer, Simulation testing"
concepts: ["key-value-store", "sharding-va-tach-database", "giao-dich-phan-tan", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Panda: một key-value store có transaction chen giữa Edgestore và MySQL (Dropbox, 2022)

**[[dropbox]] · 2022 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://dropbox.tech/infrastructure/panda-metadata-stack-petabyte-scale-transactional-key-value-store)

> Nhận định về FoundationDB, Vitess và CockroachDB là của Dropbox, ở thời điểm họ đánh giá (khoảng 2019–2020).

## Bối cảnh
Metadata của Dropbox nằm trên MySQL tự chia shard: hàng nghìn server, nhiều petabyte, hàng chục triệu query mỗi giây. Edgestore chia đều đến mức các đĩa đầy gần như cùng lúc, và cách duy nhất là **tách đôi mọi máy**. Tới 2019, lần tách kế tiếp quá đắt. Tệ hơn, một shard có thể lớn hơn một máy mà không có cách chia.

## Vì sao không dùng hệ có sẵn
| Hệ | Chỗ vướng, theo Dropbox |
|---|---|
| FoundationDB | Được thử tới khoảng 500 process một luồng, trong khi mỗi cluster của họ hơn 10.000 core; một node transaction chết là mất toàn bộ availability cho tới khi cấu hình lại |
| Vitess | Transaction chéo shard chưa có isolation; chấp nhận đọc cũ, còn Dropbox cần linearizable |
| CockroachDB | Quorum giữa hai region cách nhau 80 ms làm mọi lượt ghi chậm; chưa ai chạy ở cỡ này |

## Thay đổi chính
Panda là key-value store có thứ tự, chia key space thành range khoảng 100 GB.
1. Front end nhận request, tra registry xem range ở đâu.
2. Nó điều phối two-phase commit khi transaction chạm nhiều storage node.
3. Storage node giữ nhiều version mỗi key (MVCC) trên MySQL.
4. Một control plane riêng dời range giữa các node để cân tải.

**Dời range** là chìa khoá. Dữ liệu tăng 5% thì thêm 5% máy. Dời được cả sang node chạy MySQL version khác, nên nâng cấp có đường lùi; từ MySQL 8, bản thân MySQL không cho hạ version. Range hàng trăm GB chỉ ngừng phục vụ vài giây.

**API cố ý nghèo:** không join; đọc được phép trả về một phần; không có lock, chỉ có điều kiện kiểm lúc commit. Nguyên tắc của họ: query tệ làm sập database là lỗi của database.

## Kiểm thử
Workload giống production chạy nhiều giờ trong khi bơm lỗi, dời range và dọn version cũ. Bộ kiểm tra soi các bất biến. Cách này tìm ra hàng chục bug, cả bug của MySQL. Lên production vẫn kiểm mẫu traffic thật.

## Cái giá
- MVCC biến mọi thao tác, kể cả xoá, thành ghi thêm dòng. Chấp nhận được vì hơn 95% là đọc.
- Dọn version không kịp thì hot key thành một dải dày, scan rất chậm. Họ đã gặp thật.
- Cam kết thứ tự CDC mạnh hơn mức người dùng cần làm dự án chậm lại; chạy shadow traffic muộn nên tối ưu nhầm chỗ.

## Bài học cho SWE
- Khi shard gắn cứng với máy thì thêm một layer cho phép dời từng range (vì nếu không, mỗi lần hết chỗ là nhân đôi cả fleet).
- Khi thiết kế API cho kho dùng chung thì bắt đầu từ bảo đảm yếu nhất còn đủ dùng (vì siết thêm thì được, nới ra thì không).

## Liên quan
- [[key-value-store]] · [[sharding-va-tach-database]] · [[giao-dich-phan-tan]] · [[kiem-thu-do-tin-cay]]
- [[dropbox-2016-magic-pocket]] (kho nội dung file) · [[dropbox-2024-chrono-metadata-cache]]
