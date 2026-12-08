---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-01-03 (trong URL); phần việc của Facebook trên jemalloc bắt đầu từ 2009. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2011/01/03/core-infra/scalable-memory-allocation-using-jemalloc/"
tags: "jemalloc, Memory allocator, Fragmentation, Arena, Thread cache, Mutex contention, madvise, Heap profiling, mallctl, tcmalloc, glibc malloc"
concepts: ["doi-ngon-ngu-va-runtime", "observability-va-monitoring"]
fulltext: true
---
# Scalable memory allocation using jemalloc (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2011/01/03/core-infra/scalable-memory-allocation-using-jemalloc/)

> Số liệu là "theo Facebook", 2010–2011. Tác giả là người viết phần lớn jemalloc.

## Bối cảnh
- Server application của Facebook chạy trên máy 8+ core, 8+ GiB RAM, dùng POSIX thread để vắt hết CPU và RAM. Allocator phải đạt ba yêu cầu: nhanh; RAM dùng bám sát memory đang dùng thật (fragmentation làm RAM tăng 1 GiB/ngày thì app chừa ít headroom sẽ chết sau vài ngày); có heap profiling chạy được trên production.
- Năm 2009 không allocator nào đạt cả ba. jemalloc ổn định và ít fragmentation nhưng chưa đủ nhanh và khó quan sát.

## Thay đổi chính
- **Thiết kế lõi** (có từ trước): object nhỏ tách theo size class, dùng lại địa chỉ thấp trước để fragmentation thấp và đoán được; metadata dưới 2% memory; memory chia chunk 4 MiB để tìm metadata bằng phép tính trên pointer. Thread được gán arena theo round-robin, arena độc lập; mỗi thread có cache object nhỏ (và lớn tới 32 KiB) nên đa số lần cấp phát không cần lock.
- **Tốc độ (phần của Facebook):**
  - Viết lại thread cache: mỗi size class một danh sách LIFO, giới hạn cứng, GC tăng dần độc lập giữa các thread; cache chặt hơn còn giúp data locality.
  - Từ một mutex mỗi arena thành mutex theo từng size class nhỏ, và nhả mọi mutex trước khi gọi `madvise()`. Giữ mutex arena trong lúc `mmap()`/`munmap()`/`madvise()` làm mọi thread xếp hàng, nặng nhất trên Linux trước 2.6.27.
  - Số dirty page tối đa tỉ lệ với tổng memory; tách trang sạch và dirty để ưu tiên dùng lại trang dirty, giảm lượng purge. Đổi lại virtual memory tăng một chút.
  - Red-black tree mới nhanh hơn khoảng 30% khi chèn/xoá, cùng overhead hai pointer mỗi node.
- **Quan sát:** `malloc_stats_print()` gọi lặp được; API `mallctl*()` kiểu `sysctl()` đọc từng chỉ số và điều khiển (flush thread cache, ép purge). Thêm heap profiling tương thích tcmalloc để dùng lại công cụ xử lý của nó.
- **Thử nghiệm:** map file thay cho `mmap()` ẩn danh để dataset scale theo SSD; API `*allocm()` cho mọi kết hợp alignment/zeroing/realloc tại chỗ.

## Vì sao
- Có app mà chỉ jemalloc giữ được memory, nhưng chỉ tcmalloc có công cụ hiểu memory; thêm heap profiling vào jemalloc giải được cả hai.
- Benchmark một giờ trên sáu máy 8 core chạy HipHop, mỗi máy một allocator: jemalloc nhanh nhất, tcmalloc kém khoảng 4,5%; glibc cùng gốc ptmalloc nên tương tự ptmalloc3. Theo Facebook, càng nhiều CPU khoảng cách càng lớn.
- Cái giá theo bài: thread cache to hơn có thể nhanh hơn với một số app nhưng tăng fragmentation, nên bị giới hạn. Điểm yếu còn lại: thread pool khởi tạo xong rồi chạy single-threaded để lại nhiều arena dùng kém.

## Bài học cho SWE
- Khi profile thấy thread xếp hàng trong allocator, kiểm xem có mutex nào bị giữ qua system call (`madvise`, `mmap`) không, vì một system call chậm sẽ bắt mọi thread chờ theo.
- Khi chọn allocator cho server chạy lâu, đo fragmentation và khả năng heap profiling trên production cùng với tốc độ, vì RAM tăng dần mỗi ngày làm app chết sau vài ngày dù benchmark nhanh.

## Liên quan
- [[doi-ngon-ngu-va-runtime]] · [[observability-va-monitoring]]
- [[meta-2009-real-world-benchmarking]]
