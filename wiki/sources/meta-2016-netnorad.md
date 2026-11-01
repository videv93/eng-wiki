---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-02-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2016/02/18/core-infra/netnorad-troubleshooting-networks-via-end-to-end-probing/"
tags: "NetNORAD, End-to-end probing, UDP pinger, Packet loss, Gray failure, Outlier detection, fbtracert, Scribe, Scuba"
concepts: ["observability-va-monitoring"]
fulltext: true
---
# NetNORAD: Troubleshooting networks via end-to-end probing (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/02/18/core-infra/netnorad-troubleshooting-networks-via-end-to-end-probing/)

> Số liệu là "theo Facebook", năm 2016.

## Bối cảnh
- Thiết bị network hỏng hằng ngày. Monitoring truyền thống (SNMP, CLI của thiết bị) mất vài phút mới có tín hiệu chắc, và bỏ sót **gray failure**: lỗi mà counter không thấy hoặc thiết bị không tự báo được. Mục tiêu: phát hiện và tự giảm thiểu trong vài giây.

## Thay đổi chính
- **Coi network là hộp đen:** server ping lẫn nhau để đo packet loss và RTT. Responder chạy trên mọi máy, pinger chỉ vài máy mỗi cluster; danh sách đích chung gồm ít nhất hai máy mỗi rack. Mỗi lớp QoS (DSCP) một pinger.
- **Chọn UDP:** probe TCP không trạng thái sinh RST làm rối monitoring của ứng dụng, TCP có trạng thái tốn tài nguyên OS, ICMP thiếu entropy cho ECMP. UDP đi cùng đường với TCP trong đa số trường hợp và cho nhúng timestamp kernel để trừ thời gian buffer.
- **Gắn nhãn khoảng cách** (DC, Region, Global) cho kết quả theo cluster, đẩy qua Scribe; process alarm theo dõi percentile trong cửa sổ 10 phút. Loss ở p50 là lỗi diện rộng, ở p90 là ít đích bị nặng. Alert sau khoảng 20–30 giây.
- **Lọc nhiễu:** loại đích và pinger lệch hẳn so với số đông (máy đang reboot, máy mất kết nối). Tương quan alarm: cả ba nhãn đều thấy loss thì lỗi nằm trong data center; mọi cluster cùng báo thì lỗi ở tầng trên. Định vị sâu hơn bằng fbtracert (dò song song nhiều đường), còn lại vẫn cần người đào dữ liệu trong Scuba.

## Vì sao
- Đo từ góc nhìn ứng dụng (loss, latency) bắt được lỗi mà thiết bị tự báo không thấy; alert phải đến nhanh mới dùng được cho tuyến đầu.

## Bài học cho SWE
- Lọc outlier ở cả bên đo lẫn bên bị đo trước khi bắn alert.

## Liên quan
- [[observability-va-monitoring]]
- [[meta-2014-data-center-fabric]] · [[meta-2019-f16-minipack]] · [[meta-2014-link-imbalance-metastable]]
