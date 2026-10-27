---
type: "source"
company: "Replicate"
year: 2024
year_note: "Năm theo sheet 'Tất cả bài'; ngày đăng 2024-11-15 theo danh sách bài của site (company-posts.json). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "4. Điều chỉnh"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://replicate.com/blog/nvidia-l40s-gpus-are-here"
tags: "GPU, L40S, A40, đổi phần cứng, chi phí trên mỗi công việc, benchmark, min instances, deployment, giá theo giờ"
concepts: ["chi-phi-ha-tang", "migration-khong-downtime", "load-test-va-capacity"]
fulltext: true
---
# NVIDIA L40S GPUs are here

**[[replicate]] · 2024 · 4. Điều chỉnh · Độ khó: Dễ** — [bài gốc](https://replicate.com/blog/nvidia-l40s-gpus-are-here)

> Replicate là nền tảng chạy model qua API; số đo và nhận định về sản phẩm là "theo Replicate" (họ tự đo).

## Bối cảnh
- Thông báo sản phẩm, giữ phần cơ chế: Replicate **bỏ hẳn A40**, chuyển model và deployment sang L40S.

## Thay đổi chính
- **Đo:** benchmark trên các model dùng nhiều nhất cho L40S nhanh hơn A40 khoảng 40% (trung vị), phương pháp công khai trong một notebook Observable.
- **Lịch:** model public chuyển 2–4/12/2024; private và deployment 9–11/12; người dùng được chuyển sớm hơn.
- **Giá:** L40S đắt hơn mỗi giờ. Model private và deployment giữ giá cũ nên hoá đơn khả năng giảm. Public và training tính 3,51 đô mỗi giờ: A40 thường (đắt hơn 70%, nhanh hơn 40%, 1,7×0,6≈1) thì hoá đơn gần như không đổi; A40 lớn (đắt hơn 34%) giảm khoảng 20%.
- **Công suất:** deployment cần giảm instance tối thiểu theo độ nhanh, ví dụ 10 instance A40 thành 6 L40S, không thì trả thừa.

## Bài học cho SWE
- Đổi phần cứng đắt hơn mà nhanh hơn thì so theo chi phí trên mỗi đơn vị việc, và cập nhật công suất tối thiểu theo tốc độ mới.

## Liên quan
- [[replicate-2023-embedding-ma-nguon-re-hon]]
- [[chi-phi-ha-tang]] · [[migration-khong-downtime]] · [[load-test-va-capacity]]
