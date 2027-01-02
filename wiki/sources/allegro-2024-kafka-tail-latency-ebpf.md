---
type: "source"
company: "Allegro"
year: 2024
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.allegro.tech/2024/03/kafka-performance-analysis.html"
tags: "Kafka, eBPF, Tail latency, ext4, XFS"
concepts: ["event-driven-va-message-queue", "he-thong-do-tre-thap", "timeout-va-tail-latency"]
fulltext: true
---
# Truy tail latency của Kafka tới journal của file system (Allegro, 2024)

**[[allegro]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://blog.allegro.tech/2024/03/kafka-performance-analysis.html)

> Theo Allegro, 2024.

## Bối cảnh
Kafka ở Allegro nhận tới 300.000 message publish và 1 triệu consume mỗi giây. Ở cluster chính, median produce request chỉ vài mili giây nhưng P99 tới 1 giây, P999 tới 3 giây. Metric của broker và hệ điều hành không chỉ ra nguyên nhân.

## Cách truy
1. `tcpdump` cùng công cụ tự viết lấy giờ đến và giờ xong của từng request.
2. Sửa `ext4slower` (eBPF) để biết lần ghi chậm thuộc topic và partition nào.
3. async-profiler cho thấy request chậm mà ghi nhanh là đang đợi lock trên log file, do thread khác đang ghi chậm.
4. Profile on-CPU và off-CPU dẫn tới journal commit của ext4 (`jbd2`): commit chậm thì ghi chậm.

Không cần fork hay sửa Kafka.

## Thay đổi chính
| Phương án | Kết quả |
|---|---|
| Tắt journaling | loại, vì phục hồi sau crash sẽ lâu |
| Đổi chu kỳ commit (1 hoặc 3 giây) | không khác đáng kể |
| `data=writeback` | P999 từ 3 s xuống 800 ms |
| ext4 fast commit | P999 còn 500 ms |
| XFS, cấu hình mặc định | ổn định nhất, chỉ vài đỉnh |

Allegro chuyển mọi broker sang XFS; số produce request vượt SLO 65 ms giảm 82% (2024).

## Vì sao
Một lần ghi chậm giữ lock của log, các request sau cùng partition xếp hàng dù lần ghi của chúng nhanh. Vì vậy dù P999 của riêng lần ghi file dưới 1 ms, latency của request vẫn rất xấu.

## Cái giá
Đổi file system là phải chuyển từng broker. Bài không nêu chi phí của việc đó hay nhược điểm của XFS.

## Bài học cho SWE
- Khi percentile tổng hợp không giải thích được tail latency thì truy từng request (vì một lần chậm hiếm có thể kéo theo nhiều request qua lock).
- Khi nghi layer dưới ứng dụng thì dùng dynamic tracing (vì không phải sửa và deploy lại ứng dụng).

## Liên quan
- [[timeout-va-tail-latency]]
- [[event-driven-va-message-queue]] · [[he-thong-do-tre-thap]]
