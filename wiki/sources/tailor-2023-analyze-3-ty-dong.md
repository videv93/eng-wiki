---
type: "source"
company: "Tailor Brands"
year: 2023
year_note: "Bài trên Medium; ngày 7/8/2023 lấy từ kết quả tìm kiếm, chưa mở được metadata của trang."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/tailor-tech/how-were-solving-a-latency-issue-on-a-3-billion-records-postgres-table-6edfc5f553f0"
tags: "Aurora PostgreSQL, ANALYZE, Autovacuum, Statistics target, Monitoring"
concepts: ["query-planner-va-hieu-nang-truy-van", "observability-va-monitoring"]
fulltext: true
---
# Bảng 3 tỉ dòng: thống kê cũ làm chậm, chạy ANALYZE thường xuyên hơn cũng làm chậm (Tailor Brands, 2023)

**[[tailor]] · 2023 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://medium.com/tailor-tech/how-were-solving-a-latency-issue-on-a-3-billion-records-postgres-table-6edfc5f553f0)

> Số liệu là theo Tailor Brands, 2023. Nguyên nhân của lần hai là giả thuyết của họ.

## Bối cảnh
Bảng `brands` trên Aurora PostgreSQL có 3 tỉ dòng, không partition, khoảng 800.000 lần ghi mỗi ngày. Cứ vài tháng query trên bảng này lại nhảy từ 5 ms lên 300 ms. Tới lần thứ ba team mới điều tra kỹ.

## Lần một: thống kê quá cũ
Autovacuum mặc định chỉ chạy `ANALYZE` khi 10% số dòng đã đổi. Với 3 tỉ dòng, đó là khoảng 300 triệu lần ghi. Bảng mới có 120 triệu, nên đã **5 tháng** không được analyze. Chạy tay một lần là latency về bình thường ngay.

## Lần hai: analyze nhiều hơn lại hỏng
1. Team đặt ngưỡng cố định 5 triệu lần ghi, tức khoảng mỗi tuần một lần.
2. Lần tự chạy đầu tiên làm query chậm trở lại.
3. Họ chạy tay `ANALYZE`, CPU lên 100% và query dồn đống. Huỷ lệnh cũng không đỡ.
4. Phải tắt hẳn microservice, analyze xong mới bật lại.

Giả thuyết của họ: mẫu mặc định chỉ có 30.000 dòng, nên mỗi lần analyze là một lần quay số, lúc trúng lúc trượt.

## Quyết định
Họ trả ngưỡng về mặc định để có thêm thời gian, thêm alert latency theo query SQL, và dự định tăng statistics target rồi mới analyze dày hơn. Trước đó alert chỉ nhìn latency của cả service nên một bảng chậm không đủ kích hoạt.

Bài không nêu plan trước và sau, cũng chưa có kết quả của statistics target mới.

## Bài học cho SWE
- Khi bảng lên hàng tỉ dòng thì đặt ngưỡng analyze riêng (vì ngưỡng theo phần trăm sẽ giãn ra hàng tháng).
- Khi tăng tần suất analyze thì tăng cỡ mẫu trước (vì mẫu nhỏ làm mỗi lần chạy thêm một cơ hội ra plan xấu).

## Liên quan
- [[query-planner-va-hieu-nang-truy-van]] · [[observability-va-monitoring]]
- [[gocardless-2019-postgres-query-planner]] · [[clerk-2026-analyze-lat-plan]]
