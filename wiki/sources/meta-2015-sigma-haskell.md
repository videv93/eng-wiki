---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-06-26 (trong URL); dự án viết lại kéo dài khoảng hai năm theo bài. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2015/06/26/security/fighting-spam-with-haskell/"
tags: "Sigma, Haskell, Haxl, Rule engine, Implicit concurrency, Batching, Hot-swap code, GHC, Allocation limit, FFI, Stackage"
concepts: ["doi-ngon-ngu-va-runtime", "batching-va-round-trip"]
fulltext: true
---
# Fighting spam with Haskell (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2015/06/26/security/fighting-spam-with-haskell/)

> Số liệu là theo Facebook, 2015. Hệ chống spam giai đoạn trước: [[meta-2012-fighting-spam]].

## Bối cảnh
- Sigma là rule engine: mỗi tương tác trên Facebook (đăng status, bấm like, gửi tin) chạy một bộ policy để chặn spam, phishing, link malware trước khi hành động xảy ra. Policy được deploy liên tục: code trong repo luôn là code đang chạy, và chỉ code đúng kiểu mới được check in.
- Ngôn ngữ policy cũ FXL (tự làm, chạy bằng interpreter) thiếu user-defined type và module, và chậm; phần cần hiệu năng phải viết bằng C++ trong chính Sigma nên rollout lâu.

## Thay đổi chính
- **Thay FXL bằng Haskell** sau khoảng hai năm viết lại; Sigma mới phục vụ hơn 1 triệu request/giây. Tiêu chí chọn: purely functional và strongly typed (policy không ảnh hưởng nhau, không làm sập Sigma, test riêng được), tự batch và chạy song song data fetch, đẩy code lên production trong vài phút, hiệu năng, phát triển tương tác.
- **Haxl + Applicative do:** framework tự gom các data fetch tới service khác thành batch và chạy đồng thời; Facebook thêm Applicative do-notation vào GHC để compiler tự sắp lại câu lệnh khai thác concurrency.
- **Hot-swap code đã compile:** request ngắn nên request mới chạy code mới, request cũ chạy xong trên code cũ; GC của GHC phát hiện lúc code cũ không còn dùng để unload. Không đổi code gắn với state bền.
- **Kẹp giữa hai lớp C++:** thrift server C++ ở trên; client C++ có sẵn tới service nội bộ ở dưới, bọc thành data source của Haxl qua FFI thay vì viết lại.
- **Allocation limit** thêm vào GHC: thread cấp phát quá ngưỡng bị huỷ bằng asynchronous exception, tài nguyên vẫn được giải phóng an toàn; các đỉnh live memory do request bất thường biến mất.
- Khác: memoization tự động theo từng request cho giá trị dùng chung giữa policy, heap lớn hơn (ít nhất 64 MB allocation area mỗi core) để giảm GC, chuyển nguồn package sang Stackage vì Hackage hay vỡ khi kết hợp version; sửa hai bug crash của GHC (GC, finalizer), sau đó không còn crash trên cả fleet.

## Vì sao
- Concurrency ngầm để người viết policy chỉ nghĩ về logic chống spam, code không lẫn chi tiết hiệu năng. Riêng hiệu năng, theo bài là nhờ công profiling và gỡ bottleneck: với workload điển hình, throughput tăng 20–30% trên cùng hardware; một số loại request nhanh tới 3 lần so với FXL. Cái giá theo bài: nhiều công profiling, phải sửa và đóng góp ngược vào GHC, tuỳ biến GHCi và build system để link cả dependency C++.

## Bài học cho SWE
- Khi nhiều người viết logic nghiệp vụ cần gọi nhiều service, đặt việc batch và chạy song song data fetch vào framework, vì concurrency tự viết làm code lẫn chi tiết hiệu năng, che mất logic và khó sửa.
- Khi đổi ngôn ngữ lõi của một service, giữ lại thành phần trưởng thành ở hai biên (server, client) và gọi qua FFI, vì viết lại chúng tạo thêm gánh bảo trì mà không thêm giá trị.
- Khi một request bất thường có thể chiếm tài nguyên của cả máy, giới hạn tài nguyên theo request và huỷ nó an toàn, vì latency của mọi request khác phụ thuộc vào điều đó.

## Liên quan
- [[doi-ngon-ngu-va-runtime]] · [[batching-va-round-trip]]
- [[meta-2012-fighting-spam]] · [[meta-2011-hphpi-faster]]
