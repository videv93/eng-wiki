---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-06-20 (trong URL); TMO chạy production từ 2021. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2022/06/20/data-infrastructure/transparent-memory-offloading-more-memory-at-a-fraction-of-the-cost-and-power/"
tags: "TMO, Transparent memory offloading, PSI, Pressure Stall Information, Senpai, cgroup2, memory.reclaim, Swap, zswap, Compressed memory, NVMe SSD, Page cache, Memory tax, Linux kernel"
concepts: ["chi-phi-ha-tang", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Transparent memory offloading: more memory at a fraction of the cost and power (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/06/20/data-infrastructure/transparent-memory-offloading-more-memory-at-a-fraction-of-the-cost-and-power/)

> Số liệu là "theo Meta", năm 2022; tỉ lệ chi phí DRAM là ước tính của Meta.

## Bối cảnh
- Nhu cầu memory tăng mạnh (nhất là ML) trong khi DRAM scale chậm và giá dao động; Meta ước DRAM sẽ chiếm 33% chi phí hạ tầng và 38% điện năng server.
- Bộ nhớ "lạnh" (page không được đọc trong năm phút) trung bình khoảng 35% memory của fleet, nhưng dao động từ 19% tới 62% theo ứng dụng. Có ứng dụng gần như chỉ dùng anonymous memory (heap, stack), có ứng dụng chủ yếu là page cache.
- NVMe SSD rẻ hơn nhiều: ở cùng dung lượng với DRAM, SSD dưới 1% chi phí server, rẻ hơn compressed memory khoảng 10 lần mỗi byte.

## Thay đổi chính
TMO đẩy memory lạnh ra compressed memory (zswap) hoặc SSD ở tầng kernel, không cần sửa ứng dụng:
1. **PSI** trong kernel đo thời gian thread bị stall vì thiếu memory (chờ fault của page vừa bị reclaim, phải tự reclaim khi cấp phát), theo từng container và cả hệ thống, dưới dạng phần trăm thời gian thực.
2. **Senpai**, agent ở userspace, mỗi sáu giây so PSI với ngưỡng: pressure thấp thì reclaim mạnh hơn, gần ngưỡng thì giảm, theo công thức tỉ lệ với độ lệch so với ngưỡng.
3. **File `memory.reclaim` mới của cgroup2** cho Senpai yêu cầu kernel reclaim đúng số page đã tính mà không đặt limit.
4. **Thuật toán swap mới**: với mỗi file page bị refault (đọc lại từ filesystem), kernel swap ra một anonymous page, nên swap bắt đầu ngay khi page cache có dấu hiệu thrashing chứ không chờ gần OOM.
5. **Phần OS** đã được upstream vào Linux kernel.

## Vì sao
- Tỉ lệ page fault không đo được mức hại: fault cao khi cache còn lạnh, và cùng số fault thì trên ổ quay nặng hơn nhiều so với flash. PSI đo thời gian bị mất, không đo số sự kiện, nên một ngưỡng dùng được cho mọi thiết bị.
- Bản đầu của Senpai hạ memory limit: Senpai crash thì để lại limit chặt gây OOM kill, và nâng limit không kịp khi workload phình nhanh. `memory.reclaim` không giữ state nên bỏ cả hai lỗi.
- Linux cũ ngại swap vì ổ quay chỉ khoảng trăm IOPS; flash thường chịu hàng trăm nghìn IOPS. Đổi một refault lấy một swap-out chỉ trao loại paging này lấy loại kia, nên không bao giờ tệ hơn thuật toán cũ, kể cả trên ổ quay.
- Kết quả: tiết kiệm 20–32% memory mỗi server trên hàng triệu server. Theo ứng dụng: compressed memory tiết kiệm 7–12%; model ML cho Ads nén kém (1,3–1,4 lần) nên dùng SSD, tiết kiệm 10–19%. Các service quản lý chạy cạnh workload ("memory tax") tiết kiệm thêm trung bình 13%.
- Cái giá theo bài: hiện vẫn phải chọn tay backend (compressed memory hay SSD) cho từng ứng dụng theo độ nén và độ nhạy với truy cập chậm.

## Bài học cho SWE
- Khi điều khiển reclaim hay offload memory tự động, lấy thời gian stall làm tín hiệu phản hồi thay vì tỉ lệ fault, vì cùng một số fault gây hại rất khác nhau tuỳ thiết bị lưu trữ.
- Khi agent ở userspace điều khiển tài nguyên của workload, dùng thao tác không giữ state (yêu cầu reclaim một lượng) thay vì đặt limit, vì agent crash hay chậm sẽ để lại limit làm nghẹt workload.

## Liên quan
- [[chi-phi-ha-tang]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2018-oomd]] · [[meta-2020-zookeeper-twine]] · [[meta-2021-kangaroo]]
