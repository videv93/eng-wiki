---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-09-22 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2016/09/22/networking-traffic/redesigning-the-hhvm-jit-compiler-for-better-performance/"
tags: "HHVM, JIT, PHP, Hack, Profile-guided optimization, PGO, Tracelet, Region compilation, Type guard, Inlining, CPU"
concepts: ["doi-ngon-ngu-va-runtime", "chi-phi-ha-tang"]
fulltext: true
---
# Redesigning the HHVM JIT compiler for better performance (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/09/22/networking-traffic/redesigning-the-hhvm-jit-compiler-for-better-performance/)

> Theo Facebook, 2016. Số liệu là theo Facebook. Giai đoạn trước HHVM: [[meta-2011-hphpi-faster]].

## Bối cảnh
- Đầu 2013 Facebook thay HipHop Compiler (dịch tĩnh PHP sang C++) bằng HHVM, chạy PHP và Hack bằng JIT. JIT ban đầu không dùng profile-guided optimization (PGO): nó đọc live state của VM và dịch theo **tracelet**, chuỗi bytecode dài nhất specialize được theo type tại một điểm chạy. Tracelet dừng khi gặp input không rõ type hoặc lệnh branch.
- Mỗi tracelet được dịch riêng, nên vào/ra tracelet phải xáo state giữa memory và register và lặp type guard trên input không đổi. Optimization pass (redundant load elimination, global value numbering, reference-count elimination) cũng không nhìn qua ranh giới tracelet, ví dụ không kéo được phép tính loop-invariant ra khỏi loop.

## Thay đổi chính
1. **Gear profiling dùng lại tracelet JIT:** một counter sau type guard của mỗi tracelet thu tần suất chạy block và type của input.
2. **Gear tối ưu dịch lại:** đủ profile thì gộp các block nóng thành region lớn, bỏ hoặc kéo type check thừa ra khỏi loop.
3. **Làm từ hè 2013, rollout theo nấc 2014–2015:** nửa đầu 2014 bật mặc định trace thẳng dài hơn (vẫn là tracelet, không phá giả định của optimizer), cuối 2014 giảm khoảng 5% CPU ở web server. Mùa xuân 2015 JIT xử lý region có control flow bất kỳ và bật mặc định.
4. **Khung PGO dùng tiếp** cho code layout, dynamic method dispatch, partial inlining, guard relaxation, specialize thao tác mảng và inline hàm có control flow bất kỳ.

Cái giá: profile tốn thêm memory và CPU ngay trên web server đang phục vụ production traffic, nên overhead profiling phải giữ tối thiểu. Backend dựng quanh tracelet (acyclic, không merge point), nên phần lớn optimization pass phải sửa hoặc viết lại.

## Vì sao
- Với static compiler, thu profile rồi compile lại phức tạp tới mức người dùng thường bỏ PGO; JIT compile ngầm nên PGO chạy mà không đổi workflow. Profile còn cho JIT type để dựng region lớn hơn tracelet.
- Đến 2016, cả đợt thiết kế lại giảm khoảng 15% CPU để chạy Facebook; bản này đã có trên GitHub.

## Bài học cho SWE
- Khi đơn vị compile quá nhỏ chặn các pass tối ưu thì dùng profile runtime để gộp đường chạy nóng thành đơn vị lớn hơn (vì mỗi ranh giới tracelet lặp type guard, xáo state và giới hạn phạm vi pass).
- Khi lõi dựa trên một giả định cấu trúc (tracelet acyclic) thì ship trước biến thể giữ giả định đó (vì trace thẳng dài hơn không phá giả định của optimizer và backend, bật mặc định từ 2014 trong lúc phần lớn pass còn đang sửa).

## Liên quan
- [[doi-ngon-ngu-va-runtime]] · [[chi-phi-ha-tang]]
- [[meta-2011-hphpi-faster]] · [[slack-2016-php]]
