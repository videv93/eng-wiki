---
type: "source"
company: "Airbnb"
year: 2021
year_note: "Bản Wayback sớm nhất 2021-04-06; số liệu chín tháng tới 30/9 không ghi năm."
stage: "4. Điều chỉnh"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://medium.com/airbnb-engineering/our-journey-towards-cloud-efficiency-9c02ba04ade8"
tags: "AWS, FinOps, Savings Plan, Cost attribution, Kubernetes autoscaling, S3"
concepts: ["cloud-migration", "chi-phi-ha-tang"]
fulltext: true
---
# Airbnb sinh ra trên cloud, và chi phí tăng nhanh hơn doanh thu (Airbnb, 2021)

**[[airbnb]] · 2021 · 4. Điều chỉnh · Độ khó: Cơ bản** — [bài gốc](https://medium.com/airbnb-engineering/our-journey-towards-cloud-efficiency-9c02ba04ade8)

> Theo Airbnb, 2021. Con số tiết kiệm là của cả công ty, bài không tách phần nào do kỹ thuật, phần nào do hợp đồng.

## Bối cảnh
Airbnb chạy trên AWS từ 2008. Thêm máy chỉ mất vài cú nhấp, và nhiều năm không ai để ý hoá đơn. Tới lúc chi phí AWS tăng nhanh hơn doanh thu, không ai nói được tiền đi đâu.

Lần đầu, họ đặt mục tiêu giữ ổn định **chi phí hạ tầng trên mỗi đêm đặt phòng** và cho lãnh đạo xem số định kỳ. Vài quý trôi qua, chi phí vẫn tăng: biết con số mà không biết phải làm gì.

## Thay đổi chính
- **Gắn chi phí với chủ.** Dữ liệu hoá đơn chi tiết của AWS ghép với danh sách team và chủ hệ thống. Bản đầu làm nhanh, chỉ tính chi phí trực tiếp, đủ dùng 9–12 tháng. Bản sau tính ai **gây ra** việc tiêu thụ: có khi team giảm chi phí tốt nhất bằng cách nhờ bên gọi gọi ít đi.
- **Mua tập trung.** Một team mua Savings Plan cho toàn công ty, chọn loại ba năm đổi được instance. Hụt mức cam kết thì dời thêm việc vào; vượt thì chuyển CI sang spot instance.
- **Cắt lãng phí.** Đặt hạn giữ dữ liệu và storage tier rẻ hơn cho S3.
- **Co giãn thật.** Chuyển sang Kubernetes, chỉnh resource request sát thực tế rồi bật cluster autoscaler, mất khoảng 6 tháng.
- **Họp hằng tuần** xem từng chỗ tăng bất thường.

## Vì sao
Trước Kubernetes, team thêm máy khi traffic tăng hay gặp bug rồi không bớt đi. Máy thừa không làm hỏng gì nên không ai thấy.

## Kết quả
Chín tháng tính tới 30/9, chi phí hosting giảm **63,5 triệu USD** so với cùng kỳ.

## Cái giá
- Kho rẻ có bẫy: Glacier kèm 32 KB ở Standard cho mỗi object, nên object 1 KB có thể đắt hơn để nguyên.
- Dự báo chi phí của tính năng mới vẫn là phần yếu nhất.

## Bài học cho SWE
- Khi muốn giảm chi phí cloud thì gắn mỗi khoản với một chủ trước khi đặt mục tiêu (vì con số tổng không cho ai việc để làm).
- Khi chuyển dữ liệu sang tier rẻ thì tính theo kích thước object (vì phí kèm theo mỗi object có thể ăn hết phần tiết kiệm).

## Liên quan
- [[cloud-migration]] · [[chi-phi-ha-tang]]
- [[etsy-2024-du-bao-chi-phi-cloud]] (dự báo chi phí theo lượt visit)
