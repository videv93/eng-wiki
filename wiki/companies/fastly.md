---
type: "company"
name: "Fastly"
years: "2026–2026"
sources: 1
---
# Fastly

## Mạch tiến hoá
Nguồn duy nhất của Fastly trong wiki là về capacity planning ở edge: mỗi POP chạy lẫn nhiều loại tải trên phần cứng nhiều đời nên không có một con số capacity. Năm 2026 Fastly mô tả mô hình đã chạy production hơn một năm, dùng hệ số Gini của traffic theo khách để dự đoán cache hit, rồi CPU, rồi headroom theo kịch bản; theo Fastly nó chính xác hơn các mô hình ML lớn và còn dẫn tới việc cố ý dồn traffic cho phần cứng cũ [[fastly-2026-gini-edge-capacity]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | Capacity planning POP: hệ số Gini → cache hit → CPU → headroom theo kịch bản; sai số khoảng 5%. | [[fastly-2026-gini-edge-capacity]] |

## Concept liên quan
- [[cache-va-invalidation]]
- [[cdn-va-edge]]
- [[chi-phi-ha-tang]]
- [[hot-partition-va-thundering-herd]]
