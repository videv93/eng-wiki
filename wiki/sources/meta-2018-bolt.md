---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-06-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2018/06/19/data-infrastructure/accelerate-large-scale-applications-with-bolt/"
tags: "BOLT, Binary optimization, Code layout, Instruction cache, PGO, AutoFDO, HHVM, perf, LBR, LLVM"
concepts: ["chi-phi-ha-tang"]
fulltext: true
---
# BOLT: tối ưu code layout của binary đã compile (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2018/06/19/data-infrastructure/accelerate-large-scale-applications-with-bolt/)

> Theo Facebook, 2018. Số liệu là theo bài. Bài liên quan: [[meta-2016-hhvm-jit-redesign]].

## Bối cảnh
- Machine code của service lớn ở Facebook dài hàng chục đến hàng trăm MB, quá lớn so với instruction cache. Theo bài, nhiều trường hợp CPU mất gần 30% thời gian chờ instruction stream từ memory (instruction starvation).
- PGO của compiler không điều khiển được code assembly và thư viện không có source, và khó áp profile chính xác lúc compile. AutoFDO không hợp với C++ exception mà HHVM dùng nhiều.

## Thay đổi chính
Facebook xây BOLT (binary optimization and layout tool), chạy trên binary đã link:
1. Thu profile bằng Linux `perf`, dùng sample thường hoặc last branch record (LBR) cho độ chính xác cao hơn.
2. BOLT dựng lại control flow graph từ machine code (chỉ tìm branch và loop, không cần khôi phục biến cục bộ), dùng MCInst của LLVM.
3. Sắp lại code trong function theo profile, tách thân function thành phần nóng và nguội, rồi đặt phần nóng theo call graph profile.
4. Thêm vài tối ưu khác (jump table, identical code folding).

Yêu cầu thiết kế: chạy với code của mọi compiler, code không có source và code assembly. Bản đầu hỗ trợ Linux x86-64, sau thêm AArch64.

## Vì sao
- HHVM bản đầu có BOLT nhanh hơn 3% so với code đã tối ưu bởi compiler và HFSort; sau cải tiến nhiều trường hợp nhanh hơn 8%. Các service giảm CPU execution time 2–15% tuỳ kiến trúc CPU.
- Bài nói BOLT hợp với app bị CPU front-end bound (nhiều instruction cache và TLB miss). Bài không nêu thời gian chạy BOLT hay cách đưa vào pipeline release.

## Bài học cho SWE
- Khi service lớn bị front-end bound vì code không vừa instruction cache thì sắp lại layout trên binary từ profile thật (vì compiler không thấy thư viện không có source).

## Liên quan
- [[chi-phi-ha-tang]]
- [[meta-2016-hhvm-jit-redesign]]
