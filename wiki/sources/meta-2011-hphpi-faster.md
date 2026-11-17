---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-10-18 (trong URL); đo giữa commit 9/8/2011 và 11/10/2011. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2011/10/18/web/making-hphpi-faster/"
tags: "HipHop for PHP, HPHPi, Interpreter, AST specialization, Parse tree cache, Type prediction, Developer productivity"
concepts: ["doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Making HPHPi Faster (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2011/10/18/web/making-hphpi-faster/)

> Số liệu là theo Facebook, 2011.

## Bối cảnh
- Production chạy HipHop: PHP dịch sang C++ rồi compile. Developer dùng HPHPi (interpreter của HipHop) để viết và test, vì PHP interpreter cũ không còn chạy được code production và cần thấy kết quả ngay. HPHPi chậm; codebase và số developer tăng thì phàn nàn tăng theo.

## Thay đổi chính
- **Parse:** dùng chung parse tree giữa các sandbox trên server dùng chung (request đầu tiên trước đây thường bị timeout vì phải parse), tiết kiệm cả memory. Đưa việc parse ra khỏi lock độc quyền của file repository để parse nhiều file song song.
- **Pha tối ưu AST:** node chuyên biệt thay node chung (bốn kiểu `++/--` trên biến đơn, gọi built-in function có metadata cache sẵn, khỏi tra hash table); tính trước giá trị scalar và mảng chỉ chứa scalar; đọc thẳng giá trị con đã cache thay vì gọi `eval` ảo.
- **Runtime:** type prediction (biến trong `++$a` gần như luôn là integer nên đi code path nhanh); thay `std::map` bằng `StringMap` dùng hash có sẵn của `StaticString`, làm `StaticString` duy nhất để so pointer thay cho `strcmp`; thêm proxy truyền thẳng tới 6 argument thay vì đóng gói vào mảng.
- **Unit test chạy ở server mode:** test driver gửi từng test tới một server HPHPi, chạy song song và dùng chung parse tree.

## Vì sao
- Các tối ưu dời việc từ run time sang parse time, nên test tốn thời gian parse có thể chậm đi; server mode bù lại vì không phải khởi động HPHPi mới cho mỗi test. Theo bài, đây là cải thiện lớn nhất.
- Kết quả: `bench.php` từ 72,33 giây xuống 33,5 giây; tác giả ghi số dao động ngay trên cùng một máy nên chỉ là ước lượng.

## Bài học cho SWE
- Khi interpreter dùng cho dev chậm, đo xem thời gian nằm ở parse hay execute trước khi tối ưu, vì dời việc sang parse time có thể làm chậm đúng các test ngắn.
- Khi nhiều sandbox chạy cùng codebase, cache artifact dùng chung (parse tree) giữa chúng, vì đa số file giống nhau giữa các sandbox.

## Liên quan
- [[doi-ngon-ngu-va-runtime]]
- [[meta-2009-real-world-benchmarking]] · [[meta-2011-jemalloc]]
