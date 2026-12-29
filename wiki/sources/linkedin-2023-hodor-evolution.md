---
type: "source"
company: "LinkedIn"
year: 2023
year_note: "Ngày đăng 2023-02-23 (trên trang gốc)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/infrastructure/hodor-overload-scenarios-and-the-evolution-of-their-detection-a"
tags: "Load shedding, GC, Threadpool, Traffic tiering"
concepts: ["load-shedding-va-backpressure"]
fulltext: true
---
# Hodor giai đoạn hai: detector mới và traffic tier (LinkedIn, 2023)

**[[linkedin]] · 2023 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/hodor-overload-scenarios-and-the-evolution-of-their-detection-a)

> Theo LinkedIn, 2023.

## Bối cảnh
[[linkedin-2022-hodor-overload]] mới có detector CPU. Quá tải còn đến từ GC và từ tài nguyên ảo: downstream chậm làm thread pool cạn trước khi CPU hay bộ nhớ cạn. Khi đã triển khai rộng, GC pause ngắn làm detector CPU báo động dù latency không bị ảnh hưởng.

## Thay đổi chính
- **GC detector:** tính phần trăm thời gian dành cho GC, chia thành các bậc; bậc càng nặng thì càng ít thời gian để bị coi là quá tải.
- **Threadpool detector:** đo thời gian request đợi trong queue của thread pool.
- **Latency confirmation filter:** so trung bình trượt nhanh với trung bình chậm của latency, chỉ xác nhận báo động của detector CPU và GC khi latency thật sự tăng.
- **Traffic tier:** optional, degradable, non-degradable, gắn ở service đầu tiên và truyền theo call tree; trong một tier, user được hash vào bucket để cắt nhất quán.

## Vì sao
- Độ dài queue khó quy về ảnh hưởng tới client và khác nhau theo từng service; thời gian đợi thì có một điểm mà qua đó service khó hồi.
- Latency không làm detector chính được vì không phải lần tăng latency nào cũng là quá tải, nên chỉ dùng để lọc.
- Khi thêm tier, histogram theo concurrency không chạy đúng: request bị bỏ không đóng góp gì vào đó. Hodor chuyển sang cắt theo rate, dựng histogram tier và bucket theo traffic đến của từng endpoint.

## Kết quả và cái giá
Theo LinkedIn năm 2023, Hodor chạy trên hơn 1.000 service và đã chặn hàng trăm lần quá tải. Trong A/B test, host được bảo vệ có tail latency thấp hơn, nhưng vẫn có đỉnh lúc load shedder thăm dò nới limit. Detector được thiết kế ưu tiên precision hơn recall.

## Bài học cho SWE
- Khi detector dựa trên tín hiệu nội bộ thì xác nhận thêm bằng chỉ số user cảm nhận được (vì pause vô hại cũng kích hoạt được).
- Khi ước lượng phân bố ưu tiên để cắt thì đếm theo traffic đến, không theo việc đã nhận (vì request bị bỏ biến mất khỏi số đo).

## Liên quan
- [[load-shedding-va-backpressure]]
- [[linkedin-2022-hodor-overload]]
