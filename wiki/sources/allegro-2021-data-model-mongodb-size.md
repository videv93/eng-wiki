---
type: "source"
company: "Allegro"
year: 2021
year_note: "Ngày đăng 2021-01-14 (datePublished)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.allegro.tech/2021/01/impact-of-the-data-model-on-the-MongoDB-database-size.html"
tags: "MongoDB, Schema design, Compression, Index"
concepts: ["mo-hinh-hoa-du-lieu", "chi-phi-ha-tang"]
fulltext: true
---
# Data model ảnh hưởng thế nào tới dung lượng MongoDB (Allegro, 2021)

**[[allegro]] · 2021 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://blog.allegro.tech/2021/01/impact-of-the-data-model-on-the-MongoDB-database-size.html)

> Thí nghiệm của một kỹ sư Allegro, 2021: MongoDB 4.4 trên máy cá nhân, dữ liệu synthetic, collection 1 triệu document, bật compression. Không phải số đo production.

## Bối cảnh
Khi tune một service, tác giả gặp collection lưu trữ ít dùng nhưng lớn, và muốn biết cùng một dữ liệu có thể lưu gọn hơn không. Dữ liệu nhỏ hơn thì rẻ hơn và vừa cache nhiều hơn.

## Thay đổi chính
Mỗi phép thử giữ nguyên ý nghĩa dữ liệu, chỉ đổi schema:

| Thay đổi | Kết quả trên đĩa |
|---|---|
| ID số thay cho `String` | Giảm khoảng một nửa |
| Làm phẳng object lồng nhau | Phần dữ liệu cá nhân 3,4 MB còn 3 MB |
| Làm phẳng và rút ngắn tên field | 3,4 MB còn 2 MB |
| Bỏ field thay vì ghi `null` | Một triệu `null` tốn hơn 1 MB |
| Enum bằng số thay cho nhãn | Gần như không lợi khi có compression, lợi rõ khi tắt |
| Bỏ `_class` của spring-data | Giảm hơn 50% với document chỉ có khoá |

ID dạng số không làm index nhỏ hơn hay tìm nhanh hơn trong phép thử này.

## Vì sao
MongoDB lưu **schema trong từng document**, nên tên field và field rỗng được nhân với số document. Compression chỉ cứu được giá trị lặp lại như enum; ID thì mỗi dòng một khác.

## Cái giá
Tên field quá ngắn làm người đọc không hiểu collection. Với index thừa, bài dùng `$indexStats` để tìm và `hideIndex` để ẩn trước khi xoá, vì dựng lại index rất lâu. Bài không đo trên dữ liệu thật, và cách tác giả giải thích kích thước index (do hash) chưa được wiki kiểm chứng.

## Bài học cho SWE
- Khi dùng document database với hàng triệu document nhỏ thì tính tên field vào dung lượng (vì mỗi document mang theo schema của nó).
- Khi nghi một index thừa thì ẩn trước, xoá sau (vì index đã ẩn vẫn được cập nhật nên bật lại ngay được).

## Liên quan
- [[mo-hinh-hoa-du-lieu]] · [[chi-phi-ha-tang]]
- [[allegro-2023-3tb-xuong-100gb]] (giảm dung lượng ở production)
