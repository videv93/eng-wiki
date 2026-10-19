---
type: "company"
name: "Together AI"
years: "2026–2026"
sources: 2
---
# Together AI

## Mạch tiến hoá
Nhà cung cấp hạ tầng chạy model mở. Hai nguồn trong wiki (2026) đều là bài mô tả tính năng của chính họ cho Dedicated Model Inference: autoscaling theo metric của engine, với thí nghiệm cho thấy trên cùng tải chỉ tín hiệu in-flight scale được còn TTFT và GPU utilization trông khoẻ khi hệ đã bão hoà [[togetherai-2026-autoscaling-llm-inference]]; và rollout đổi model theo canary với thứ tự capacity/traffic cố định trong mỗi bậc, metric gate so với source, dừng chờ người khi gate hỏng [[togetherai-2026-canary-rollout-model]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Autoscaling LLM inference: vòng tỉ lệ, cửa sổ lên ngắn/xuống dài; chỉ in-flight scale được trong thí nghiệm (bài 7/2026). | [[togetherai-2026-autoscaling-llm-inference]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Canary đổi model: scale target → health gate → dời traffic → drain → metric gate; bắt hồi quy p95 137% ở 10% (bài 9/2026). | [[togetherai-2026-canary-rollout-model]] |

## Concept liên quan
- [[deploy-va-release-an-toan]]
- [[ha-tang-llm-inference]]
- [[tu-dong-hoa-van-hanh]]
