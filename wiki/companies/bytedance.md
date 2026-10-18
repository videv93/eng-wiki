---
type: "company"
name: "ByteDance"
years: "2022–2024"
sources: 2
---
# ByteDance

## Mạch tiến hoá
ByteDance đưa Go vào năm 2014 cho push service giữ nhiều kết nối, rồi để Go lan ra bằng framework chung: Kite (RPC) và Ginex (HTTP) năm 2016. Kite gắn chặt Thrift nên từ nửa sau 2019 họ viết lại thành **Kitex** cùng thư viện mạng Netpoll; tới 9/2021 hơn 30.000 microservice chạy Kitex, và bộ middleware được mở mã nguồn thành CloudWeGo theo nguyên tắc một bộ code cho trong và ngoài [[bytedance-2022-cloudwego-middleware]]. Bài 2024 tổng kết tối ưu cả chuỗi của một RPC: codec sinh code rồi JIT, mạng zero-copy, bộ nhớ chia sẻ tới sidecar mesh, pod affinity để biến gọi khác máy thành cùng máy, tune GC và hiểu đúng giới hạn CPU của container [[bytedance-2024-kitex-performance]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2014 | 2. Tăng trưởng | Go cho push service (2014), Kite/Ginex (2016); viết lại thành Kitex + Netpoll từ 2019, nội bộ 10/2020, hơn 30.000 microservice (9/2021); mở mã nguồn CloudWeGo. | [[bytedance-2022-cloudwego-middleware]] |
| 2019 | 3. Quy mô lớn | Tối ưu Kitex 2019–2023: FastThrift/JIT (codec 3,58% → 0,78% CPU), Netpoll, ShmIPC tới sidecar, pod affinity, gctuner, CPU throttling của cgroup. | [[bytedance-2024-kitex-performance]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[doi-ngon-ngu-va-runtime]]
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
