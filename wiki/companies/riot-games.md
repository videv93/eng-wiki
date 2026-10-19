---
type: "company"
name: "Riot Games"
years: "2015–2021"
sources: 3
---
# Riot Games

## Mạch tiến hoá
Chat League of Legends (2015): cụm Erlang theo region, mỗi node tự trị, bảng định tuyến nhân bản trong Mnesia và tự lành sau netsplit; viết lại 10% phần nóng bằng C [[riotgames-2015-chat-phan-2-servers]]. Kho dữ liệu chuyển từ MySQL (chỉ scale dọc, SPOF, migration cần downtime) sang Riak đặt ngay trên máy chat, giải xung đột bằng CRDT [[riotgames-2015-chat-phan-3-persistence]]. Năm 2021, Riot kể pipeline build/test/deploy của Legends of Runeterra, nơi chi phí một build hỏng đẩy việc kiểm tra xuống từng nhánh [[riotgames-2021-runeterra-cicd]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 3. Quy mô lớn | Server chat: Erlang + C, Mnesia nhân bản, tự lành sau netsplit; khoảng 1 tỷ event/ngày, năm số 9. | [[riotgames-2015-chat-phan-2-servers]] |
| 2015 | 3. Quy mô lớn | Lưu trữ chat: MySQL (primary/backup/ETL) sang Riak co-locate, CRDT; một nửa người chơi đã chuyển cuối 2015. | [[riotgames-2015-chat-phan-3-persistence]] |
| 2021 | 2. Tăng trưởng | CI/CD của Legends of Runeterra: nhánh phân cấp, môi trường test theo nhánh, build plan theo hash, Iteration vs Merge Readiness; 50 dependency ≈ 60% tin cậy. | [[riotgames-2021-runeterra-cicd]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[giao-dich-phan-tan]]
- [[nen-tang-noi-bo-cho-service]]
- [[realtime-va-fan-out]]
- [[tu-dong-hoa-van-hanh]]
