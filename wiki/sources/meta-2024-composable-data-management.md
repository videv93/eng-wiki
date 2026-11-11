---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-05-22 (trong URL); Velox dựng cuối 2020, open source 2022. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2024/05/22/data-infrastructure/composable-data-management-at-meta/"
tags: "Composable data management, Velox, Presto, Prestissimo, Spark, Gluten, Vectorized execution, Lazy materialization, Apache Arrow, Velox Vectors, Nimble, File format"
concepts: ["query-planner-va-hieu-nang-truy-van", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Composable data management at Meta (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/05/22/data-infrastructure/composable-data-management-at-meta/)

> Số liệu là theo Meta, năm 2024, đo trên deployment production và benchmark.

## Bối cảnh
- Trong mười năm, Meta dựng nhiều engine dữ liệu, mỗi cái cho một việc: ETL, dashboard, khám phá ad hoc, stream processing, feature engineering và preprocessing cho ML.
- Hệ quả: ít tái sử dụng, kỹ sư viết lại cùng một thứ, SQL và API không tương thích, ngữ nghĩa hàm khác nhau giữa engine, chi phí sở hữu cao.

## Thay đổi chính
Meta tách các thành phần chung ra thành library dùng lại: language frontend, intermediate representation, query optimizer, execution engine, execution runtime. Library cho phần giao (phần chung), kèm extensibility API cho phần riêng như operator streaming hay xử lý tensor.
1. **Velox** (dựng cuối 2020, open source 2022) là execution engine không phụ thuộc engine và dialect SQL, đang được tích hợp với hơn 10 hệ thống ở Meta.
2. **Velox thực thi** theo cột và vector hoá (vòng lặp chặt, truy cập memory dễ đoán), chạy trực tiếp trên dữ liệu nén (dictionary encoding biểu diễn luôn kết quả của filter, join), materialize lười, và tự học qua các batch (thứ tự filter theo hit rate, cardinality của join key, prefetch theo cột hay được đọc).
3. **Velox Vectors** là layout riêng lệch khỏi Apache Arrow để tăng tốc các phép hay gặp. Sau đó Meta làm cùng cộng đồng Arrow một năm để đưa ba extension StringView, ListView và Run-End-Encoding vào Arrow, cho zero-copy giữa hai bên.
4. **Nimble** là file format mới cho bảng training rất rộng (hàng nghìn cột feature), encoding linh hoạt và decode song song.

## Vì sao
- Execution là tầng tiêu nhiều compute nhất; Meta thường phải cài lại tối ưu đã có ở engine khác. Viết một lần trong library thì mọi engine hưởng, và một team chuyên gia nhỏ làm sâu hơn nhiều team rải rác.
- Refactor các engine đã ổn định qua nhiều năm là không thực tế, nên Meta bắt đầu bằng một component mới ở tầng execution thay vì sửa từng hệ thống.
- Kết quả: Presto chạy trên Velox (Prestissimo) hiệu quả hơn 3–10 lần trong production; Spark với Velox qua Gluten khoảng 3 lần trên benchmark. Time-series database và engine interactive mới được dựng nhanh nhờ dùng lại.
- Cái giá theo bài: lệch khỏi Arrow cho tốc độ nhưng tạo phân mảnh, phải tốn một năm để hội tụ lại. Bài cũng nói rào cản tái sử dụng không chỉ kỹ thuật mà còn là văn hoá và kinh tế.

## Bài học cho SWE
- Khi nhiều hệ thống dữ liệu cùng cài lại một tầng tốn compute, tách tầng đó thành library dùng chung có API mở rộng, vì phần chung là phần lớn và phần riêng là ngoại lệ.
- Khi chọn lệch khỏi một chuẩn mở để lấy hiệu năng, lên kế hoạch đưa thay đổi ngược vào chuẩn, vì layout riêng sẽ chặn trao đổi zero-copy với component khác.

## Liên quan
- [[query-planner-va-hieu-nang-truy-van]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2013-presto]] · [[meta-2019-aria-presto]] · [[meta-2022-ml-data-ingestion]]
