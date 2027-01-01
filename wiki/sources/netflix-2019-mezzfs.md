---
type: "source"
company: "Netflix"
year: 2019
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://netflixtechblog.com/mezzfs-mounting-object-storage-in-netflixs-media-processing-platform-cda01c446ba"
tags: "MezzFS, FUSE, S3, Adaptive buffering, Replay testing"
concepts: ["object-storage-va-file-system", "batching-va-round-trip", "cache-va-invalidation"]
fulltext: true
---
# MezzFS: đọc file hàng trăm GB trên S3 mà chỉ tải phần cần (Netflix, 2019)

**[[netflix]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://netflixtechblog.com/mezzfs-mounting-object-storage-in-netflixs-media-processing-platform-cda01c446ba)

> Số liệu là theo Netflix; so sánh tốc độ là phép thử nhanh, lấy lần nhanh nhất trong 10 lần.

## Bối cảnh
Netflix encode một bộ phim bằng cách chia cảnh cho nhiều worker. Tất cả đọc chung một file gốc, thường vài trăm GB, đã được cắt mảnh, mã hoá và đặt trên S3. Công cụ như FFmpeg chỉ biết đọc file cục bộ, còn tải cả file về cho mỗi worker thì phí.

MezzFS dùng FUSE để object trên S3 hiện ra như file thường. Mỗi tuần nó mount khoảng 100 triệu lần và stream khoảng 25 petabyte.

## Vấn đề của buffer cố định
Kernel cắt một lần đọc 1 GB thành 16.384 lần đọc 64 KB. Gọi S3 cho từng mẩu thì quá đắt, nên MezzFS đọc trước một đoạn lớn hơn. Nhưng ứng dụng nhảy cóc trong file thì phần đọc trước bị bỏ đi. Bắt người dùng khai báo cỡ buffer cũng không ổn: họ thường không biết công cụ bên thứ ba đọc kiểu gì.

## Adaptive buffering
1. MezzFS nhớ một sliding window các lần đọc gần nhất và gom những lần đọc liền nhau thành đoạn.
2. Đoạn chỉ dài bằng một lần đọc nghĩa là đọc thưa: buffer đặt bằng cỡ một lần đọc.
3. Đoạn dài nghĩa là đọc liền: buffer đặt ở mức tối đa, chia cho số đoạn, vì có thể nhiều thread cùng đọc ở các chỗ khác nhau và RAM có hạn.
4. Buffer lớn được chia ra nhiều request S3 song song, do một connection có trần throughput.

Với đọc tuần tự 1 GB, throughput từ khoảng 0,5 lên 1,1 Gbps so với buffer cố định 8 MB.

## Replay
Mỗi lần mount có thể ghi lại mọi lệnh đọc, buffer và cache vào một file. Từ đó Netflix:
- vẽ ra kiểu đọc, nhờ vậy mới thấy kiểu đọc thưa;
- chạy lại một mount để tìm lỗi;
- chạy lại hàng trăm mount thật trong build, chậm hơn ngưỡng là build hỏng.

Dữ liệu ở region khác được cache lại trong region của worker, nên phí chuyển chỉ trả một lần.

## Cái giá
Bài không nêu chi phí của FUSE layer; lúc đó MezzFS chưa hỗ trợ ghi.

## Bài học cho SWE
- Khi nhiều loại ứng dụng dùng chung một read layer thì để layer đó tự nhận ra kiểu đọc (vì người dùng không biết để khai báo).
- Khi làm hạ tầng I/O thì ghi lại thao tác thật để chạy lại (vì test hồi quy khi đó giống production).

## Liên quan
- [[object-storage-va-file-system]] · [[batching-va-round-trip]] · [[cache-va-invalidation]]
- [[quantcast-2016-qfs-tren-s3]] (cách khác để S3 trông như file system)
