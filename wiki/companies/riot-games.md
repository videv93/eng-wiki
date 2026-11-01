---
type: "company"
name: "Riot Games"
years: "2015–2021"
sources: 7
---
# Riot Games

## Mạch tiến hoá
Chat League of Legends (2015): cluster Erlang theo region, mỗi node tự trị, bảng định tuyến nhân bản trong Mnesia và tự lành sau netsplit; viết lại 10% phần nóng bằng C [[riotgames-2015-chat-phan-2-servers]]. Kho dữ liệu chuyển từ MySQL (chỉ scale dọc, SPOF, migration cần downtime) sang Riak đặt ngay trên máy chat, giải xung đột bằng CRDT [[riotgames-2015-chat-phan-3-persistence]]. Năm 2021, Riot kể pipeline build/test/deploy của Legends of Runeterra, nơi chi phí một build hỏng đẩy việc kiểm tra xuống từng nhánh [[riotgames-2021-runeterra-cicd]]. Về bảo mật, từ khoảng 2013 tới 2017 đội bảo mật bỏ vai người gác cổng, chuẩn hoá qua RFC và tự động hoá ownership trên AWS; bản đầu của công cụ tự tắt instance đã gây suy giảm production [[riotgames-2017-evolution-of-security]]. Về độ tin cậy, khoảng 2018 fault injection tự động được dùng để cứu cluster Redis của Riot API rồi chạy thường trực ở production [[riotgames-2019-fault-injection-testing]]; trước khi VALORANT ra mắt (6/2020), nền tảng microservice được load test tới 2 triệu người chơi giả lập mỗi shard [[riotgames-2020-load-test-valorant]]. Năm 2016, client mới của League có pipeline test nhiều tầng với bước Last Known Good và quy tắc điều tra mọi test hỏng ngay [[riotgames-2016-test-pipeline-league-client]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2013 | 4. Điều chỉnh | Đội bảo mật từ gác cổng sang feedback-driven: RFC, security champion; công cụ ownership EC2 (Cloud Inquisitor) lần đầu gây incident cho League (bài 2017). | [[riotgames-2017-evolution-of-security]] |
| 2015 | 3. Quy mô lớn | Server chat: Erlang + C, Mnesia nhân bản, tự lành sau netsplit; khoảng 1 tỷ event/ngày, năm số 9. | [[riotgames-2015-chat-phan-2-servers]] |
| 2015 | 3. Quy mô lớn | Lưu trữ chat: MySQL (primary/backup/ETL) sang Riak co-locate, CRDT; một nửa người chơi đã chuyển cuối 2015. | [[riotgames-2015-chat-phan-3-persistence]] |
| 2016 | 3. Quy mô lớn | Test pipeline cho League client update: staging suite cho flaky test, ghép plugin mới với bản Last Known Good, test về repo của plugin. | [[riotgames-2016-test-pipeline-league-client]] |
| 2018 | 3. Quy mô lớn | Redis của rate limiter vào rCluster sập toàn bộ; fault injection tự động tìm lỗi IP tái dùng và leader election treo, rồi chạy 100 test/ngày ở production (bài 2019). | [[riotgames-2019-fault-injection-testing]] |
| 2020 | 3. Quy mô lớn | VALORANT: harness Go giả lập 2 triệu người chơi mỗi shard; dữ liệu chia theo service rồi 64 bảng theo hash. | [[riotgames-2020-load-test-valorant]] |
| 2021 | 2. Tăng trưởng | CI/CD của Legends of Runeterra: nhánh phân cấp, môi trường test theo nhánh, build plan theo hash, Iteration vs Merge Readiness; 50 dependency ≈ 60% tin cậy. | [[riotgames-2021-runeterra-cicd]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[giao-dich-phan-tan]]
- [[kiem-thu-do-tin-cay]]
- [[load-test-va-capacity]]
- [[nen-tang-noi-bo-cho-service]]
- [[realtime-va-fan-out]]
- [[sharding-va-tach-database]]
- [[tu-dong-hoa-van-hanh]]
