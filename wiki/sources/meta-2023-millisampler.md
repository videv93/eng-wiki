---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-04-17 (trong URL), bài research-in-brief kèm paper. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2023/04/17/networking-traffic/millisampler-network-traffic-analysis/"
tags: "Millisampler, Network monitoring, eBPF, tc filter, Incast, ECN, Retransmission, Sketch, Per-CPU counter, NIC driver bug"
concepts: ["observability-va-monitoring"]
fulltext: true
---
# A fine-grained network traffic analysis with Millisampler (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/04/17/networking-traffic/millisampler-network-traffic-analysis/)

> Theo Meta, năm 2023. Bài không nêu chi phí CPU hay overhead đo được trên host.

## Bối cảnh
Hai incident network khiến Meta cần nhìn traffic ở thang millisecond: burst xảy ra cùng lúc ở thang thời gian rất ngắn, và bug driver NIC ngừng giao gói vài millisecond mỗi lần. Metric thô hơn không thấy được cả hai.

## Thay đổi chính
1. **Code userspace** lên lịch, gắn một **tc filter eBPF** vào kernel; filter chạy gần như đầu tiên khi nhận gói và gần cuối khi gửi.
2. **Filter** đếm byte vào và ra, byte có ECN, retransmit, và ước số connection bằng sketch 128 bit (bão hoà ở khoảng 500), tách traffic trong và giữa region.
3. **Mỗi lần chạy** lấy 2.000 mẫu với chu kỳ 100 µs, 1 ms hoặc 10 ms (200 ms tới 20 giây). Dữ liệu nằm trên đĩa local vài ngày; chỉ có header gộp, không có PII.

## Vì sao
- Gói được xử lý trên nhiều CPU core, nên counter là biến per-CPU để khỏi dùng lock, đổi lại tốn memory hơn. Lấy mẫu ngắn và định kỳ giữ overhead thấp và memory cố định.
- Số connection chỉ cần đúng về mức để phân biệt incast nặng với ít connection nhiều traffic.

## Bài học cho SWE
- Khi nghi incident network ngắn hơn chu kỳ của metric hiện có, thu snapshot ngắn ở độ phân giải dưới millisecond ngay trên host rồi ghép với dữ liệu thô hơn, vì trung bình theo giây che mất burst.

## Liên quan
- [[observability-va-monitoring]]
- [[meta-2016-netnorad]] · [[meta-2021-network-hose]]
