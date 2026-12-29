---
type: "company"
name: "ByteDance"
years: "2021–2024"
sources: 5
---
# ByteDance

## Mạch tiến hoá
ByteDance đưa Go vào năm 2014 cho push service giữ nhiều kết nối, rồi để Go lan ra bằng framework chung: Kite (RPC) và Ginex (HTTP) năm 2016. Kite gắn chặt Thrift nên từ nửa sau 2019 họ viết lại thành **Kitex** cùng thư viện network Netpoll; tới 9/2021 hơn 30.000 microservice chạy Kitex, và bộ middleware được open source thành CloudWeGo theo nguyên tắc một bộ code cho trong và ngoài [[bytedance-2022-cloudwego-middleware]]. Bài 2024 tổng kết tối ưu cả chuỗi của một RPC: codec sinh code rồi JIT, network zero-copy, bộ nhớ chia sẻ tới sidecar mesh, pod affinity để biến gọi khác máy thành cùng máy, tune GC và hiểu đúng giới hạn CPU của container [[bytedance-2024-kitex-performance]]. Phía HTTP đi cùng đường: lớp bọc Gin được thay bằng Hertz trên Netpoll năm 2021, tới 2022 chạy hơn 10.000 service [[bytedance-2022-hertz-http-framework]]. Bài tổng kết một năm open source Kitex (2022) kể lại vì sao framework RPC đầu tiên phải thay sau ba năm và cách tách lõi khỏi phần gắn với hạ tầng nội bộ để open source mà vẫn dùng một codebase [[bytedance-2022-kitex-thong-nhat-open-source]]. Bài 2021 về Kitex cho thấy TP99 xấu là do scheduler của Go, và serialize chậm là do cấp phát bộ nhớ [[bytedance-2021-kitex-netpoll-serialization]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2014 | 2. Tăng trưởng | Go cho push service (2014), Kite/Ginex (2016); viết lại thành Kitex + Netpoll từ 2019, nội bộ 10/2020, hơn 30.000 microservice (9/2021); open source CloudWeGo. | [[bytedance-2022-cloudwego-middleware]] |
| 2019 | 3. Quy mô lớn | Tối ưu Kitex 2019–2023: FastThrift/JIT (codec 3,58% → 0,78% CPU), Netpoll, ShmIPC tới sidecar, pod affinity, gctuner, CPU throttling của cgroup. | [[bytedance-2024-kitex-performance]] |
| 2021 | 3. Quy mô lớn | Framework HTTP: lớp bọc Gin → Hertz trên Netpoll (1.0 nội bộ 7/2021); hơn 10.000 service, đỉnh hơn 40 triệu QPS (2022); đã open source. | [[bytedance-2022-hertz-http-framework]] |
| 2021 | 3. Quy mô lớn | Kitex: nhường goroutine trước `epoll_wait`, tính trước kích thước message Thrift. | [[bytedance-2021-kitex-netpoll-serialization]] |
| 2022 | 3. Quy mô lớn | Một năm open source Kitex: Kite (2016) → Kitex (2019, hơn 10.000 service cuối 2020); Core/Tool/extension nội bộ, open source 7/2021 với cùng codebase. | [[bytedance-2022-kitex-thong-nhat-open-source]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[doi-ngon-ngu-va-runtime]]
- [[he-thong-do-tre-thap]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[rpc-va-schema-evolution]]
