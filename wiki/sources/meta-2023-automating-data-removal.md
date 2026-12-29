---
type: "source"
company: "Meta"
year: 2023
year_note: "Bài đăng 2023-10-31 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2023/10/31/data-infrastructure/automating-data-removal/"
tags: "SCARF, Data removal, TAO, Glean, Data minimization, Dependency graph, Privacy"
concepts: ["quan-ly-fleet-va-migrate-code", "tu-dong-hoa-van-hanh", "data-retention-va-xoa-du-lieu"]
fulltext: true
---
# Automating data removal (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2023/10/31/data-infrastructure/automating-data-removal/)

> Số liệu là theo Meta, năm 2023.

## Bối cảnh
- Phần ba của loạt SCARF. Subsystem này xoá **loại dữ liệu** (data type: table trong relational database, "use case" trong shared storage, object class) không còn dùng, không phải từng record; xoá record thuộc hệ thống DELF riêng. Gỡ Moments khó hơn tắt app vì nó dùng nhiều chức năng và hạ tầng chung của Facebook.

## Thay đổi chính
1. **Thu thập:** với mỗi data system, SCARF làm bốn loại tác vụ (metadata, usage, phân tích, hành động) theo format chuẩn nhưng cài đặt riêng cho từng hệ thống.
2. **Đo usage hai kiểu:** static (query Glean tìm code trông như truy vấn loại dữ liệu, ví dụ `TAO.fetch(type=USER_VIEWED_PHOTO)`) và runtime (counter đọc từ traffic production của web server fleet, bỏ traffic backup).
3. **Khi không còn tín hiệu:** SCARF mở ticket báo team sở hữu rằng sẽ dọn, không chờ họ xác nhận.
4. **Sau thời gian cấu hình**, SCARF chặn mọi đọc ghi bằng cơ chế riêng của data system (ví dụ TAO trả lỗi); đây là bước dry run. Hết khoảng đó mới xoá, và ghi log mọi hành động.
5. **Quan hệ giữa các asset:** SCARF giữ tập quan hệ sinh ra cho biết asset nào xoá trước, và xoá một asset có kéo theo asset kia không.
6. Chạy hằng ngày; kỹ sư override tín hiệu sai, hoặc tăng tốc.

## Vì sao
- Thiên về tự động xoá: data không dùng càng lâu thì dọn càng ít rủi ro. Nếu sai, giai đoạn chặn truy cập là bộ đệm để bắt lỗi và cập nhật phân tích; tệ nhất thì nhiều hệ thống có backup.
- SCARF không tự cắt cạnh trong graph: code còn tham chiếu data, kể cả script debug không chạy, vẫn chặn xoá data; vì vậy dead code subsystem xoá script trước, rồi data mới xoá được.
- Instrument hệ thống như TAO (hàng tỉ request mỗi giây) khó vì phải chỉ đo đúng loại usage mà không làm chậm hệ thống.
- Kết quả trong một năm: xoá hàng petabyte dữ liệu không dùng, qua 12,8 triệu loại dữ liệu ở 21 data system, và tiết kiệm đáng kể chi phí capacity. Hệ thống còn giúp team privacy theo dõi tiến độ gỡ product.

## Bài học cho SWE
- Khi xoá dữ liệu không dùng, chặn đọc ghi một thời gian trước khi xoá thật (vì đó là dry run bắt được tín hiệu thiếu trước khi mất dữ liệu).
- Khi quyết "không dùng", kết hợp tham chiếu code và traffic runtime (vì code tham chiếu mà không chạy, hay traffic không có tham chiếu, đều là tín hiệu thiếu).

## Liên quan
- [[data-retention-va-xoa-du-lieu]]
- [[quan-ly-fleet-va-migrate-code]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2023-automating-product-deprecation]] · [[meta-2023-automating-dead-code-cleanup]] · [[meta-2013-tao]]
