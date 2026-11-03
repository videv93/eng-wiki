---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-03-05 (trong URL); McDipper chạy production gần một năm trước đó. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2013/03/05/web/mcdipper-a-key-value-cache-for-flash-storage/"
tags: "McDipper, Memcache protocol, Flash cache, Delete hold-off, Read-modify-write, Cache invalidation, Photo CDN, Haystack, Write amplification"
concepts: ["cache-va-invalidation", "chi-phi-ha-tang"]
fulltext: true
---
# McDipper: A key-value cache for Flash storage (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/03/05/web/mcdipper-a-key-value-cache-for-flash-storage/)

> Số liệu là "theo Facebook", năm 2013. Cache RAM gốc: [[meta-2008-scaling-memcached]]; storage ảnh phía sau: [[meta-2009-haystack-luu-tru-anh]].

## Bối cảnh
- Một số pool memcache có working set rất lớn nhưng request rate thấp; giữ trong RAM thì đắt. Flash cho tới 20 lần dung lượng mỗi server, vẫn chịu hàng chục nghìn thao tác mỗi giây.

## Thay đổi chính
- **McDipper là cache server trên flash, nói protocol memcache**, để thay thẳng memcached. Mọi cấu trúc có checksum; tùy workload chọn FIFO hay LRU, bật bloom filter, compression, encryption, arena theo nhóm key.
- **Giữ đúng ngữ nghĩa invalidation của memcache, không chỉ get/set/delete:** set giá trị mới để invalidate hỏng khi hai set đến sát nhau (bản cũ có thể tới sau), nên Facebook invalidate bằng delete và để reader refill. Delete vẫn còn race với một set cũ đến muộn, nên có delete hold-off: delete kèm thời hạn, trong thời hạn đó không set được key.
- Kiểm hold-off rồi mới ghi mà làm bằng get rồi set thì vẫn race, nên McDipper thêm thao tác read-modify-write nhận một hàm map giá trị cũ sang mới; increment, append và các thao tác atomic khác dựng trên nó.
- **Ảnh:** hai tầng McDipper giữa CDN và Haystack. Load balancer HTTP ở PoP đổi request thành request memcache; miss thì tới McDipper ở photo origin, rồi tới Haystack. Ảnh nằm trên flash, metadata bucket ghim trong memory: đọc một ảnh là một lần đọc flash, ghi được gom thành bulk tuần tự để giảm write amplification.

## Vì sao
- Ở pool lớn, tải thấp, số server giảm tới 90% mà hơn 90% get vẫn dưới 1 ms. Cache CDN phục vụ hơn 150 Gb/s với số server tương đối nhỏ.
- Protocol memcache cho phép prototype nhanh bằng nginx + srcache và dùng lại client sẵn có. Cái giá theo bài: mỗi ứng dụng mới cần nghiên cứu workload và benchmark cấu hình.

## Bài học cho SWE
- Khi thay một cache bằng bản mới cùng protocol thì phải giữ cả ngữ nghĩa invalidation (delete hold-off, thao tác atomic), vì client đã dựa vào chúng để tránh race giữa set cũ và delete.

## Liên quan
- [[cache-va-invalidation]] · [[chi-phi-ha-tang]]
- [[meta-2013-flashcache]] · [[meta-2022-cache-made-consistent]]
