---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-03-04 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/03/04/data-center-engineering/a-case-for-qlc-ssds-in-the-data-center/"
tags: "QLC, TLC, HDD, Storage tiering, BW/TB, U.2, E1.S, Pure Storage DirectFlash, Power efficiency"
concepts: ["chi-phi-ha-tang", "chon-database-theo-workload"]
fulltext: true
---
# A case for QLC SSDs in the data center (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2025/03/04/data-center-engineering/a-case-for-qlc-ssds-in-the-data-center/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- HDD là lựa chọn mặc định của data center vì rẻ và ít tốn điện, nhưng density tăng mà throughput không tăng, nên bandwidth trên mỗi TB (BW/TB) giảm đều. Workload nóng buộc phải chuyển sang TLC flash, mà TLC đắt để scale. Dữ liệu bị "stranded" trên HDD.
- QLC có từ 2009 nhưng chậm được dùng vì dung lượng ổ dưới 32 TB, giá cao và write endurance thấp.

## Thay đổi chính
Meta đề xuất thêm một tier QLC giữa HDD và TLC SSD:
1. **Workload mục tiêu**: read-bandwidth-intensive, ghi ít và thưa, cần khoảng 10 MB/s/TB (nơi HDD 16–20 TB đang phục vụ), và một số workload batch IO lớn ở 15–20 MB/s/TB đang chạy trên TLC.
2. **Đối tác**: làm việc với Pure Storage (DirectFlash Module và DirectFlash software) và các nhà cung cấp NAND khác dùng NVMe QLC SSD tiêu chuẩn.
3. **Form factor**: chọn U.2-15mm (scale tới 512 TB) thay cho E1.S (quá nhỏ cho số NAND package) và E3 (thị trường chia 4 biến thể); DFM tới 600 TB; thiết kế server nhận cả DFM lẫn U.2.
4. **Mục tiêu**: byte density của server QLC gấp 6 lần server TLC dày nhất đang giao.

## Vì sao
- Phần lớn điện năng của NAND đến từ ghi, nên workload ghi ít chạy trên QLC dùng ít điện hơn; QLC mở rộng density nhanh hơn TLC (die 2 Tb, stack 32 die) nên giảm chi phí mua và điện trên mỗi TB ở cả ổ lẫn server.
- Chọn form factor phổ biến để cạnh tranh về giá, rút ngắn lịch và có nhiều nhà cung cấp.
- Cái giá: theo bài QLC hiện rẻ hơn TLC nhưng chưa đủ cạnh tranh giá để triển khai rộng; lợi ích chính là điện năng và density. Bài không nêu số lượng ổ đã triển khai.

## Bài học cho SWE
- Khi một tier lưu trữ "lạnh dần" (BW/TB giảm) trong khi tier trên đắt, tìm tier giữa phục vụ đúng cấu hình đọc nhiều ghi ít (vì lấp khoảng trống giữa HDD và TLC mà không trả giá tier cao nhất).
- Khi chọn phần cứng dài hạn, chọn form factor mở rộng được và nhiều nhà cung cấp (vì density và giá thay đổi nhanh).

## Liên quan
- [[chi-phi-ha-tang]] · [[chon-database-theo-workload]]
- [[meta-2013-flashcache]] · [[meta-2013-mcdipper-flash-cache]] · [[meta-2026-ai-storage-blueprint]]
