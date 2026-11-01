---
type: "source"
company: "Inngest"
year: 2026
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki   # không có trong sheet; phần 1 của series mà sheet trỏ phần 2
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.inngest.com/blog/migration-to-foundationdb-part-1"
tags: "Queue, Valkey, FoundationDB, Multi-tenant, Quyết định công nghệ"
concepts: ["chon-database-theo-workload", "hot-partition-va-thundering-herd", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# Our Migration to FoundationDB, Part 1

**[[inngest]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.inngest.com/blog/migration-to-foundationdb-part-1)

> Phần 1 (vì sao và chọn thế nào). Phần 2 (thiết kế shard): [[inngest-2026-migrate-foundationdb]]. Phần 3 (rollout, benchmark) chưa đăng khi wiki đọc (URL trả 404).

## Bối cảnh
- **Queue** của Inngest quyết định job nào chạy tiếp, cho account nào, trên executor nào; mọi lần chạy function đều đi qua nó, và nó phải giữ công bằng giữa các tenant. Hiện chạy nhiều shard queue tách theo bậc giá (free, self-serve, enterprise) cộng shard nội bộ (cron, debounce).
- **Vấn đề với Valkey** (Redis đổi giấy phép, chạy trong RAM):
  - **hết RAM là cả cluster sập**, không chỉ tenant gây ra; khi đó mọi function dừng và hệ phụ thuộc cũng ùn theo;
  - độ bền chỉ tốt bằng cấu hình replication và persistence; mất điện hay hỏng node sai chỗ có thể **mất dữ liệu**, nghĩa là queue "quên" một lần chạy;
  - khôi phục phụ thuộc vào việc đưa một cluster single-threaded stateful về nhất quán, không phải tốc độ failover;
  - **single-threaded** nên mỗi lần chỉ xem được một phần account, function, item; không bảo đảm được công bằng, và mỗi tính năng thêm (công bằng, quan sát) lại làm chậm thêm.

## Đã thử trước khi đổi DB (khoảng 2 năm)
- **Shard ngang:** nhóm executor theo bậc giá, lease shard, autoscale theo operator. Nhưng gán shard vẫn tĩnh và làm tay; thêm năng lực là dựng tay cluster Valkey mới.
- **Constraint API:** tách việc thực thi giới hạn (concurrency, throttle) ra một service riêng.
- **Key queue v1, v2:** công bằng theo key để tenant ồn không bỏ đói tenant khác. Cả hai đều vướng hiệu năng của DB bên dưới.
- Theo Inngest: liên tục đụng cùng một bức tường từ nhiều hướng, đến lúc đó **là bài toán storage engine, không còn là bài toán queue**.

## Tiêu chí, rồi mới chọn
1. Đúng trong điều kiện thật: công bằng nhiều tầng, thứ tự chặt khi cần;
2. scale ngang hoàn toàn (thêm đĩa và compute, không dựng shard tay);
3. cách ly noisy neighbor;
4. chi phí vận hành thấp;
5. **rollout an toàn, quay lui được giữa chừng**.

Quy trình chung họ nêu: hiểu yêu cầu và nguồn gốc của chúng, lấy số liệu production hiện tại và quy mô dự kiến, rồi mới so giải pháp; loại thứ không giải đúng vấn đề hoặc làm quá tay so với thời gian dùng dự kiến.

## Vì sao FoundationDB
- ACID và **ghi xuống đĩa khi commit** nên giải luôn khoảng trống về độ bền;
- dữ liệu trên đĩa nên backlog 10 hay 10 triệu item không còn là vấn đề RAM; tenant bão hoà không kéo sập cả cluster;
- multi-threaded, scale ngang bằng cách thêm phần cứng;
- read path tách khỏi write path, nên đọc cho quan sát không tranh với ghi;
- đã được kiểm chứng ở quy mô lớn hơn nhiều (Apple CloudKit, metadata của Snowflake). Họ tham khảo paper CloudKit, QuiCK.
- Đánh đổi: mô hình vận hành khác hẳn họ Redis, có đường cong học riêng.

## Kế hoạch
- Mỗi bậc giá một cluster FDB, cộng một cluster cho metadata và định tuyến. Account gom vào logical shard được **gán tự động**. Enterprise có thể có shard riêng mà không phải dựng cluster vật lý.
- **Rollout theo bậc:** Hobby trước, rồi self-serve, enterprise cuối. Trong mỗi bậc mở cho từng nhóm account, theo dõi rồi mới mở rộng. Lúc viết đang ở giai đoạn benchmark và test rollout trên account nội bộ.

## Bài học cho SWE
- **Biết khi nào đã đụng trần** của một kho dữ liệu: nhiều lần tối ưu đều vướng cùng một gốc thì đó là lúc đổi engine ([[chon-database-theo-workload]]).
- Với hệ multi-tenant, **"một tenant làm sập cả cluster"** (OOM) là lỗi thiết kế cần loại bỏ ([[hot-partition-va-thundering-herd]]).
- Viết tiêu chí trước khi so giải pháp, và coi "quay lui được giữa rollout" là tiêu chí ngang hiệu năng.
- Rollout bắt đầu từ khách ít rủi ro nhất (gói miễn phí).

## Liên quan
- [[chon-database-theo-workload]]
- [[hot-partition-va-thundering-herd]]
- [[multi-tenancy-va-co-lap-tenant]]
- Cùng công ty: [[inngest-2026-migrate-foundationdb]]
