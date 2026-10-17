---
type: "company"
name: "Riot Games"
years: "2015–2015"
sources: 2
---
# Riot Games

## Mạch tiến hoá
Chat League of Legends (2015): cụm Erlang theo region, mỗi node tự trị, bảng định tuyến nhân bản trong Mnesia và tự lành sau netsplit; viết lại 10% phần nóng bằng C [[riotgames-2015-chat-phan-2-servers]]. Kho dữ liệu chuyển từ MySQL (chỉ scale dọc, SPOF, migration cần downtime) sang Riak đặt ngay trên máy chat, giải xung đột bằng CRDT [[riotgames-2015-chat-phan-3-persistence]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2015 | 3. Quy mô lớn | Server chat: Erlang + C, Mnesia nhân bản, tự lành sau netsplit; khoảng 1 tỷ event/ngày, năm số 9. | [[riotgames-2015-chat-phan-2-servers]] |
| 2015 | 3. Quy mô lớn | Lưu trữ chat: MySQL (primary/backup/ETL) sang Riak co-locate, CRDT; một nửa người chơi đã chuyển cuối 2015. | [[riotgames-2015-chat-phan-3-persistence]] |

## Concept liên quan
- [[chon-database-theo-workload]]
- [[do-tin-cay-va-multi-region]]
- [[giao-dich-phan-tan]]
- [[realtime-va-fan-out]]
- [[tu-dong-hoa-van-hanh]]
