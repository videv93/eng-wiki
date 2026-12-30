---
type: "source"
company: "Uber"
year: 2021
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/cadence-multi-tenant-task-processing/"
tags: "Cadence, Workflow engine, Multi-tenancy, Priority queue, Fairness"
concepts: ["job-queue-va-workflow", "multi-tenancy-va-co-lap-tenant", "load-shedding-va-backpressure"]
fulltext: true
---
# Cadence: để một khách ồn ào không làm mọi workflow khác chậm theo (Uber, 2021)

**[[uber]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.uber.com/us/en/blog/cadence-multi-tenant-task-processing/)

> Số liệu là theo Uber, 2021.

## Bối cảnh
Cadence chạy workflow cho hàng trăm team trong Uber. Cuối tháng, job theo lô của một team chiếm hết tài nguyên, workflow có người đang chờ bị chậm theo, và database phía sau quá tải.

Rate limit ở API không đủ. Một team có thể đặt dần hàng triệu timer, request vào rất ít, rồi tất cả nổ cùng lúc. Tải nằm ở **task chạy nền**, không ở request.

## Hai chỗ hỏng của thiết kế cũ
Workflow chia theo shard, mỗi shard có worker pool riêng và đọc task theo thứ tự sinh ra.
- Rất nhiều shard nên tổng số worker khổng lồ: lúc rảnh thì phí, lúc bận thì dồn sập database.
- Một khách đẩy nhiều task thì khách khác phải xếp sau.

## Bước 1: một pool chung cho cả host, có ưu tiên
1. Mọi shard trên host gửi task vào một pool duy nhất.
2. Mỗi khách có một rate limiter. Hết token thì task sau của khách đó thành ưu tiên thấp, **không bị từ chối**.
3. Worker lấy task theo weighted round-robin, nên task ưu tiên thấp vẫn có lượt, và chạy ngay khi không ai tranh.
4. Task lỗi nhiều lần thì trả về shard, không chiếm worker.

## Bước 2: tách queue cho khách quá ồn
Bước 1 để lại hai vấn đề. Task ưu tiên thấp phải nằm chờ trong bộ nhớ, có thể làm tràn. Và mốc "đã xong tới đây" dừng ở task chưa chạy đầu tiên, nên khi shard khởi động lại, nhiều task đã xong phải chạy lại.

Khi một khách có quá nhiều task chờ, Cadence tách nó sang **virtual queue** có con trỏ riêng, đọc chậm lại tuỳ ý. Queue gốc bỏ qua task của khách đó và chạy tiếp.

Không tách vô hạn được: mỗi queue phải tự đọc lại cùng khoảng task từ database rồi mới lọc. Nên queue xếp theo level, các queue trùng khoảng trong một level được gộp lại, và số level có trần.

## Kết quả
Số worker goroutine mỗi host từ 16.000 còn 100 với cùng tải. Trong test, 3 triệu timer hẹn nổ trong 10 phút được rải ra khoảng 1,6 giờ, task của khách khác vẫn nhanh.

## Cái giá
Nhiều thông số khó chỉnh: ngưỡng, trọng số, kích thước buffer. Họ phải dò trên traffic thật và bằng shadow traffic. Pool nhỏ nên một task chậm bất thường cũng đáng ngại, phải tìm sửa từng ca.

## Bài học cho SWE
- Khi hệ nhận việc rồi chạy sau thì giới hạn ở chỗ chạy, không chỉ ở API (vì request ít vẫn sinh được rất nhiều việc).
- Khi một khách vượt hạn mức thì hạ ưu tiên trước khi từ chối (vì lúc rảnh vẫn dùng được hết máy).

## Liên quan
- [[job-queue-va-workflow]] · [[multi-tenancy-va-co-lap-tenant]] · [[load-shedding-va-backpressure]]
- [[inngest-2024-queue-cong-bang]] · [[coinbase-2026-temporal-cloud]] (cùng bài toán, chọn tách namespace)
