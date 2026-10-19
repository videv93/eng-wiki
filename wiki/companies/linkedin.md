---
type: "company"
name: "LinkedIn"
years: "2014–2020"
sources: 9
---
# LinkedIn

## Mạch tiến hoá
Voyager-API là monolith API cho web và mobile (400+ kỹ sư, gần 300 service phía dưới). Thay vì tách microservice, LinkedIn chạy cùng một codebase thành nhiều cụm theo product vertical để cô lập lỗi [[linkedin-2017-multi-cluster-monolith]]. Ở mảng search, họ đi chiều gộp: ba mid-tier federation (2012–2014) được gộp thành một trong 2015–2018, migrate có parity check; đổi lại service gộp thành monolith mới [[linkedin-2018-search-federation]]. Ở phía vận hành, từ đầu 2017 LinkedIn tự động hoá lịch trực cho app flagship hơn 600 engineer và gắn on-call vào đánh giá năng lực [[linkedin-2018-project-star-on-call]]. Ở phía dữ liệu, năm 2019 LinkedIn chuyển giám sát pipeline ingest vào Hadoop từ trạng thái pass/fail của job sang lag, độ đầy đủ và độ sẵn sàng theo dataset, kèm tự khắc phục [[linkedin-2019-data-pipeline-monitoring]]. Trước đó, năm 2014 LinkedIn đã thay hẳn stack search đắp dần trên Lucene bằng Galene, một framework thống nhất với index dựng offline trên Hadoop [[linkedin-2014-galene]]; bài 2018 về federation là bước gộp tiếp ở tầng giữa. Ở mảng quan sát, năm 2015 họ dựng call graph realtime từ tracing phân tán, gắn trang khởi phát vào trace để tìm nguyên nhân gốc và tính chi phí theo trang [[linkedin-2015-real-time-distributed-tracing]]. Năm 2014, Jay Kreps (khi đó ở LinkedIn) đặt tên kiến trúc kappa: thay vì giữ cả Hadoop lẫn Storm cho cùng kết quả, xử lý lại bằng cách chạy lại job stream từ đầu log Kafka [[linkedin-2014-questioning-lambda]]. Phân quyền giữa các service (2019) dùng ACL tập trung nhưng thực thi trong bộ nhớ từng service để không thêm network call [[linkedin-2019-authorization-quy-mo]]. Nền tảng thí nghiệm cũng đi từ thủ công tới tập trung: năm 2009 bucket người dùng được chia bằng email giữa các chủ test, khoảng 2010 thiết kế lại thành T-REX với ramp không cần đổi code, tới 2020 chạy 41.000 test cùng lúc [[linkedin-2020-t-rex-experimentation]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2009 | 2. Tăng trưởng | Thí nghiệm A/B: từ bucket `member_id mod 1000` xin qua email sang nền tảng T-REX tập trung (khoảng 2010), evaluate cục bộ có cache (2013); 41.000 test cùng lúc năm 2020. | [[linkedin-2020-t-rex-experimentation]] |
| 2013–2014 | 3. Quy mô lớn | Galene: bỏ các lớp đắp trên Lucene (Sensei, Zoie...), index dựng offline trên Hadoop + live update theo field, static rank; typeahead nhanh gấp đôi với một phần ba phần cứng. | [[linkedin-2014-galene]] |
| 2014 | 3. Quy mô lớn | Jay Kreps (O'Reilly): phản biện lambda, đề xuất kappa (một hệ stream, xử lý lại bằng job thứ hai từ đầu log Kafka); LinkedIn giữ hơn 1 PB Kafka online. | [[linkedin-2014-questioning-lambda]] |
| 2015 | 4. Điều chỉnh | Gộp ba mid-tier search/typeahead về một, workflow theo vertical; parity check; QPS 16K → 8K. | [[linkedin-2018-search-federation]] |
| 2015 | 3. Quy mô lớn | inCapacity: call graph realtime từ trace (Samza/Kafka), pagekey, self-latency, tìm nguyên nhân gốc tự động, chi phí và capacity theo trang. | [[linkedin-2015-real-time-distributed-tracing]] |
| 2017 | 3. Quy mô lớn | Multi-clustering Voyager-API theo vertical; fan-out tới service phía dưới giảm còn 35%. | [[linkedin-2017-multi-cluster-monolith]] |
| 2017 | 3. Quy mô lớn | Project STAR*: lịch trực app flagship (600+ engineer) sinh tự động từ commit, on-call tính vào đánh giá. | [[linkedin-2018-project-star-on-call]] |
| 2019 | 3. Quy mô lớn | Giám sát pipeline ingest Hadoop: sự kiện Gobblin, lag/loss/availability theo dataset, tương quan alert và auto-remediation bằng Nurse. | [[linkedin-2019-data-pipeline-monitoring]] |
| 2019 | 3. Quy mô lớn | ACL giữa hơn 700 microservice: client giữ ACL trong bộ nhớ, làm mới định kỳ, CDC xoá cache, log mọi lần check qua Kafka. | [[linkedin-2019-authorization-quy-mo]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[monolith-va-microservices]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[thu-nghiem-ab-va-experimentation]]
- [[tracing-phan-tan]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
