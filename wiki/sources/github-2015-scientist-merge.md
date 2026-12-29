---
type: "source"
company: "GitHub"
year: 2015
year_note: "Ngày đăng 2015-12-15 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://github.blog/engineering/architecture-optimization/move-fast/"
tags: "Scientist, libgit2, Refactoring, Shadow mode, Technical debt"
concepts: ["deprecation-va-technical-debt", "migration-khong-downtime"]
fulltext: true
---
# GitHub thay code merge trong năm ngày bằng cách chạy hai bản song song (GitHub, 2015)

**[[github]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://github.blog/engineering/architecture-optimization/move-fast/)

> Theo GitHub, 2015.

## Bối cảnh
Nút Merge của GitHub chạy một shell script: tạo thư mục tạm, gọi Git nhiều lần cho mỗi file, rồi dọn dẹp. Nó chậm và cho kết quả hơi khác Git trên máy người dùng. Bản thay thế dùng library libgit2, merge ngay trong RAM.

Script cũ vẫn chạy ổn, nên bản mới không được phép sai. Mà ở cỡ GitHub thì mọi trường hợp hiếm đều sẽ xảy ra.

## Thay đổi chính
GitHub dùng **Scientist**, library họ viết để so hai cách làm bằng traffic thật:
1. Bản mới được deploy trước, chưa ai gọi.
2. Với 1% request, Scientist chạy cả hai bản theo thứ tự ngẫu nhiên.
3. Người dùng luôn nhận kết quả của **bản cũ**. Lỗi của bản mới bị nuốt và ghi lại.
4. Scientist ghi mọi chỗ khác nhau và mọi lần chạy quá 5 giây.
5. Kỹ sư sửa danh sách đó mỗi sáng, deploy, rồi tăng phần trăm.

Sau bốn ngày, họ chạy 100% request trong 24 giờ mà không còn khác biệt nào, qua hàng chục triệu merge.

## Tìm ra gì
- libgit2 mất hơn 8 giây để báo một merge xung đột, Git chỉ 3 ms. Nguyên nhân là nó tính tiếp sau khi đã gặp xung đột.
- libgit2 thiếu một bước khi chọn merge base.
- **Bản cũ cũng sai:** file có đúng 768 chỗ xung đột được báo là merge thành công, vì mã thoát của shell chỉ giữ 8 bit và 768 chia hết cho 256.

## Vì sao
Test chỉ có trường hợp người viết nghĩ ra. Traffic thật có cả những trường hợp không ai nghĩ tới, và so với bản cũ thì không cần biết trước đáp án.

## Kết quả
p99 của bản mới ngang p95 của bản cũ. Code cũ được xoá ngay sau đó.

## Cái giá
Request trong thử nghiệm phải chạy cả hai bản. Theo GitHub, cách này cần deploy được hàng chục lần mỗi ngày; nếu không, nó sẽ kéo dài nhiều tháng.

## Bài học cho SWE
- Khi thay code đang chạy đúng thì so kết quả trên traffic thật trước khi chuyển (vì trường hợp hiếm chỉ có ở đó).
- Khi hai bản khác nhau thì đừng mặc định bản mới sai (vì code cũ có bug chưa ai thấy).

## Liên quan
- [[deprecation-va-technical-debt]] · [[migration-khong-downtime]]
- [[zalando-2021-parallel-run]] (cùng ý tưởng ở mức service)
