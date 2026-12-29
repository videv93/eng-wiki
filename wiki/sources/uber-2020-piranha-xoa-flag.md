---
type: "source"
company: "Uber"
year: 2020
year_note: "Ngày đăng 2020-03-17 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.uber.com/blog/piranha/"
tags: "Piranha, Feature flag, Static analysis, AST, Dead code"
concepts: ["deprecation-va-technical-debt", "feature-flag-va-dynamic-config", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Piranha: Uber tự sinh diff xoá feature flag hết hạn (Uber, 2020)

**[[uber]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.uber.com/blog/piranha/)

> Theo Uber, 2020.

## Bối cảnh
Feature flag đã bật 100% hoặc đã bỏ thì vẫn nằm trong code nếu không ai dọn. Kỹ sư phải đọc qua nhánh không bao giờ chạy, giữ test cho nó, và build chậm thêm. Tệ hơn, hệ flag trả sai giá trị thì nhánh chết có thể **chạy lại**.

## Thay đổi chính
Piranha nhận tên flag, giá trị cần giữ và tác giả, rồi sửa cây cú pháp của code:
- câu hỏi flag được thay bằng hằng số, và nhánh `if` không còn dùng bị xoá;
- biến và hàm chỉ bọc quanh flag được lần theo để dọn tiếp;
- test viết cho nhánh bị xoá thì bỏ cả test.

## Pipeline hằng tuần
1. Pipeline hỏi hệ flag xem flag nào không đổi trong khoảng 8 tuần; mỗi team tự chỉnh ngưỡng.
2. Piranha sinh một diff cho mỗi flag, mất dưới 3 phút.
3. Diff và một task được gửi cho người tạo flag.
4. Người đó nhận, sửa thêm, hoặc báo flag vẫn còn dùng.
5. Bot nhắc lại nếu diff nằm im.

## Vì sao cần người duyệt
Bật 100% chưa chắc là hết hạn: có flag được giữ làm kill switch. Và tác giả có thể đã chuyển team.

## Vì sao không phân tích đầy đủ
Tìm chính xác mọi đoạn code không tới được thì đắt, và chưa chắc bớt việc cho người. Uber làm theo các kiểu viết hay gặp trong codebase, bỏ qua loại flag trả về số hay chuỗi vì ít gặp mà khó.

## Kết quả
Khoảng **2.000 flag** và code liên quan đã được xoá khỏi app Android và iOS.

## Cái giá
Diff có thể còn sót, kỹ sư phải dọn nốt. Công cụ chỉ chạy tốt khi flag được gọi qua vài API cố định.

## Bài học cho SWE
- Khi thêm feature flag thì ghi luôn chủ và hạn (vì lúc dọn, hai thứ này khó tìm hơn chính đoạn code).
- Khi tự động dọn nợ thì tự khởi động cả việc dọn (vì có công cụ mà phải nhớ chạy thì vẫn không ai chạy).

## Liên quan
- [[deprecation-va-technical-debt]] · [[feature-flag-va-dynamic-config]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2023-automating-dead-code-cleanup]] (xoá code chết trên cả codebase)
