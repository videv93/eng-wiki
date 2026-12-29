---
type: "source"
company: "Meta"
year: 2009
year_note: "Ngày đăng 2009-04-30 (trong URL). Bài ngoài sheet; tác giả là kỹ sư hạ tầng của Facebook (Vajgel, Beaver, Sobel)."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2009/04/30/core-infra/needle-in-a-haystack-efficient-storage-of-billions-of-photos/"
tags: "Haystack, Needle, Photo storage, NFS metadata, Append-only log, In-memory index, Compaction, RAID-6, CDN"
concepts: ["chon-database-theo-workload", "object-storage-va-file-system"]
fulltext: true
---
# Needle in a haystack: efficient storage of billions of photos (2009)

**[[meta]] · 2009 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2009/04/30/core-infra/needle-in-a-haystack-efficient-storage-of-billions-of-photos/)

> Số liệu 2009 và nhận định ghi "theo Facebook".

## Bối cảnh
- Quy mô theo bài: hơn **15 tỉ ảnh**, mỗi ảnh lưu 4 kích thước (60 tỉ file, 1,5 PB), thêm 220 triệu ảnh mỗi tuần (25 TB), đỉnh **550.000 ảnh/giây**.
- Hạ tầng cũ: upload tier, photo serving tier và NFS storage tier trên thiết bị thương mại, mỗi ảnh một file. Metadata (thư mục, inode) vượt xa khả năng cache của NFS, nên mỗi lần đọc hay ghi tốn nhiều I/O; vì vậy Facebook dựa nặng vào CDN. Cache file handle chỉ giảm bớt phần nào.

## Thay đổi chính
- **Gộp serving và storage làm một tier**, đặt HTTP server trước một object store tên Haystack. Mục tiêu: mỗi lần đọc chỉ đọc dữ liệu ảnh, không đọc metadata của filesystem.
- **Needle trong log append-only:** nhiều trăm nghìn ảnh nằm trong một file lớn, kèm file index nhỏ (dưới 1% kích thước, có thể dựng lại từ file chính). Ghi là append synchronous, index ghi bất đồng bộ; crash thì cắt phần needle dở và bổ sung index. Sửa ảnh là ghi needle mới cùng key, offset lớn nhất thắng; xoá chỉ đặt cờ, dọn bằng compaction online.
- **Photo Store giữ index trong RAM:** chỉ giữ metadata tối thiểu để định vị ảnh, nên một lần đọc là một lần I/O. Mỗi ảnh có key 64 bit chung cho 4 kích thước, phân biệt bằng alternate key.
- **Phần cứng rẻ:** storage blade thương mại, khoảng 10 TB mỗi blade theo RAID-6; cache NVRAM của RAID controller dành hết cho ghi (vì đọc phần lớn ngẫu nhiên), tắt cache của đĩa để an toàn khi mất điện.

## Vì sao
- Theo bài, bottleneck của NFS là metadata, không phải bandwidth dữ liệu; gộp file thì metadata nhỏ đủ để nằm trong RAM. Với đọc ngẫu nhiên và ghi hiếm, RAID-6 rẻ vẫn đủ.

## Bài học cho SWE
- Khi số object quá lớn so với cache của filesystem, đo số I/O mỗi request và đẩy metadata vào bộ nhớ của ứng dụng.
- Log append-only cộng index dựng lại được là mẫu đơn giản, dễ phục hồi sau crash.

## Liên quan
- [[chon-database-theo-workload]]
- [[object-storage-va-file-system]]

