---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-07-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2019/07/09/video-engineering/oil-vcache/"
tags: "OIL, VCache, Storage abstraction, DAG, Race node, Write-through, Write-back, Fate sharing, Distributed virtual memory, Live video"
concepts: ["tach-compute-va-storage", "cache-va-invalidation"]
fulltext: true
---
# OIL và VCache: abstraction cho file trên nhiều hệ thống storage (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/07/09/video-engineering/oil-vcache/)

> Theo Facebook, 2019.

## Bối cảnh
- Trong hệ thống phân tán, `open()`, `write()`, `read()` liên quan nhiều process trên nhiều host, và mỗi host hoặc network có thể lỗi riêng. Theo bài, một ứng dụng ghi tới ba host mà chỉ một ghi thành công thì I/O trả "success" hay chờ cả ba tuỳ yêu cầu: video call chấp nhận mất consistency để có latency và jitter thấp, còn giao dịch mua hàng thì ngược lại.

## Thay đổi chính
Facebook tạo OIL (output-input language), một namespace và abstraction thống nhất cho file trên nhiều storage, cấu hình thay vì viết code:
1. OIL lưu một DAG mô tả I/O flow của mỗi file; developer sửa DAG theo từng file hoặc từng I/O. Đổi storage không đổi tên file, vì virtual filesystem di chuyển cùng file.
2. Node trong DAG là storage module (filesystem cục bộ, cache) kèm transform (nén, mã hoá, chunking). Race node điều khiển luồng: số child cần "satisfied", mức đồng thời, delay giữa các lần khởi động; dùng để mô tả replication và quorum.
3. `read()` vượt quá end-of-file không báo lỗi mà chờ tới khi có ít nhất một byte hoặc timeout, nên đọc một dải offset tương đương subscribe, không cần polling. Sau khi chạy thực tế, OIL thêm khả năng đánh dấu file bất biến vĩnh viễn để `read()` quá end-of-file trả lỗi ngay.
4. VCache là distributed virtual memory dùng OIL làm backing store và được OIL truy cập, hỗ trợ write-through, write-around và các kiểu write-back. Một VCache có thể dùng VCache khác làm backing store.
5. Metadata có DAG riêng (key:atomic-value, chạy trước data DAG), mutual exclusion nằm ở đây; metadata DAG rất khó đổi mà không mất consistency guarantee.

## Vì sao
- Với write bất đồng bộ qua cache, failure domain của cache khác của host ghi. OIL+VCache cho chọn cache cục bộ cùng fate với host ghi, hoặc host xa để bền hơn và chia tải.
- Kết quả theo bài: hỗ trợ tính năng mới cho hệ thống live video viewer, tăng reliability, giảm latency giao video và giảm chi phí tính toán cho storage.

## Bài học cho SWE
- Khi mỗi ứng dụng cần đánh đổi consistency và latency khác nhau trên storage dùng chung thì cho cấu hình đường I/O theo từng file thay vì cố định trong code (vì đúng đánh đổi phụ thuộc ứng dụng, như video call khác giao dịch mua hàng).

## Liên quan
- [[tach-compute-va-storage]] · [[cache-va-invalidation]]
