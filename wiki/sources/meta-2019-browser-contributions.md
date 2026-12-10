---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-06-20 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2019/06/20/web/browser-contributions/"
tags: "isInputPending, Self-Profiling API, BinAST, Retired instruction counts, Web platform, Parsing, Origin Trial, Chrome, Firefox, Performance@Scale"
concepts: ["kien-truc-frontend", "observability-va-monitoring"]
fulltext: true
---
# Facebook's open source browser contributions (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2019/06/20/web/browser-contributions/)

> Theo Facebook, 2019. Số liệu là theo bài.

## Bối cảnh
- Theo Facebook, Facebook.com desktop load chậm hơn app Android native trên cùng phần cứng, dù tải ít code hơn một bậc độ lớn.
- Bài nêu hai nguyên nhân: browser không scale với codebase JavaScript lớn (parse, compile, JIT; chờ network round-trip trên critical path), và web API thiếu primitive mà native có (không có API để app hỏi mức dùng memory hay biết priority của event trong queue đã đổi).

## Thay đổi chính
Facebook chọn sửa web platform qua bốn dự án (2019):
1. **isInputPending():** API cho task JavaScript kiểm tra có input của user đang chờ không, để task ưu tiên thấp nhường event loop đúng lúc. Facebook cài trong Chrome và thử bằng Origin Trial trên Facebook.com; kết quả sơ bộ là response time với input cải thiện đáng kể (bài không nêu số).
2. **Benchmark web:** đo bằng retired instruction counts thay cho wall clock hay CPU time. Noise giảm một bậc độ lớn và dev tái tạo được kết quả trên máy riêng.
3. **JavaScript Self-Profiling API:** thu stack trace từ field với CPU overhead thấp, không sửa code; đã cài trong Chromium, đang chuẩn bị Origin Trial.
4. **BinAST:** cùng Mozilla đề xuất mã hoá nhị phân của AST kèm annotation theo hàm (độ dài thân hàm, tên khai báo, biến closure, có dùng eval) để engine chỉ parse hàm sẽ chạy. Đã cài thử trong Firefox Nightly.

## Vì sao
- Parse tốn khoảng 750 ms CPU trên Ultrabook i5 cho JavaScript của Facebook.com, trong khi chỉ khoảng một nửa số hàm được chạy mỗi lần load. Mỗi user và mỗi lần load chạy tập hàm khác nhau nên phần không chạy không phải dead code, và engine vẫn phải parse cả file. BinAST thay việc đó bằng metadata sinh sẵn và chỉ là một bước build thêm.
- Event loop một thread, non-preemptible: task tự giới hạn thời gian chạy một cách mù quáng thì tốn context switch và giảm throughput, nên cần tín hiệu từ browser.

## Cái giá
BinAST mới có microbenchmark; benchmark end-to-end và kích thước file ngang bản gốc (không cần dictionary ngoài) vẫn đang làm. Cả bốn dự án cần browser vendor và standards body chấp nhận.

## Bài học cho SWE
- Khi benchmark load time nhiễu và dev không tái tạo được regression thì đo bằng retired instruction counts (vì bài thấy noise giảm một bậc độ lớn).
- Khi tối ưu ở tầng app chạm trần của platform thì đề xuất primitive ở platform và thử trên production bằng Origin Trial (vì isInputPending được đo trên traffic thật trước khi chuẩn hoá).

## Liên quan
- [[kien-truc-frontend]] · [[observability-va-monitoring]]
- [[meta-2016-react-native-performance]]
