---
type: "source"
company: "Monzo"
year: 2026
year_note: "Ngày đăng 2026-04-22 (hiện trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://monzo.com/blog/a-meshy-approach-to-data"
tags: "dbt, Data mesh, Data contract, Code generation, CI"
concepts: ["mo-hinh-hoa-du-lieu", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Data mesh ở Monzo: bốn lớp model và interface giữa các team (Monzo, 2026)

**[[monzo]] · 2026 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://monzo.com/blog/a-meshy-approach-to-data)

> Theo Monzo, 2026. Migration mới xong khoảng 30%.

## Bối cảnh
Hơn 100 team cùng góp vào warehouse hơn 12.000 model dbt. Mỗi team tự chọn quy ước, chi phí và thời gian ra dữ liệu cùng tăng, và một thay đổi schema ở team này làm hỏng model của team khác.

## Thay đổi chính
Monzo giữ quyền sở hữu phân tán nhưng chuẩn hoá cấu trúc:
- **Bốn lớp theo object:** *landing* (event thô thành timeline, tự sinh), *normalised* (mỗi model một entity, có lịch sử Type 2, tự sinh), *logical* (ghép entity, nơi viết business logic), *presentation* (theo nhu cầu người dùng cuối).
- **Dữ liệu dùng chung phải là interface:** team khai báo rõ model nào là contract, có tài liệu và test. Lớp presentation không được làm interface vì dựng cho một nhu cầu riêng.
- **Sinh code từ mô tả:** Modelgen nhận YAML ngắn (key, event nguồn, field) và sinh SQL. Điều kiện: mọi microservice phát event cùng định dạng.
- **CI chặn thay người review:** mỗi model phải có unique key, test độ mới, team sở hữu, và chạy incremental trừ khi khai báo ngoại lệ.

## Vì sao
Trước đây team tham chiếu model nào trông có vẻ đúng, thường là bảng nội bộ có thể đổi bất cứ lúc nào. Khai báo interface biến phụ thuộc ngầm thành cam kết.

Ban đầu, ở một số domain: chi phí giảm khoảng 40%, dữ liệu ra sớm hơn khoảng 25%.

## Cái giá
Bài không nêu công sức migrate hay các trường hợp không hợp với bốn lớp.

## Bài học cho SWE
- Khi nhiều team đọc bảng của nhau thì bắt buộc khai báo bảng nào là contract (vì bảng nội bộ sẽ đổi mà không báo).
- Khi muốn giữ quyền sở hữu phân tán thì đặt chuẩn vào generator và CI (vì review thủ công thành bottleneck).

## Liên quan
- [[mo-hinh-hoa-du-lieu]] · [[pipeline-du-lieu-va-analytics]]
- [[airbnb-2025-du-lieu-da-san-pham]] (nguyên tắc tập trung, quyết định theo team)
