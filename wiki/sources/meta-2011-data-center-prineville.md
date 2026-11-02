---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-04-14 (trong URL), cùng đợt công bố Open Compute Project. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2011/04/14/core-infra/designing-a-very-efficient-data-center/"
tags: "Prineville, Open Compute Project, PUE, 48VDC UPS, 277VAC, Evaporative cooling, Chiller-less, Data center design"
concepts: ["chi-phi-ha-tang"]
fulltext: true
---
# Designing a Very Efficient Data Center (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2011/04/14/core-infra/designing-a-very-efficient-data-center/)

> Số liệu là "theo Facebook", năm 2011; độ sẵn sàng là ước tính theo giả định của họ.

## Bối cảnh
- Data center Prineville (Oregon) là data center đầu tiên Facebook tự thiết kế, trong Open Compute Project. Câu hỏi thiết kế: bỏ được gì khỏi data center truyền thống (UPS tập trung, PDU, chiller)?
- Data center truyền thống mất 21–27% điện qua các lần biến đổi: hạ áp xuống 480VAC (2%), UPS online đổi AC→DC→AC (6–12%), PDU 480→208VAC (3%), nguồn server hiệu suất 90% (10%).

## Thay đổi chính
- **Bỏ UPS tập trung:** UPS 48VDC kiểu standby đặt trong tủ ở lối đi, nối thẳng vào rack, cấp 45 giây khi chạy đầy tải; lúc bình thường chỉ tốn điện sạc duy trì.
- **Bỏ PDU:** cấp 277VAC thẳng tới thiết bị IT; nguồn server tự thiết kế hiệu suất 94,5%. Tổng hao hụt còn 7,5%.
- **Bỏ chiller và ống gió:** khí hậu sa mạc cao nguyên cho phép làm mát bằng 100% không khí ngoài trời và bay hơi; hot aisle được chặn kín, khí nóng mùa đông dùng để sưởi.

## Vì sao
- Ít linh kiện thì ít thứ hỏng: theo Facebook, đưa UPS về gần server bỏ được single point of failure phía trên và độ sẵn sàng tăng từ năm số 9 lên sáu số 9. Kết quả: PUE 1,07 khi đầy tải (data center thường 1,5), WUE 0,31 lít/kWh, CapEx giảm 45%.

## Bài học cho SWE
- Hỏi "bỏ được gì" trước "thêm gì": mỗi lần biến đổi hay mỗi lớp dự phòng tập trung vừa tốn vừa là điểm hỏng.

## Liên quan
- [[chi-phi-ha-tang]]
- [[meta-2011-project-triforce]] · [[meta-2014-data-center-fabric]] · [[meta-2021-power-loss-siren]]
