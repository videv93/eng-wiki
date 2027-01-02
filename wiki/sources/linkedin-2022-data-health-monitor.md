---
type: "source"
company: "LinkedIn"
year: 2022
year_note: "Ngày 9/6/2022 ghi trên trang; hệ mở cho toàn công ty từ 8/2021."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/data-management/towards-data-quality-management-at-linkedin"
tags: "HDFS, Hive, Audit log, Data freshness, Alert fatigue"
concepts: ["data-quality-va-catalog", "observability-va-monitoring"]
fulltext: true
---
# Giám sát mọi dataset mà không ai phải đăng ký (LinkedIn, 2022)

**[[linkedin]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/data-management/towards-data-quality-management-at-linkedin)

> Số liệu là theo LinkedIn, 2022.

## Bối cảnh
Một pipeline AI ở LinkedIn đọc hàng chục dataset, mỗi cái tới theo lịch riêng. Dataset trễ thì pipeline dừng, hoặc lặng lẽ dùng bản cũ. Dữ liệu tụt thì kết quả sai; tăng vọt thì job hết RAM.

Có hai chỗ vướng:

- **Trễ với ai?** Dataset hẹn 8 giờ, tới lúc 10 giờ. Pipeline chạy lúc 14 giờ thì chẳng sao, nhưng vẫn nhận email. Email kiểu đó nhiều thì người ta bỏ qua cả cái thật.
- **Giải pháp có sẵn cần quyền đọc** từng dataset, do chủ cấp bằng tay. Với hàng trăm nghìn dataset thì không làm nổi.

## Thay đổi chính
Data Health Monitor chỉ nhìn **metadata**, không mở dữ liệu ra:

1. Nó đọc metadata của Hive và audit log của HDFS, biết partition nào vừa tới, lúc mấy giờ, schema gì. Mọi dataset được theo dõi sẵn.
2. Sau vài ngày, nó tự đoán nhịp của từng dataset: mỗi ngày, mỗi giờ, thường tới lúc nào.
3. Nhịp đó thành kỳ vọng mặc định.
4. Người **dùng** dataset đăng ký nhận alert, và sửa kỳ vọng theo nhu cầu của mình, như "chỉ báo nếu sau 11 giờ" hoặc "nếu 10 ngày không có bản mới".
5. Trước khi gửi, nó bỏ alert trùng và kèm lý do để người nhận xử lý.

## Kết quả
Khoảng 150.000 dataset quan trọng, một tỉ tín hiệu mỗi ngày. Sau vài tháng có hơn 2.000 đăng ký, khoảng 1.500 alert mỗi tuần, và hơn **98%** đúng với điều người dùng đăng ký. Từ lúc phát hiện tới lúc gửi email khoảng 30 phút.

## Cái giá
Metadata chỉ cho biết dữ liệu có tới, đủ lượng, đúng schema. Giá trị sai, trùng hay null thì không thấy. LinkedIn cũng nói rõ đây là giám sát **sau khi việc đã xảy ra**: lúc có email thì pipeline phía sau có thể đã đọc phải dữ liệu thiếu.

## Bài học cho SWE
- Khi cần phủ thật rộng thì bắt đầu từ metadata (vì không cần quyền đọc và không phải quét dữ liệu).
- Khi một dataset có nhiều người dùng thì để từng người đặt ngưỡng (vì trễ hai giờ chỉ quan trọng với người đang chờ).

## Liên quan
- [[data-quality-va-catalog]]
- [[observability-va-monitoring]]
- [[linkedin-2019-data-pipeline-monitoring]] · [[uber-2020-data-quality-monitor]]
