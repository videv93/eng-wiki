---
type: concept
name: Query planner và hiệu năng truy vấn
sources: [gocardless-2019-postgres-query-planner, zerodha-2021-working-with-postgresql, render-2024-postgres-stats, neon-2026-cai-thien-do-tin-cay]
---
# Query planner và hiệu năng truy vấn

## Bài toán
Database quan hệ không chạy SQL theo đúng cách nó được viết. **Query planner** chọn một plan (dùng index nào, join kiểu gì: nested loop, merge, hash; dừng sớm khi có `LIMIT` hay không) dựa trên **thống kê** về dữ liệu: số dòng, tỉ lệ null, số giá trị khác nhau (`n_distinct`), giá trị phổ biến, histogram. Thống kê được tính bằng cách **lấy mẫu** và chỉ là ước lượng.

Hệ quả cho hệ đang lớn:
- Một query nhanh hôm qua có thể chậm cả nghìn lần hôm nay **mà không đổi code**, chỉ vì dữ liệu lớn lên hoặc thống kê được tính lại.
- Plan sai không chỉ làm chậm một query: nó quét hàng chục GB, đẩy dữ liệu nóng khỏi cache, kéo chậm cả DB.
- Có index chưa đủ: planner phải *tin* rằng index đó rẻ.

Trang này nói về **plan và thống kê** trong một DB. Chia dữ liệu ra nhiều DB ở [[sharding-va-tach-database]]; chọn loại DB ở [[chon-database-theo-workload]].

## Diễn tiến theo thời gian
- **2019 · GoCardless:** DB Postgres khoảng 2 TB, bảng `payment_transitions` gần nửa tỉ dòng. Query `WHERE payout_id = … ORDER BY id LIMIT 1` đột ngột chậm vì `n_distinct` của `payout_id` bị ước **25.650 thay vì khoảng 3,5 triệu**; planner tưởng mỗi payout có khoảng 2.600 dòng nên chọn quét primary key "để dừng sớm", thực tế quét khoảng 17,5 triệu dòng. Nguyên nhân gốc: `ANALYZE` lấy mẫu theo page, mà các dòng cùng payout nằm cạnh nhau trên đĩa, nên mẫu bị lệch; phải tăng statistics target của cột lên 5.000 mới ổn định. [[gocardless-2019-postgres-query-planner]]
- **2021 · Zerodha:** chỉnh `work_mem` (khoảng 600 MB vì sort/JOIN lớn) và `shared_buffers` dựa trên `EXPLAIN ANALYZE`; theo Zerodha, phần lớn vấn đề của RDBMS là do index và vacuum kém, chưa phải lúc chia shard. [[zerodha-2021-working-with-postgresql]]
- **2021 · GitHub:** khi tách bảng MySQL ra cụm riêng phải gỡ JOIN; join ở phía app đôi khi lại **nhanh hơn** vì planner của MySQL có lúc chọn plan tệ. [[github-2021-partitioning-mysql]]
- **2024 · Render:** query join hai bảng (100 nghìn và 90 triệu dòng) theo `data ->> 'serviceId'` trong cột JSON chạy hàng giờ ở staging. Merge join phải đi qua 87% index trước khi gặp dòng join được; bỏ `LIMIT` thì planner đổi sang hash join + quét toàn bảng. Nguyên nhân: thống kê được tính trên cả object JSON, không trên biểu thức. `CREATE STATISTICS` trên biểu thức làm query gốc chạy dưới 1 ms bằng nested loop. [[render-2024-postgres-stats]]
- **2026 · Neon:** trong đợt sửa độ tin cậy sau hai sự cố, DB Postgres của control plane phải sửa các lần **query plan bị thoái hoá**, chặn tái diễn, và tắt parallel query vì gây lỗi plan. [[neon-2026-cai-thien-do-tin-cay]]

## Các lựa chọn và đánh đổi
| Câu hỏi | Lựa chọn | Ví dụ | Đánh đổi |
|---|---|---|---|
| Sửa một query chậm | Viết lại query (thêm điều kiện WHERE, CTE materialized) | Render 2024 (vá tạm) | Nhanh; không bền, mỗi query mới lại phải vá, mã hoá giả định về dữ liệu vào code |
| | Sửa thông tin cho planner (thống kê) | Render 2024, GoCardless 2019 | Sửa gốc cho mọi query; phải hiểu planner và cách lấy mẫu |
| | Đưa join lên app | GitHub 2021 | Né planner, hợp khi đằng nào cũng tách DB; mất khả năng tối ưu của DB |
| Độ chính xác thống kê | Mặc định (`default_statistics_target = 100`) | Đa số bảng | `ANALYZE` nhanh; có thể ước sai nặng với cột lệch hoặc có tương quan vật lý |
| | Tăng target theo từng cột | GoCardless 2019 (5.000) | Ước chuẩn hơn; `ANALYZE` lâu hơn, khoá chặn `ALTER TABLE`, **upgrade major phải analyze lại lâu hơn** |
| | Thống kê mở rộng trên biểu thức / cột tương quan | Render 2024 | Đúng chỗ planner cần; phải biết tạo, thêm chi phí khi analyze |
| Dữ liệu đa dạng trong một bảng | Giữ một bảng, vặn thống kê | GoCardless 2019 | Ít thay đổi schema; planner vẫn dễ chọn sai |
| | Partition theo loại/thời gian | (GoCardless gợi ý) | Ít plan ứng viên, khó chọn sai; thêm độ phức tạp vận hành |
| Tính năng planner rủi ro | Bật (parallel query) | Mặc định Postgres | Nhanh cho query lớn; có thể sinh plan lỗi |
| | Tắt cho hệ cần ổn định | Neon 2026 (control plane) | Dễ đoán hơn; mất tốc độ cho query lớn |

## Quy tắc rút ra
1. Query chậm mà cấu trúc đơn giản, có index, có `LIMIT`: **nghi thống kê trước**, không nghi index. [[render-2024-postgres-stats]] [[gocardless-2019-postgres-query-planner]]
2. **`ORDER BY … LIMIT` là chỗ planner dễ đánh cược sai nhất**: plan "dừng sớm" được giảm chi phí theo số dòng ước tính; ước sai một bậc là chọn quét cả bảng. Thử cả phiên bản có và không có `LIMIT`. [[gocardless-2019-postgres-query-planner]] [[render-2024-postgres-stats]]
3. Giả định "phân bố đều" của planner gãy khi dữ liệu **tương quan với thứ tự vật lý hoặc thứ tự index** (ID tăng dần, ghi theo lô, tiền tố theo loại). [[gocardless-2019-postgres-query-planner]] [[render-2024-postgres-stats]]
4. Index trên biểu thức (JSON, hàm) không tự kéo theo thống kê trên biểu thức đó; phải tạo riêng. [[render-2024-postgres-stats]]
5. Biết hình dạng dữ liệu bằng con số (đếm, phân bố) trước khi đọc plan; vẽ tay cách join chạy. [[render-2024-postgres-stats]] [[gocardless-2019-postgres-query-planner]]
6. Vá query cho chạy là bước tạm; tìm vì sao planner sai là bước sửa. [[render-2024-postgres-stats]]
7. Thống kê là **trạng thái vận hành**: nâng major version Postgres xoá thống kê, nên thời gian `ANALYZE` nằm trong thời gian downtime của upgrade. [[gocardless-2019-postgres-query-planner]]
8. Tinh chỉnh dựa trên `EXPLAIN ANALYZE` và vệ sinh index/vacuum đi trước chuyện chia shard. [[zerodha-2021-working-with-postgresql]]
9. Với DB làm nền cho hệ khác (control plane), plan thoái hoá là một loại sự cố; cần chặn tái diễn, không chỉ sửa lần đó. [[neon-2026-cai-thien-do-tin-cay]]

## Câu hỏi mở
- Chưa có nguồn kể cách **phát hiện sớm** plan thoái hoá ở production (theo dõi plan theo thời gian, `auto_explain`, `pg_stat_statements`, so sánh plan sau `ANALYZE`) hay cách ghim plan (plan hint, `pg_hint_plan`).
- Các nguồn đều là Postgres (MySQL chỉ có một câu ở GitHub 2021); chưa có nguồn đối chiếu planner của MySQL, hay của DB phân tán (CockroachDB, Vitess) khi phải chọn plan xuyên shard.
- GoCardless 2019 gợi ý partition để planner ít chọn sai nhưng không kể đã làm hay chưa.
- Liên hệ: [[sharding-va-tach-database]] (tách DB như lựa chọn sau cùng), [[migration-khong-downtime]] (upgrade major và thống kê), [[su-co-va-postmortem]] (plan thoái hoá là nguyên nhân sự cố), [[chon-database-theo-workload]].
