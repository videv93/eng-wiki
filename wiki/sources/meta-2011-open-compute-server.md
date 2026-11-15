---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-04-08 (trong URL), một ngày sau khi ra mắt Open Compute Project. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2011/04/08/core-infra/inside-the-open-compute-project-server/"
tags: "Open Compute Project, Server design, 277VAC, 48VDC, Battery cabinet, Triplet rack, 1.5U chassis, Vanity-free, Serviceability"
concepts: ["chi-phi-ha-tang"]
fulltext: true
---
# Inside the Open Compute Project Server (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2011/04/08/core-infra/inside-the-open-compute-project-server/)

> Theo Facebook, 2011. Data center chứa server này: [[meta-2011-data-center-prineville]].

## Bối cảnh
- Facebook thiết kế lại từ đầu motherboard, nguồn, chassis, rack, tủ pin, tản nhiệt, rồi công bố trong Open Compute Project.

## Thay đổi chính
- **Motherboard** AMD và Intel, bỏ khe mở rộng không cần; thay chức năng bị bỏ bằng cách rẻ như reboot qua LAN.
- **Nguồn** hiệu suất 94,5%, hai đầu vào: 277VAC chính, 48VDC từ tủ pin khi mất điện.
- **Tủ pin** thay UPS toàn toà nhà: mỗi tủ cho hai rack, giữ tới 45 giây chờ máy phát, alert qua network khi pin cần thay.
- **Chassis** không sơn, gần như không vít, nhẹ hơn 1U chuẩn 6 pound, lắp tay dưới 8 phút 30 giây.
- **Rack "triplet"** 90 server, số server khớp số port switch.
- **Chassis 1,5U** để dùng heat sink lớn và fan 60 mm thay 40 mm.

## Vì sao
- Đưa điện áp cao sát tải để giảm tổn hao IR; phân phối DC từ rack cần thanh đồng dài, tổn hao lớn hơn. Fan lớn đẩy cùng lượng khí với ít điện hơn.
- Kết quả: hệ pin hiệu suất 99,5% so với 90–95% của UPS, giá bằng 1/8; fan tốn 2–4% điện server thay vì 10–20%. Bài không nêu cái giá của việc tự thiết kế hardware (thời gian, người làm).

## Bài học cho SWE
- Khi thiết kế cho fleet lớn, tính cả chi phí vận hành từng chi tiết (cân nặng, thời gian lắp, port bỏ trống), vì nhân cả fleet thành khoản lớn.

## Liên quan
- [[chi-phi-ha-tang]]
- [[meta-2011-data-center-prineville]] · [[meta-2010-data-center-energy]] · [[meta-2009-real-world-benchmarking]]
