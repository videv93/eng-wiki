---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-03-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2015/03/10/production-engineering/serving-facebook-multifeed-efficiency-performance-gains-through-redesign/"
tags: "Multifeed, News Feed, Disaggregation, Aggregator, Leaf, Tailer, CPU-to-RAM ratio, Server type, NUMA, Noisy neighbor"
concepts: ["tach-compute-va-storage", "chi-phi-ha-tang"]
fulltext: true
---
# Serving Facebook Multifeed: Efficiency, performance gains through redesign (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/03/10/production-engineering/serving-facebook-multifeed-efficiency-performance-gains-through-redesign/)

> Số liệu là "theo Facebook", năm 2015.

## Bối cảnh
- Multifeed là backend của News Feed: tìm bạn bè của user, lấy hành động gần đây của họ, xếp hạng rồi chọn thứ để hiện. Bốn phần: aggregator (query engine, rank và filter, nặng CPU, nhẹ memory); leaf (index hành động gần đây trong memory, nặng memory, nhẹ CPU; 20 leaf thành một replica đủ mọi user); tailer (đưa hành động mới vào leaf realtime); persistent storage (log và snapshot để nạp lại leaf).
- Thiết kế cũ đặt mỗi aggregator chung server với một leaf, 20 server một replica, server vừa nhiều CPU vừa nhiều memory.

## Thay đổi chính
- **Tách aggregator và leaf ra hai loại server:** loại A nhiều CPU cho aggregator, loại B nhiều memory cho leaf; tỉ lệ aggregator:leaf chỉnh được, thread config và NUMA balancing tối ưu riêng. Từ ý tưởng tới deploy mất vài tháng, cấu hình cũ được chuyển sang thiết kế mới.

## Vì sao
- Thiết kế chung server hỏng ở bốn chỗ, mỗi chỗ có cơ chế riêng:
  - Request nặng của user nhiều bạn làm CPU aggregator vọt lên, leaf cùng máy mất ổn định, rồi mọi aggregator đọc leaf đó cũng mất ổn định, lan trong cả replica.
  - Capacity lập theo nhu cầu CPU; mỗi replica thêm vào kéo theo memory không cần, nên memory bị build thừa.
  - Leaf tốn 10% CPU để áp update realtime từ tailer, nhân với hàng trăm replica.
  - Thread aggregator và leaf giành CPU cache, context switch nhiều.
- Kết quả: tỉ lệ CPU:RAM từ 20:20 xuống 20:5 hoặc 20:4 (giảm 75–80% RAM); latency trung bình ở aggregator giảm 10%; hiệu quả memory và CPU tổng tăng 40%; aggregator lỗi không kéo theo thành phần khác, chịu spike ghi tốt hơn.
- Bài không nêu cái giá của network hop thêm giữa aggregator và leaf.

## Bài học cho SWE
- Khi hai thành phần cùng máy có nhu cầu tài nguyên ngược nhau (một CPU, một memory) thì tách ra các pool server riêng, vì scale theo tài nguyên thiếu sẽ build thừa tài nguyên kia và spike của một bên lan sang bên kia.

## Liên quan
- [[tach-compute-va-storage]] · [[chi-phi-ha-tang]]
- [[meta-2012-timeline]] · [[meta-2019-twine]]
