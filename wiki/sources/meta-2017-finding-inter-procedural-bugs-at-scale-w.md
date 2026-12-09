---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-09-06 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2017/09/06/android/finding-inter-procedural-bugs-at-scale-with-infer-static-analyzer/"
tags: "Infer, Static analysis, Inter-procedural, Compositional analysis, Summary, Separation logic, Null dereference, Incremental analysis, Fix rate, Code review, OpenSSL"
concepts: ["kiem-thu-do-tin-cay", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Finding inter-procedural bugs at scale with Infer (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2017/09/06/android/finding-inter-procedural-bugs-at-scale-with-infer-static-analyzer/)

> Theo Facebook, 2017. Số liệu là theo bài (Infer chạy trên codebase Facebook và hai ví dụ open source).

## Bối cảnh
- Facebook phát triển Infer, một static analyzer. Câu hỏi hay gặp: Infer khác Findbugs, Error-prone, Clang Static Analyzer ở đâu. Theo bài, khác biệt chính là bug liên-procedure (inter-procedural), tức bug nảy sinh từ tương tác giữa nhiều procedure.
- Các tool kia chỉ phân tích trong từng procedure; Clang Static Analyzer đi xa hơn nhưng giới hạn trong một file (translation unit).

## Thay đổi chính
Infer dùng compositional analysis dựa trên summary, chạy được trên codebase hàng triệu dòng với hàng nghìn thay đổi mỗi ngày (2017):
1. Infer đi qua một procedure một lần, tính summary tổng quát nhất có thể mà không cần biết các call site.
2. Summary là tập cặp (pre, post) trong program logic (separation logic). Ví dụ `selectFeedById` của app DuckDuckGo Android có một pre và hai post: trả về null hoặc trả về object hợp lệ.
3. Khi phân tích procedure gọi nó, Infer xét cả hai nhánh post, rồi tại `feedItemSelected(feedObject)` thấy pre đòi `feedObject` non-null nên không chứng minh được, và báo NULL_DEREFERENCE kèm trace 18 bước. Không cần đọc lại thân procedure được gọi.
4. Trên OpenSSL (hơn 300.000 dòng, 700 file), Infer báo null dereference với trace 61 bước, đi qua 8 procedure và 6 file; một dev OpenSSL đã fix. Clang Static Analyzer chạy trên OpenSSL-1.0h không thấy bug này.
5. Chạy incremental: capture mất 5 phút, phân tích toàn bộ 1 CPU mất 22 phút 20 giây, còn sau khi sửa một file và chạy chế độ reactive chỉ 41 giây.

Trên 100 report Infer mà developer Facebook đã fix, đa số null dereference ở Java và thread safety là inter-procedural (kể cả inter-file); ở Objective-C tỉ lệ intra-procedural lớn hơn vì có thêm check riêng theo mẫu code ObjC.

## Vì sao
- Summary được tính độc lập với call site, nên mỗi procedure chỉ phân tích một lần và kết quả dùng lại ở mọi nơi gọi; vì vậy phân tích scale với codebase lớn và chạy incremental được khi code đổi (theo Facebook).
- Incremental đủ nhanh để gắn vào code review; theo bài, kể cả một phân tích tuyến tính theo kích thước chương trình cũng quá chậm nếu phải chạy lại toàn bộ cho mỗi thay đổi.
- Theo Facebook, sau khi deploy họ coi nhẹ false positive rate (với codebase lớn và đổi liên tục, gần như không đo được; có report mà cả tool lẫn người đều chưa chắc là bug thật, như ca OpenSSL sau nhiều giờ) và theo dõi fix rate: tỉ lệ issue biến mất nhờ developer sửa code.

## Cái giá
Bài không nêu số false negative. Infer không dựng trace về tận `main()` và có thể báo ca chưa chắc xảy ra. Các analyzer báo tập bug khác nhau nên bài khuyên chạy cả Infer lẫn Clang Static Analyzer cho C, cả Findbugs lẫn Error-prone cho Java.

## Bài học cho SWE
- Khi static analysis chỉ bắt được bug nằm trong một hàm thì thêm analyzer có summary theo procedure (vì phần lớn null dereference ở Java trong mẫu 100 fix là inter-procedural).
- Khi cần gắn analysis vào code review thì chọn thiết kế tính summary độc lập call site (vì chỉ vậy mới chạy lại chỉ file đổi, 41 giây so với 22 phút).

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2019-zoncolan]] · [[meta-2020-pysa]]
