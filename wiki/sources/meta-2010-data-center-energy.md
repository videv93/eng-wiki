---
type: "source"
company: "Meta"
year: 2010
year_note: "Ngày đăng 2010-10-20 (trong URL); trình bày ở Data Center Efficiency Summit tuần trước đó. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2010/10/20/data-center-engineering/optimizing-data-center-energy-usage/"
tags: "Data center, Cold aisle containment, CFD, CRAH, Fan speed control, Chilled water temperature, Energy efficiency"
concepts: ["chi-phi-ha-tang"]
fulltext: true
---
# Optimizing Data Center Energy Usage (2010)

**[[meta]] · 2010 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2010/10/20/data-center-engineering/optimizing-data-center-energy-usage/)

> Theo Facebook, 2010, một data center thuê. Phần hai: [[meta-2010-data-center-cooling]].

## Bối cảnh
- Ba chỗ phí điện: airflow kém, làm mát quá mức, nhiệt độ khí vào rack và nước lạnh quá thấp.

## Thay đổi chính
- **Airflow:** phân tích CFD rồi làm cold aisle containment toàn toà nhà; bịt khe quanh PDU, lỗ cáp.
- **Bớt làm mát:** cùng hãng server chỉnh thuật toán fan, mỗi server bớt tới 3 W; tắt 15 CRAH dư, giảm 114 kW.
- **Nâng nhiệt độ:** khí hồi CRAH 72 lên 81 °F, nước lạnh 44 lên 52 °F.

## Vì sao
- Khí lạnh đi vòng và khí nóng lọt vào cold aisle buộc làm mát nhiều hơn cần. Kết quả: gần 2,5 triệu kWh và 230.000 USD mỗi năm. Cái giá: nâng nhiệt quá mức thì fan server quay nhanh hơn, lại tốn điện.

## Bài học cho SWE
- Khi tối ưu năng lượng, tìm thiết bị đang dư trước khi mua thiết bị mới.

## Liên quan
- [[chi-phi-ha-tang]]
- [[meta-2010-data-center-cooling]] · [[meta-2011-data-center-prineville]]
