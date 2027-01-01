---
type: "source"
company: "Quantcast"
year: 2016
year_note: "Trang không ghi ngày; năm suy từ buổi nói chuyện re:Invent 2016 được nhắc trong bài."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.quantcast.com/blog/quantcast-file-system-on-amazon-s3/"
tags: "QFS, Amazon S3, EMRFS, Metadata server, Reed-Solomon"
concepts: ["object-storage-va-file-system", "tach-compute-va-storage"]
fulltext: true
---
# Giữ metaserver của mình, để S3 lo phần byte (Quantcast, 2016)

**[[quantcast]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.quantcast.com/blog/quantcast-file-system-on-amazon-s3/)

> Benchmark do Quantcast tự chạy trên sản phẩm open source của họ, so với EMRFS cấu hình mặc định.

## Bối cảnh
QFS là file system phân tán của Quantcast, viết bằng C++ và thay được HDFS cho MapReduce. Nhiều công ty muốn để dữ liệu trên S3 vì rẻ và co giãn, nhưng S3 là object store, không phải file system.

Các layer có sẵn mỗi cái thiếu một thứ:
- **Cắt file thành block trên S3:** đổi tên được, không giới hạn cỡ file, nhưng công cụ S3 khác không đọc nổi.
- **Mỗi file là một object** (S3n, S3a): đọc được bằng công cụ khác, nhưng không có rename nguyên tử và bị giới hạn cỡ file.
- **EMRFS:** thuộc loại thứ hai, chỉ có trong Amazon EMR.

## Thay đổi chính
QFS 1.2 đi theo hướng cắt block, và giữ metaserver riêng để có cây thư mục, quyền kiểu Unix, rename nguyên tử.

Một lần đọc:
1. Client hỏi access proxy ngay trên máy mình. Đây là chunkserver cũ đổi vai.
2. Proxy lấy credential AWS từ metaserver.
3. Proxy đọc block từ S3, giữ trong RAM rồi trả cho client.

Trên đĩa riêng, QFS dùng Reed-Solomon và client phải đọc từ sáu server. Trên S3 thì tắt đi, vì S3 đã tự lo độ bền.

## Kết quả
- **Ghi 100 GB:** nhanh hơn EMRFS trung bình 4%.
- **Đọc 100 GB:** nhanh hơn 20%, và đều hơn: độ lệch chuẩn bằng 0,06 lần trung bình, so với 0,5.
- **Thao tác metadata** (client Java, 512 client): mkdir gấp 14 lần, stat gấp 4, readdir gấp 3, rmdir gấp 4.

Phần chênh lớn nằm ở metadata, vì EMRFS phải hỏi S3 cho từng thao tác còn QFS hỏi server của mình.

## Cái giá
Phải nuôi một metaserver riêng; trong phép thử nó chiếm một máy r3.8xlarge, trong khi EMRFS không cần. Bài không nêu cách xử lý khi metaserver hỏng.

## Bài học cho SWE
- Khi đặt file system lên object store thì quyết trước metadata nằm ở đâu (vì rename và liệt kê là chỗ object store yếu nhất).
- Khi storage bên dưới đã tự bền thì tắt lớp dự phòng của mình (vì trả tiền hai lần cho cùng một bảo đảm).

## Liên quan
- [[object-storage-va-file-system]] · [[tach-compute-va-storage]]
- [[netflix-2019-mezzfs]] · [[box-2018-snitch-s3-consistency]] (S3 khi list còn chưa nhất quán)
