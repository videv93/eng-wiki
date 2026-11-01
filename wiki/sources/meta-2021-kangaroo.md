---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-10-26 (trong URL), trước khi đổi tên Meta. Bài tóm tắt paper SOSP 2021 (với CMU), lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2021/10/26/core-infra/kangaroo/"
tags: "Kangaroo, Flash cache, CacheLib, Tiny object, Write amplification, Set-associative, Log-structured, Admission policy"
concepts: ["cache-va-invalidation", "chi-phi-ha-tang"]
fulltext: true
---
# Kangaroo: A new flash cache optimized for tiny objects (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2021/10/26/core-infra/kangaroo/)

> Bài ngắn tóm tắt paper. Số liệu là "theo Facebook", năm 2021.

## Bối cảnh
- Cache lớn đặt trên flash rẻ hơn DRAM nhiều, nhưng object rất nhỏ (khoảng 100 byte, như edge của social graph) làm hỏng cả hai kiểu flash cache hiện có:
  - **set-associative**: mỗi lần ghi một object phải ghi cả page 4 KB, ghi thừa khoảng 40 lần, làm mòn flash;
  - **log-structured**: phải giữ index entry trong DRAM cho từng object, mất lợi thế chi phí.

## Thay đổi chính
- **Hai tầng:** KLog là log-structured nhỏ (khoảng 5% flash) nên index DRAM nhỏ; KSet là set-associative lớn.
- Khi đẩy một object khỏi KLog, Kangaroo gom luôn các object khác trong KLog cùng rơi vào một set của KSet và ghi chung một lần, chia chi phí 4 KB cho nhiều object.
- **Admission theo ngưỡng:** vì là cache chứ không phải key-value store, nếu ít hơn n object cho một set thì bỏ chúng đi thay vì ghi vào KSet.
- Làm trong CacheLib nên chạy được trên trace production. Theo bài, miss giảm 29% so với flash cache tốt nhất trước đó dưới cùng giới hạn DRAM và tốc độ ghi; deployment shadow cho kết quả tương tự.

## Vì sao
- Miss ít hơn thì backend storage nhẹ tải hơn; cache tiny object trên flash chỉ đáng khi cả DRAM lẫn lượng ghi đều thấp.

## Bài học cho SWE
- Cache được phép bỏ dữ liệu; dùng quyền đó (admission, eviction) để đổi lấy chi phí ghi.
- Gom ghi theo đơn vị nhỏ nhất của thiết bị thay vì ghi từng object.

## Liên quan
- [[cache-va-invalidation]] · [[chi-phi-ha-tang]]
- [[meta-2013-tao]] · [[meta-2014-mcrouter]]
