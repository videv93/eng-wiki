---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-10-09 (trong URL); Flashcache dùng từ 2010. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/10/09/core-infra/flashcache-at-facebook-from-2010-to-2013-and-beyond/"
tags: "Flashcache, Device mapper, MySQL, InnoDB, blktrace, Cache set associativity, LRU mid-point insertion, LRU-2Q, Write-behind cache, Dirty page eviction"
concepts: ["cache-va-invalidation", "chi-phi-ha-tang"]
fulltext: true
---
# Flashcache at Facebook: From 2010 to 2013 and beyond (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2013/10/09/core-infra/flashcache-at-facebook-from-2010-to-2013-and-beyond/)

> Số liệu là "theo Facebook", năm 2013. Flashcache nằm dưới MySQL, trong khi memcache và TAO là cache RAM phía trên ([[meta-2013-tao]]).

## Bối cảnh
- Năm 2010, disk SATA chậm, SAS cần nhiều disk, flash thì đắt mỗi GB. Chia database thành tier nóng và lạnh là khả thi vì truy cập theo phân bố Zipf (hot data được đọc gấp khoảng 10 lần trung bình), nhưng thêm độ phức tạp.
- Facebook xét thêm L2 cache vào InnoDB rồi chọn làm trong suốt với MySQL: Flashcache là một target device mapper của kernel Linux, flash đứng trước disk.
- Về sau InnoDB compression làm mỗi disk chứa nhiều dữ liệu logic hơn, cần nhiều IOPS hơn; một số server chạm trần IO. Team dùng blktrace lần từng request của database.

## Thay đổi chính
- **Rải hot data ra nhiều cache set:** storage được map tuyến tính theo đoạn 2 MB vào cache set 2 MB, nên table nóng dồn chung set còn set khác gần như rảnh. Bản 3.x giảm associativity phía disk xuống 256 KB, tăng phía flash lên 16 MB (4.096 page mỗi set) và dùng random hashing. Trước đó 50% cache gánh 80% thao tác disk; sau đó 50% gánh 50%.
- **LRU chèn ở giữa thay FIFO:** với set lớn, cách evict bắt đầu có tác dụng. Team mô phỏng bằng vài chục dòng Python trên trace blktrace. Block đọc lần đầu mà chèn ở đầu LRU thì block chỉ đọc một lần đẩy page hay đọc ra ngoài; cache mất tác dụng khi điểm chèn từ percentile 85 trở đi. Production đặt LRU-2Q ở percentile 75, mức thận trọng vì rebuild hay migrate instance làm workload đổi ngoài dự tính.
- **Evict dirty page theo tuổi chung với page đọc:** tỉ lệ dirty cố định mỗi set làm set này ghi liên tục, set khác giữ dirty page cả tuần, chiếm chỗ của read cache. Cách mới: cần lấy lại page thì xem entry cũ nhất; entry dirty thì evict nền và lấy page sạch kế tiếp.

## Vì sao
- Mapping tuyến tính gom table nóng vào ít set, nên phần cache còn lại bỏ phí; hashing và set lớn hơn trộn dữ liệu trong mỗi set. Chèn giữa LRU giữ page đọc nhiều khỏi bị block đọc một lần đẩy ra.
- Kết quả: hit rate trung bình từ 60% lên 80%, thao tác disk giảm gần một nửa; hệ bận nhất giảm 40% read I/O và 75% write I/O.
- Cái giá: SSD có giới hạn số lần ghi và mỗi cache miss là một lần ghi flash, nên flash quá nhỏ gây vấn đề; capacity planning phức tạp hơn.

## Bài học cho SWE
- Khi cache chia theo set ánh xạ tuyến tính thì đo phân bố tải trên từng set, vì hot data nằm gần nhau dồn vào vài set dù tổng dung lượng còn thừa.
- Khi chọn thuật toán evict thì chạy simulator trên trace thật trước khi code, vì điểm chèn tốt nhất phụ thuộc workload.

## Liên quan
- [[cache-va-invalidation]] · [[chi-phi-ha-tang]]
- [[meta-2013-mcdipper-flash-cache]] · [[meta-2016-myrocks]]
