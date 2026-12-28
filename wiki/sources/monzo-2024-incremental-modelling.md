---
type: "source"
company: "Monzo"
year: 2024
year_note: "Ngày đăng 2024-05-29 (hiện trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://monzo.com/blog/how-we-use-incremental-modelling-to-handle-billions-of-events-every-day"
tags: "dbt, BigQuery, Incremental model, Late data, Data warehouse"
concepts: ["mo-hinh-hoa-du-lieu", "pipeline-du-lieu-va-analytics", "chi-phi-ha-tang"]
fulltext: true
---
# Incremental modelling cho hơn 3 tỉ event mỗi ngày (Monzo, 2024)

**[[monzo]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://monzo.com/blog/how-we-use-incremental-modelling-to-handle-billions-of-events-every-day)

> Theo Monzo, 2024.

## Bối cảnh
Hơn 3.000 microservice của Monzo phát hơn 3 tỉ event mỗi ngày vào BigQuery, biến đổi bằng dbt. Dựng lại cả bảng mỗi lần chạy thì chậm và đắt dần theo dữ liệu.

## Thay đổi chính
- **Chỉ xử lý dữ liệu mới:** một lần chạy incremental thường tốn ít hơn 80% thời gian và 60% chi phí so với full refresh.
- **Giấu phần khó vào công cụ:** một lệnh sinh model gốc cho event mới, đã có logic incremental. Các materialisation tự viết lo cấu trúc phức tạp; ví dụ `episodes_incremental` sinh bảng kiểu Type 2 từ vài dòng config và xử lý event đến muộn.
- **So trước khi thay:** chạy song song bản incremental và bản đầy đủ, dùng script đối chiếu tới khi giống hệt mới bỏ bản đầy đủ.

## Vì sao
Logic incremental dễ sai vì phải tự định nghĩa thế nào là "dữ liệu mới" và gộp nó ra sao, nên Monzo dồn phần này vào công cụ để cả team data dùng được.

Hai kiểu hỏng và cách khoanh vùng:
- **Drift:** event đến muộn hoặc sai thứ tự rơi ngoài lookback window, nên bảng lệch dần khỏi bản đúng. Monzo đặt lịch full refresh, thường vào cuối tuần.
- **Schema đổi:** kiểu cột mới không khớp bảng cũ làm lần chạy lỗi và chặn mọi model phía sau. Materialisation tự phát hiện rồi chuyển sang full refresh.

## Cái giá
Full refresh định kỳ tốn thêm tiền để đổi lấy độ đúng. Hai việc chưa giải xong: lan truyền thay đổi logic xuống model phía sau mà không refresh tất cả, và phát hiện sớm model đã lớn tới mức không full refresh nổi.

## Bài học cho SWE
- Khi chuyển một bảng sang incremental thì giữ khả năng dựng lại từ đầu và dùng nó định kỳ (vì event đến muộn làm bảng lệch mà không báo lỗi).
- Khi một kỹ thuật đúng nhưng khó thì đưa nó vào công cụ sinh code (vì tài liệu không đủ để mọi team làm đúng).

## Liên quan
- [[mo-hinh-hoa-du-lieu]] · [[pipeline-du-lieu-va-analytics]] · [[chi-phi-ha-tang]]
- [[monzo-2026-data-mesh-data-model]] (bước tiếp theo: chuẩn hoá cả cấu trúc)
