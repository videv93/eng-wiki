---
type: "source"
company: "Meta"
year: 2024
year_note: "Bài đăng 2024-12-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/12/18/android/translating-java-to-kotlin-at-scale/"
tags: "Kotlin, J2K, Kotlinator, Null safety, Codemod, Android, JetBrains, K2"
concepts: ["quan-ly-fleet-va-migrate-code", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Translating Java to Kotlin at Scale (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/12/18/android/translating-java-to-kotlin-at-scale/)

> Số liệu là theo Meta, năm 2024.

## Bối cảnh
- Android ở Meta là Kotlin-first từ 2020, nhưng chỉ viết code mới bằng Kotlin thì Java cũ vẫn còn. Meta chọn dịch toàn bộ codebase Android (khoảng mười triệu dòng Java ở thời điểm quyết định, mục tiêu cuối là hầu hết code đang phát triển cộng code ở trung tâm dependency graph) sang Kotlin.
- Lý do dịch hết: còn nhiều Java thì phải giữ hai toolchain song song, build chậm hơn (compile hỗn hợp chậm nhất), và Java không null safe ở giữa graph làm hỏng null safety của phần còn lại.
- Bấm nút J2K trong IntelliJ cho từng file sẽ phải bấm gần 100.000 lần, mỗi lần chờ vài phút.

## Thay đổi chính
Meta dựng **Kotlinator** bao quanh J2K của IntelliJ, chạy từ xa theo sáu phase:
1. **Deep build** để IDE resolve đủ symbol (có generated code, third-party dependency).
2. **Preprocessing** (khoảng 50 bước, trên công cụ metaprogramming nội bộ): nullability, workaround cho J2K, hỗ trợ DI framework riêng.
3. **Headless J2K**: plugin IntelliJ gọi thẳng JavaToKotlinConverter; một lần convert từ xa mất khoảng 30 phút nhưng không chặn IDE của developer.
4. **Postprocessing** (khoảng 150 bước): đổi getter thành property, chỉnh theo Android, làm code idiomatic.
5. **Linter có autofix**, để fix bền vững dùng chung cho diff convert và diff thường.
6. **Fix theo build error**: build thử, parse lỗi compiler rồi sửa (thêm import, chèn `!!`).
Diff do cron job nội bộ sinh hằng ngày theo tiêu chí do người dùng đặt, có reviewer và test chạy tự động, và người duyệt xong mới ship. Theo Meta, hơn một nửa code Java Android đã được dịch (hoặc xoá) và đã ship trên 40.000 conversion.

## Vì sao
- Công cụ metaprogramming nội bộ dựa trên PSI của JetBrains, không phải compiler plugin, nên phân tích được code đang lỗi build ở cả hai ngôn ngữ và rất nhanh; đổi lại nó không luôn có type information của library bên ngoài, khi đó nó dừng lại thay vì sửa với độ tin cậy giả.
- Nullability là rủi ro chính: null-safe Java vẫn ném NPE vì static analysis chỉ hoàn toàn đúng khi coverage 100%, còn Kotlin có `checkNotNull` ngầm ở biên giữa hai ngôn ngữ nên dereference an toàn hơn. Dịch xong, người hoặc bot ship diff chấp nhận rủi ro chèn `!!`.
- Giảm rủi ro: ưu tiên "nullable hơn" khi dịch tham số và kiểu trả về, chạy hơn chục codemod tìm `@Nullable` còn thiếu, và dùng Java compiler plugin thu nullability lúc runtime để tìm source of truth cho annotation.
- Tự động hoá cả bước không bắt buộc (ví dụ gom chuỗi null check) để người không thể vô tình làm rớt dấu phủ định.
- Đầu 2024, JetBrains làm J2K tương thích compiler K2; Meta hợp tác để thêm hook cho client chạy bước tuỳ biến trong IDE, được symbol resolution chính xác hơn và có thể open source các bước dùng chung.
- Cái giá: conversion từ xa mất khoảng 30 phút mỗi lần; còn có lỗi tinh vi (khởi tạo thay vì getter, boolean nullable) nên cần nhiều lớp validation.

## Bài học cho SWE
- Khi migrate ngôn ngữ trên codebase hàng chục triệu dòng, tự động hoá bằng pipeline nhiều phase quanh công cụ có sẵn và để diff đi qua review thường (vì làm tay từng file không scale và người dễ sai ở chỗ tinh vi).
- Khi dịch sang ngôn ngữ chặt hơn về null, dọn nullability của code Java còn lại trước và nghiêng về "nullable" (vì thêm `!!` sai chỗ tạo NPE mới).
- Khi công cụ nền (J2K) là hộp đen gây lỗi lặp lại, đóng góp ngược cho upstream (vì sửa một lần cho mọi công ty và có chỗ gắn bước tuỳ biến).

## Liên quan
- [[quan-ly-fleet-va-migrate-code]] · [[doi-ngon-ngu-va-runtime]]
- [[meta-2022-java-nullsafe]] · [[meta-2023-buck2]]
