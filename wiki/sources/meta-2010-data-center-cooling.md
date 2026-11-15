---
type: "source"
company: "Meta"
year: 2010
year_note: "Ngày đăng 2010-11-04 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2010/11/04/data-center-engineering/new-cooling-strategies-for-greater-data-center-energy-efficiency/"
tags: "Data center, Air-side economizer, Free cooling, RTU, VFD, Perforated tile, Underfloor pressure, Cold aisle containment, Supply temperature"
concepts: ["chi-phi-ha-tang"]
fulltext: true
---
# New Cooling Strategies for Greater Data Center Energy Efficiency (2010)

**[[meta]] · 2010 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2010/11/04/data-center-engineering/new-cooling-strategies-for-greater-data-center-energy-efficiency/)

> Theo Facebook, 2010. Phần một: [[meta-2010-data-center-energy]].

## Bối cảnh
- Data center thứ hai, nhỏ và mới hơn, làm mát bằng điều hoà trên mái (RTU) có VFD, làm lạnh DX, lấy được khí ngoài trời (economizer). Lý do lãng phí giống chỗ thứ nhất.

## Thay đổi chính
- Cho tải làm mát bám theo tải IT; làm lại cold aisle containment và chỉnh fan server.
- **Quạt RTU chạy 100%** vì sàn quá nhiều tấm đục lỗ, áp suất dưới sàn thấp hơn điểm đặt. Thay bằng tấm đặc, quạt còn 80%, giảm 69 kW.
- **Nhiệt độ cấp RTU từ 51 lên 67 °F:** giờ làm mát bằng khí ngoài trời tăng từ 2.200 lên 6.800 giờ/năm; hệ DX chạy ít hơn, giảm 260 kW.

## Vì sao
- Khí ngoài trời là cách làm mát rẻ nhất; nhiệt độ cấp cao hơn thì nhiều giờ hơn không cần làm lạnh cơ học. Kết quả: 2.876.360 kWh và khoảng 273.000 USD mỗi năm. Cái giá theo bài: fan chậm hơn làm khí qua server nóng hơn, dù vẫn trong khoảng khuyến nghị. Bảng hao hụt trước/sau lệch vì tải IT giảm trong thời gian đo.

## Bài học cho SWE
- Khi có economizer, nâng nhiệt độ cấp tới giới hạn khuyến nghị trước, vì mỗi độ thêm là thêm giờ làm mát miễn phí.

## Liên quan
- [[chi-phi-ha-tang]]
- [[meta-2010-data-center-energy]] · [[meta-2011-data-center-prineville]]
