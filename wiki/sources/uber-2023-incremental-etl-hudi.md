---
type: "source"
company: "Uber"
year: 2023
year_note: "Ngày 16/3/2023 theo metadata của trang."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/ubers-lakehouse-architecture/"
tags: "Apache Hudi, Incremental ETL, Spark, DeltaStreamer, Backfill"
concepts: ["cdc-va-lakehouse", "pipeline-du-lieu-va-analytics", "chi-phi-ha-tang"]
fulltext: true
---
# ETL chỉ tính phần đổi: tiền tip tới muộn không còn bắt tính lại nhiều tháng (Uber, 2023)

**[[uber]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/ubers-lakehouse-architecture/)

> Số liệu là theo Uber, 2023.

## Bối cảnh
Uber tính thu nhập tài xế theo ngày. Khách có thể tip sau chuyến đi nhiều giờ, nên con số của thứ Hai còn đổi vào thứ Ba. Một ít thay đổi lùi tới vài tháng.

ETL kiểu batch không biết dòng nào đổi. Nó đoán: tính lại N ngày gần nhất. Như vậy vừa phí, vừa **sót** thay đổi cũ hơn N ngày.

Menu Uber Eats gặp chuyện khác: mỗi ngày 408 triệu thay đổi trên 11 tỉ bản ghi, một lượt chạy mất 14 giờ. Hỏng một lần là trễ thêm nhiều giờ.

## Thay đổi chính
Mỗi lượt chỉ đọc phần đổi rồi upsert vào bảng đích:

1. DeltaStreamer đọc checkpoint nằm trong commit gần nhất của bảng đích.
2. Nó lấy các thay đổi của bảng nguồn từ checkpoint đó.
3. SQL hoặc code Spark của người dùng biến đổi phần này.
4. Hudi upsert kết quả theo record key. Trùng key thì giữ bản có giá trị so sánh lớn nhất.

**Join** thì chỉ một bảng đọc phần đổi. Bảng raw khác lấy 24 giờ gần nhất; bảng dẫn xuất chỉ lấy partition bị ảnh hưởng.

**Backfill** khi logic đổi thì đọc cả snapshot rồi ghi đè, chạy song song với lượt tăng dần. Quy tắc giữ bản lớn nhất làm backfill không đè lên dữ liệu mới hơn, và nó không đụng tới checkpoint.

## Kết quả
| Bảng | Thời gian chạy | Chi phí mỗi lượt |
|---|---|---|
| Tài xế (dimension) | 220 → 39 phút | 11,39 → 2,44 USD |
| Trạng thái tài xế (fact) | 94 → 48 phút | 3,30 → 2,45 USD |

Bảng được tính một lần ở data center chính; nơi khác chỉ chép các file vừa đổi. Dữ liệu cũng được kiểm bằng SQL trước khi công bố.

## Cái giá
Framework chỉ đọc tăng dần từ **một** bảng trong mỗi join. Chọn bảng nào là việc của người hiểu nghiệp vụ, hệ không tự quyết được.

## Bài học cho SWE
- Khi dữ liệu tới muộn mà pipeline tính lại N ngày thì đo xem bao nhiêu thay đổi cũ hơn N (vì phần đó đang bị bỏ sót).
- Khi backfill chạy cùng pipeline thường thì cần quy tắc bản nào thắng (vì bản ghi sau chưa chắc mới hơn).

## Liên quan
- [[cdc-va-lakehouse]] · [[pipeline-du-lieu-va-analytics]] · [[chi-phi-ha-tang]]
- [[uber-2026-hudi-data-lake-nghin-ty-ban-ghi]] · [[uber-2023-parquet-copy-on-write]]
