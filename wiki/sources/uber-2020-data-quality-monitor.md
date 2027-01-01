---
type: "source"
company: "Uber"
year: 2020
year_note: "Ngày 7/5/2020 ghi trên trang; toàn văn lấy từ bản Wayback."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/monitoring-data-quality-at-scale/"
tags: "Anomaly detection, PCA, Holt-Winters, PySpark, Hive"
concepts: ["data-quality-va-catalog", "observability-va-monitoring"]
fulltext: true
---
# Một điểm số cho cả bảng, thay vì hàng trăm alert theo cột (Uber, 2020)

**[[uber]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/monitoring-data-quality-at-scale/)

> Số liệu là theo Uber, 2020.

## Bối cảnh
Uber có hàng chục nghìn bảng và 14 triệu chuyến mỗi ngày. Pipeline đứt một đoạn là thiếu dòng hoặc thiếu trường, mà dashboard phía sau vẫn hiện số như thường.

Một service có sẵn đã tính số đo cho từng cột mỗi ngày: trung bình, trung vị, min, max, số giá trị khác nhau, số giá trị thiếu. Nhưng bảng lớn sinh ra quá nhiều chuỗi số. Đặt alert cho từng chuỗi thì chủ bảng ngập trong cảnh báo.

## Thay đổi chính
Data Quality Monitor gộp cả bảng về một điểm số mỗi ngày:

1. Nó lấy mọi chuỗi số đo của bảng, thường là hàng trăm.
2. PCA gộp chúng thành vài chuỗi đại diện. Được vậy vì các cột hay đi cùng nhau, như thời gian và quãng đường chuyến đi. Các chuỗi đầu giải thích hơn **90%** biến động.
3. Mô hình Holt-Winters đoán giá trị hôm nay của mỗi chuỗi từ quá khứ.
4. Giá trị thật lệch khỏi khoảng dự đoán bao xa thì chấm từ **0 tới 4**.
5. Điểm của bảng là tổng ba chuỗi đầu, rồi đưa vào Data Quality Platform như một test tự động.

## Vì sao chọn vậy
- **Holt-Winters** dễ giải thích, và tin dữ liệu mới hơn dữ liệu cũ. Việc kinh doanh đổi nhanh nên mẫu cũ hết đúng nhanh, nhưng mùa vụ vẫn được nhớ.
- **Ba chuỗi có trọng số bằng nhau,** dù chuỗi đầu giải thích nhiều hơn. Nhờ vậy bất thường nhỏ không bị chuỗi lớn che.

Uber chạy backtest trên dữ liệu cũ của hàng trăm bảng. Alert theo bảng hiếm hơn hẳn alert theo từng số đo.

## Cái giá
Điểm của bảng chỉ nói nó **có vẻ lạ**, chưa nói nguyên nhân. Người nhận phải xem tiếp các test khác để tìm nguyên nhân, nên Uber khuyên giữ thêm một số alert chọn lọc theo cột. Cách này cũng mạnh nhất khi bảng có hơn hai tháng lịch sử. Bài không nêu tỉ lệ báo nhầm hay bỏ sót.

## Bài học cho SWE
- Khi nhiều số đo lên xuống cùng nhau thì gộp lại rồi mới đặt alert (vì một lỗi sẽ không thành trăm cảnh báo).
- Khi không thể viết rule cho từng bảng thì so với lịch sử của chính nó (vì mỗi bảng có mùa vụ riêng).

## Liên quan
- [[data-quality-va-catalog]]
- [[observability-va-monitoring]]
- [[uber-2021-data-quality-platform]] (một năm sau: test theo chuẩn là chính) · [[linkedin-2022-data-health-monitor]]
