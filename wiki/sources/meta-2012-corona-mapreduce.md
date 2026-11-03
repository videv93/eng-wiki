---
type: "source"
company: "Meta"
year: 2012
year_note: "Ngày đăng 2012-11-08 (trong URL); Corona chạy toàn bộ production từ giữa 2012. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2012/11/08/core-infra/under-the-hood-scheduling-mapreduce-jobs-more-efficiently-with-corona/"
tags: "Corona, Hadoop MapReduce, Job tracker, Cluster manager, Push-based scheduling, Fair-share scheduling, Pool group, Staged rollout, Hive"
concepts: ["pipeline-du-lieu-va-analytics", "multi-tenancy-va-co-lap-tenant", "migration-khong-downtime"]
fulltext: true
---
# Under the Hood: Scheduling MapReduce jobs more efficiently with Corona (2012)

**[[meta]] · 2012 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2012/11/08/core-infra/under-the-hood-scheduling-mapreduce-jobs-more-efficiently-with-corona/)

> Số liệu là "theo Facebook", năm 2012. Workload chủ yếu là query [[meta-2009-hive]].

## Bối cảnh
- Warehouse nhận hơn nửa PB dữ liệu mới mỗi ngày, chạy hơn 60.000 query Hive mỗi ngày; cluster lớn nhất hơn 100 PB, tăng 2.500 lần trong bốn năm. Đầu 2011, scheduler của Hadoop MapReduce chạm giới hạn ở bốn điểm:
  - Job tracker vừa quản lý tài nguyên cluster vừa schedule mọi job; lúc tải đỉnh, overhead scheduling làm utilization tụt mạnh.
  - Scheduling kiểu pull: task tracker chỉ nhận task qua heartbeat định kỳ, nên job nhỏ luôn chờ một khoảng cố định.
  - Slot map/reduce cố định theo config, workload không khớp thì slot bỏ phí, và ứng dụng không phải MapReduce khó chạy.
  - Nâng cấp job tracker phải kill mọi job đang chạy.
- Facebook có xét YARN nhưng thấy nhiều chỗ không tương thích với bản HDFS của mình, sửa thì tốn thời gian và rủi ro.

## Thay đổi chính
- **Tách quản lý tài nguyên khỏi điều phối job:**
1. Cluster manager chỉ theo dõi node và tài nguyên trống, không theo dõi tiến độ job.
2. Mỗi job có job tracker riêng, chạy chung process với client (job nhỏ) hoặc thành process riêng trong cluster (job lớn).
3. Job tracker gửi resource request; cluster manager push resource grant về.
4. Job tracker tạo task và push xuống task tracker, không qua heartbeat.
- **Fair-share mới với pool group:** scheduler nhìn snapshot toàn cluster; mỗi team nhận một pool group và tự chia các pool bên trong.
- **Rollout theo team:** chia node thành hai cluster, cũ và Corona; một Hive hook route query theo team. Ba bước: 500 node cho early adopter; chuyển workload không quan trọng kèm capacity (ở 1.000 node lộ bug làm chậm scheduler, sửa không gây gián đoạn); chuyển workload quan trọng, cluster cũ còn 60 node rồi bỏ hook. Cả quá trình khoảng ba tháng, xong giữa 2012.

## Vì sao
- Cluster manager không giữ state tiến độ nên quyết định schedule nhanh; job tracker chỉ lo một job nên code đơn giản. Push thay heartbeat bỏ khoảng chờ cố định.
- Kết quả: thời gian refill slot ở production từ khoảng 66 xuống 55 giây (benchmark trên cluster mô phỏng: 10 giây xuống 600 ms); utilization trên cluster mô phỏng từ tối đa 70% lên hơn 95%; độ bất công giảm từ 14,3% xuống 3,6%; một job đo latency chạy mỗi bốn phút giảm từ 50 xuống 25 giây.
- Scheduling theo CPU, memory, disk thay slot và nâng cấp online mới đang thử nghiệm. Bài không nêu cái giá của hai cluster song song trong ba tháng.

## Bài học cho SWE
- Khi một coordinator vừa giữ tài nguyên vừa theo dõi từng job thì tách thành cluster manager không state tiến độ và một tracker mỗi job, vì phần schedule mới là bottleneck lúc tải đỉnh.
- Khi thay scheduler cho workload đã gắn với team thì chạy hai cluster song song và route theo team, vì lỗi lộ ra ở quy mô trung gian vẫn sửa được mà không chạm workload quan trọng.

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[multi-tenancy-va-co-lap-tenant]] · [[migration-khong-downtime]]
- [[meta-2012-hdfs-avatarnode]] · [[meta-2014-data-warehouse-300-pb]]
