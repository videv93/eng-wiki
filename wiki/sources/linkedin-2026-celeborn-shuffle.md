---
type: "source"
company: "LinkedIn"
year: 2026
year_note: "Ngày trên trang: 2026-10-14."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/infrastructure/scaling-spark-and-flink-shuffle-at-linkedin-with-apache-celeborn"
tags: "Spark, Flink, Shuffle, Celeborn, Magnet, NVMe, Kubernetes"
concepts: ["pipeline-du-lieu-va-analytics", "stream-processing", "chi-phi-ha-tang", "tach-compute-va-storage"]
fulltext: true
---
# Tách shuffle khỏi máy tính toán bằng Celeborn, cho cả Spark lẫn Flink (LinkedIn, 2026)

**[[linkedin]] · 2026 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/scaling-spark-and-flink-shuffle-at-linkedin-with-apache-celeborn)

> Số liệu là theo LinkedIn, 2026; mốc so sánh là Magnet, hệ shuffle trước đó.

## Bối cảnh
Spark ở LinkedIn chạy hơn 300.000 job mỗi ngày. Shuffle là bước chia lại dữ liệu giữa map và reduce, đọc ghi rất nhiều.

- Bản gốc: mỗi map ghi ra đĩa máy mình, reduce đi gom từng mảnh, tới M × R mảnh.
- Magnet: map đẩy mảnh tới một dịch vụ gộp, reduce đọc file lớn. Nhanh hơn, nhưng dữ liệu vẫn nằm trên máy tính toán.

## Vì sao phải tách
- Máy hỏng hay bảo trì là mất dữ liệu shuffle, cả stage phải tính lại.
- Dịch vụ shuffle chung process với NodeManager, nên hai bên giành CPU, RAM, và có thể cùng chết vì OOM.
- Máy nào cũng phải có đủ đĩa cho lúc cao nhất, dù thường không dùng tới.

## Celeborn
Map đẩy dữ liệu tới một nhóm worker riêng, worker gom theo reducer, reduce đọc thẳng từ đó. Master là nhóm Raft 5 node trải trên nhiều AZ. Spark và Flink đổi sang bằng cấu hình, không sửa code.

LinkedIn thêm vào:
1. **Bản sao theo topology:** hai bản không nằm cùng vùng lỗi. Bảo trì mỗi lần chỉ một AZ.
2. **Tránh máy sắp bảo trì:** worker sắp dừng vẫn phục vụ đọc nhưng nhận ít dữ liệu mới. Số task lỗi giảm 20 lần.
3. **Loại worker theo so sánh với cả đội**, bên cạnh ngưỡng cứng của từng máy.
4. **NVMe và network 100 Gbps**, hợp với kiểu đọc ghi tuần tự. Thời gian shuffle giảm 40%.
5. **ZSTD thay LZ4**, bớt khoảng 35% số máy cần.

## Kết quả
| | Magnet | Celeborn |
|---|---|---|
| Lỗi fetch mỗi ngày | khoảng 750 | khoảng 20 |
| Thời gian chạy ứng dụng | mốc | giảm khoảng 14% |
| Chi phí tính toán | mốc | giảm khoảng 10% |

Với Flink, backfill nhiều ngày xong trong vài giờ. Nhờ đó các pipeline bỏ được đường Spark riêng cho dữ liệu lịch sử, chỉ còn **một** cách tính cho cả hai.

## Cái giá
Shuffle thành một service dùng chung mang dữ liệu nhạy cảm, nên phải thêm xác thực, phân quyền theo ứng dụng, TLS và mã hoá trên đĩa. LinkedIn cũng đang giữ một bản fork, và muốn theo kịp bản open source nhanh hơn.

## Bài học cho SWE
- Khi dữ liệu tạm làm việc tính toán khó dời thì tách nó ra service riêng (vì khi đó máy tính toán hỏng hay bảo trì không kéo theo tính lại).
- Khi biết trước lịch bảo trì thì đưa nó vào quyết định đặt dữ liệu (vì ghi lên máy sắp dừng là công bỏ đi).

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[stream-processing]] · [[chi-phi-ha-tang]] · [[tach-compute-va-storage]]
- [[uber-2020-kappa-backfill-hive]] (cũng bỏ đường batch riêng) · [[linkedin-2026-hdfs-block-placement]] (đặt dữ liệu theo lịch bảo trì)
