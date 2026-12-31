---
type: "source"
company: "Dropbox"
year: 2016
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://dropbox.tech/infrastructure/inside-the-magic-pocket"
tags: "Magic Pocket, Block storage, Erasure coding, Replication, Repair"
concepts: ["object-storage-va-file-system", "failover-va-replica"]
fulltext: true
---
# Bên trong Magic Pocket: block không bao giờ đổi, và một Master giữ phần khó (Dropbox, 2016)

**[[dropbox]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://dropbox.tech/infrastructure/inside-the-magic-pocket)

> Số liệu là theo Dropbox.

## Bối cảnh
Magic Pocket giữ nội dung file của Dropbox. Nó phải lớn từ vài chục petabyte lên nhiều exabyte trong khoảng 6 tháng, trên đĩa quay, mà mọi block vẫn đọc được nhanh. Đội làm phần lớn hệ này chưa tới sáu người, nên mục tiêu số một là đơn giản.

## Mô hình dữ liệu
- **Block:** tối đa 4 MB, đã nén và mã hoá, tên là SHA-256 của nó, ghi xong không đổi. Việc sửa file nằm ở một hệ khác phía trên.
- **Bucket:** gom block thành 1 GB, vì 4 MB quá nhỏ để dời từng cái khi thay đĩa.
- **Volume:** một hay nhiều bucket đặt trên một nhóm máy. Lúc mới thì replicate nguyên bản, sau đó gộp lại và chuyển sang erasure coding.

Mỗi block nằm ở ít nhất hai zone độc lập. Index từ hash sang bucket là một cluster MySQL chia shard, không phải distributed hash table.

## Đường đi của một lần ghi
1. Frontend tra index xem block đã có chưa.
2. Nó chọn một volume còn mở, theo tải của từng cell và lượng traffic giữa các cluster.
3. Mọi máy giữ volume đó phải fsync xong.
4. Frontend ghi index rồi mới trả lời client. Có máy lỗi thì retry với volume khác.

Dropbox biết quorum write có thể cho tail latency thấp hơn, nhưng chọn ghi đủ và retry vì dễ hiểu hơn. Erasure coding được xếp sao cho mỗi block vẫn đọc trọn từ một đĩa; chỉ khi đĩa đó mất mới phải dựng lại.

## Khi một đĩa chết
1. Master chờ 15 phút: đủ để node restart, chưa quá lâu để mất an toàn.
2. Nó đóng mọi volume trên đĩa đó, nên không còn ghi mới chen vào.
3. Nó lập kế hoạch chép, trải đều cho hàng trăm đĩa nguồn và đích.
4. Chép xong, nó tăng **generation number** rồi mới cập nhật bảng vị trí. Đây là điểm commit.

Generation number chặn máy cũ sống lại nhận nhầm việc. Production từng có một frontend của database đứng hình một tiếng rồi gửi tiếp request cũ, trong lúc Master đã đổi và phát lệnh sửa khác.

## Cái giá
Ghi phải đợi đủ mọi máy của volume, nên có thêm retry. Lúc tăng trưởng, router giữa các cluster từng bão hoà, buộc họ đổi cả cách đặt dữ liệu lẫn kiến trúc network.

## Bài học cho SWE
- Khi dữ liệu bất biến được thì đẩy phần sửa đổi lên layer trên (vì mọi protocol bên dưới đơn giản hẳn).
- Khi dời dữ liệu giữa các máy thì đóng nó lại trước và gắn số thế hệ (vì máy tưởng đã chết có thể quay lại).

## Liên quan
- [[object-storage-va-file-system]] · [[failover-va-replica]]
- [[dropbox-2016-magic-pocket]] (vì sao rời S3) · [[dropbox-2019-magic-pocket-cold-storage]] · [[dropbox-2026-compaction-magic-pocket]]
