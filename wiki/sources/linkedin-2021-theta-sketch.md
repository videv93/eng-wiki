---
type: "source"
company: "LinkedIn"
year: 2021
year_note: "Ngày đăng 2021-04-16 (trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://www.linkedin.com/blog/engineering/open-source/pinot-and-theta-sketches"
tags: "Theta sketch, Apache Pinot, HyperLogLog, Set intersection, Schema"
concepts: ["counter-va-aggregation-gan-dung", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# LinkedIn ước lượng giao của nhiều tập bằng theta sketch (LinkedIn, 2021)

**[[linkedin]] · 2021 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/open-source/pinot-and-theta-sketches)

> Theo LinkedIn, 2021.

## Bối cảnh
Nhà quảng cáo chọn "ở Mỹ, biết Java, làm ở LinkedIn" và muốn biết có bao nhiêu người. Đó là đếm **giao** của nhiều tập, trả lời ngay trên màn hình.

Bảng cũ trong Pinot có mỗi thuộc tính một cột. Thuộc tính nhiều giá trị như kỹ năng làm số dòng không gộp được, dữ liệu tăng nhanh hơn số thành viên. Ngày nào cũng ghi lại cả bảng, nên càng lớn thì số liệu càng cũ.

## HyperLogLog không đủ
HLL gộp được hai tập nhưng không lấy giao được. Suy ra giao bằng cộng trừ nhiều ước lượng thì sai số cộng dồn quá mức cho phép. **Theta sketch** hỗ trợ sẵn phép giao.

## Thay đổi chính
Bảng mới mỗi dòng là một giá trị của một thuộc tính, kèm sketch của những người có giá trị đó. Số dòng theo số giá trị, không theo số người.
1. Query chọn mọi sketch liên quan bằng điều kiện OR.
2. Mỗi server hợp các sketch nó giữ cho từng điều kiện.
3. Broker lấy giao, vì chỉ nó thấy đủ dữ liệu.

LinkedIn phải sửa Pinot để hàm tổng hợp nhận thêm biểu thức cần tính.

## Sai số ở tập lệch nhau
Giao rất nhỏ so với hai tập thì ước lượng tụt về gần 0. Họ chia tập lớn thành nhiều tập con rồi lấy giao từng phần, và tăng kích thước sketch. So với số thật trên traffic production hai tháng, sai số p95 giảm từ 32% xuống **dưới 20%**.

## Kết quả
Dữ liệu từ gần 1 TB còn 120 GB. Latency p95 từ khoảng 4 giây xuống 800 ms ở 20 QPS.

## Cái giá
Sai số 20% chỉ chấp nhận được vì con số vốn phải làm mờ theo yêu cầu pháp lý.

## Bài học cho SWE
- Khi chọn sketch thì liệt kê phép tính cần làm trên nó (vì HLL rất tốt cho hợp mà không dùng được cho giao).
- Khi kiểm sai số thì chạy trên query thật (vì sai số phụ thuộc vào độ lệch giữa các tập, không chỉ vào cấu hình).

## Liên quan
- [[counter-va-aggregation-gan-dung]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2018-hyperloglog-presto]] (HLL, đủ cho phép hợp) · [[uber-2026-count-distinct-chinh-xac]] (khi không được phép sai)
