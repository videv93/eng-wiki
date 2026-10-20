---
type: "source"
company: "Go"
year: 2025
year_note: "Ngày đăng 6/3/2025 hiện trên trang; tính năng có từ Go 1.24."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://go.dev/blog/cleanups-and-weak"
tags: "Garbage collector, runtime.AddCleanup, finalizer, object resurrection, weak.Pointer, unique package, canonicalization cache, sync.Map, mmap, ephemeron"
concepts: ["cache-va-invalidation"]
fulltext: true
---
# From unique to cleanups and weak: new low-level tools for efficiency

**[[go]] · 2025 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://go.dev/blog/cleanups-and-weak)

> Bài về tính năng runtime của ngôn ngữ, không về một hệ production. Ingest vì bài giải thích một cách dọn mục cache theo khả năng truy cập của object.

## Bối cảnh
- Go 1.24 thêm `runtime.AddCleanup` (hàm chạy khi object không còn truy cập được) và `weak.Pointer` (con trỏ không giữ object sống), đủ để tự dựng lại gói `unique` ra đời năm trước.
- **Vấn đề của finalizer cũ (`SetFinalizer`):** finalizer nhận chính object nên "hồi sinh" nó; object nằm trong vòng tham chiếu (kể cả trỏ vào chính nó) thì không bao giờ được thu, và bộ nhớ cần ít nhất hai chu kỳ GC mới được trả.

## Thay đổi chính
- **Cleanup nhận một đối số khác object** (ví dụ vùng nhớ mmap của một file, chứ không phải struct bọc nó), nên object được thu ngay cả khi có vòng tham chiếu và bộ nhớ được trả sớm. Một object có thể gắn nhiều cleanup độc lập.
- **Weak pointer làm cache tự dọn:** ví dụ nhiều goroutine cùng mmap một file; giữ map tên file → weak pointer, kèm một cleanup xoá mục khỏi map khi object chết. Weak pointer so sánh được và giữ danh tính ổn định cả sau khi object đã mất, nên cleanup dùng `CompareAndDelete` không xoá nhầm mục mới do goroutine khác vừa cài. Đọc thấy weak pointer trả `nil` thì xoá sớm. Mẫu này viết được thành `Cache[K, V]` generic.
- **Bẫy:** object không được truy cập được từ chính hàm cleanup hay đối số của nó (không thì cleanup không bao giờ chạy); khi weak pointer là key, value không được trỏ ngược tới object (hướng giải quyết tương lai: ephemeron). Đội Go khuyên phần lớn code chỉ nên hưởng lợi gián tiếp qua thư viện.

## Vì sao
- Theo đội Go, cache theo khoá mà không biết lúc nào an toàn để xoá mục sẽ phình mãi; để GC báo khi không còn ai dùng là cách đúng lúc nhất.

## Bài học cho SWE
- Mục cache có thể "hết hạn" theo việc còn ai tham chiếu hay không, không chỉ theo TTL hay dung lượng.
- Khi xoá mục từ callback bất đồng bộ, so sánh và xoá (compare-and-delete) theo danh tính để không xoá phải mục mới.

## Liên quan
- [[go-2023-structured-logging-slog]] · [[go-2025-testing-synctest]] · [[meta-2022-cache-made-consistent]]
- [[cache-va-invalidation]]
