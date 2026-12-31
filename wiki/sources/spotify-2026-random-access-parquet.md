---
type: "source"
company: "Spotify"
year: 2026
year_note: "Tháng 7/2026 theo đường dẫn của bài."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.atspotify.com/2026/7/indexing-the-data-lake-for-online-point-queries"
tags: "Parquet, External index, GCS, ZSTD, Point query"
concepts: ["cdc-va-lakehouse", "key-value-store", "object-storage-va-file-system"]
fulltext: true
---
# Đọc dữ liệu của một người thẳng từ data lake, không cần chép sang key-value store (Spotify, 2026)

**[[spotify]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.atspotify.com/2026/7/indexing-the-data-lake-for-online-point-queries)

> Theo Spotify, 2026; bài mô tả thiết kế, không có benchmark.

## Bối cảnh
Spotify có hàng petabyte trong Bigtable cho online, nhưng **hàng exabyte** nằm trong lake trên GCS. AI agent trả lời "hè năm ngoái tôi nghe gì" cần đúng phần nằm trong lake.

GCS trả lời trong 30–100 ms mỗi request, đủ nhanh. Chậm là query engine: Trino hay BigQuery mất vài giây chỉ để lập kế hoạch cho một dòng.

## Vì sao tìm một người lại lâu
Ví dụ của bài: 90 ngày, mỗi ngày 1.000 file, là 90.000 file. Chia theo key còn 90; bloom filter còn khoảng 12.

Nhưng trong mỗi file vẫn phải đọc theo chuỗi: footer, cột key, rồi mới tới page chứa giá trị. **Bước sau phải chờ kết quả bước trước**, mỗi bước một vòng tới cloud storage.

## Thay đổi chính
Random Access Parquet thay cả chuỗi bằng một lần tra:

1. Job tạo index quét file có sẵn, ghi mỗi key nằm ở file nào, dòng nào.
2. Reader tra key trong index.
3. Metadata đã cache đổi số dòng thành vị trí byte.
4. Reader gửi song song các lệnh đọc đúng đoạn đó.

Bloom filter chỉ nói "có thể có"; index này nói chính xác. Cỡ index khoảng một phần nghìn dữ liệu, và dữ liệu mới chỉ thêm mảnh index mới.

## Sắp file cho dễ đọc
File không chuẩn bị trước thì có khi đọc page 4 MB để lấy 100 byte. Nếu được chỉnh lúc ghi:

| Cách | Được | Mất |
|---|---|---|
| Sắp theo key | Ít file, ít page cho mỗi người | Không |
| Mỗi key một page | Đọc về là dùng hết | Index trong file lớn hơn |
| Gộp các cột thành một blob | Một lần đọc mỗi file | Analytics không lọc riêng từng cột |
| Xen các cột theo key | Một lần đọc, file vẫn hợp lệ | Quét một cột phải đọc cả cột khác |
| Đưa giá trị nhỏ vào index | Không cần đọc file | Index lớn hơn |

Theo Spotify, **giảm số lần đọc** lợi nhất.

## Cái giá
Nhiều cách sắp làm analytics phải đọc thêm, như bảng trên. Mỗi lần đọc vẫn chịu latency của cloud storage, trừ khi giá trị nằm sẵn trong index.

## Bài học cho SWE
- Khi chậm vì đọc theo chuỗi thì tính trước vị trí cuối (vì các lần đọc còn lại chạy song song được).
- Khi định chép dữ liệu cũ sang key-value store thì thử index trên file sẵn có (vì dữ liệu ít người hỏi không đáng một bản thứ hai).

## Liên quan
- [[cdc-va-lakehouse]] · [[key-value-store]] · [[object-storage-va-file-system]]
- [[uber-2023-parquet-copy-on-write]] · [[duckdb-2026-ben-trong-bang-iceberg]]
