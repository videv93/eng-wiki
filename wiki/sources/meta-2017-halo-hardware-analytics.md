---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-03-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2017/03/21/data-center-engineering/hardware-analytics-and-lifecycle-optimization-halo-at-facebook/"
tags: "HALO, Hardware health, Lumberjack, ODS, Scribe, Hive, Anomaly detection, Attribot, Systemic Issue Detection, SMART, OOB management, Firmware, Fleet"
concepts: ["observability-va-monitoring", "tu-dong-hoa-van-hanh", "hardware-failure-va-data-corruption"]
fulltext: true
---
# Hardware Analytics and Lifecycle Optimization (HALO) at Facebook (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2017/03/21/data-center-engineering/hardware-analytics-and-lifecycle-optimization-halo-at-facebook/)

> Theo Facebook, 2017. FBAR lo từng server: [[meta-2011-fbar-tu-sua-loi]]; remediation phần cứng về sau: [[meta-2020-hardware-remediation]].

## Bối cảnh
- FBAR phát hiện lỗi từng server rồi gửi đi sửa, nhưng với hàng triệu linh kiện, Facebook còn cần nhìn lỗi phần cứng trên cả fleet, theo lịch sử sửa và qua thời gian dài.

## Thay đổi chính
- **Một pipeline cho mọi tín hiệu:** tool Lumberjack lấy log hằng ngày trên fleet (SMART, RAID controller, MCE, nhiệt độ, utilization), ghép với hệ thống asset, ticket và dữ liệu real-time từ ODS, xử lý qua Scribe và Hive. Dashboard lọc failure rate theo data center, model, nhà sản xuất.
- **Alert tự động:** Attribot là CLI chẩn đoán một hoặc nhiều host theo known issue của vendor. Systemic Issue Detection (SID) đặt ngưỡng trong và giữa các region, tách lỗi bình thường khỏi lỗi mới đang tăng ở service quan trọng.

## Vì sao
- Dữ liệu quá nhiều dòng để theo dõi tay qua dashboard, nên phải tự động hoá alert. Phát hiện được đưa về gốc: lỗi media ổ cứng dẫn tới multi-source nguồn cung và chuẩn hoá cách báo lỗi; ổ khe sau chassis hỏng nhiều hơn khe trước nên đổi thiết kế luồng gió; khó nâng cấp chip BIOS nên thêm dual ROM.
- Bài không nêu cái giá của HALO, cũng không có số failure rate hay ngưỡng SID.

## Bài học cho SWE
- Khi fleet đủ lớn để lỗi phần cứng là chuyện thường thì đặt ngưỡng theo data center, cấu hình và service (vì cần tách lỗi kỳ vọng khỏi vấn đề mới đang nổi).
- Khi dữ liệu lỗi chỉ ra nguyên nhân lặp lại thì sửa ngay ở thiết kế thế hệ sau (vì theo Facebook, đó là cách học nhanh từ field).

## Liên quan
- [[hardware-failure-va-data-corruption]]
- [[observability-va-monitoring]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2011-fbar-tu-sua-loi]] · [[meta-2016-rack-maintenance-automation]] · [[meta-2020-hardware-remediation]] · [[meta-2009-hive]]
