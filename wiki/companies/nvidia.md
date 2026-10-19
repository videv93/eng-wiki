---
type: "company"
name: "NVIDIA"
years: "2026–2026"
sources: 2
---
# NVIDIA

## Mạch tiến hoá
Hai nguồn của NVIDIA (2026) đều về phục vụ LLM trên Kubernetes với Dynamo, đều là bài nhà cung cấp tự đo. Đầu tiên là rút ngắn cold start bằng checkpoint/restore (CRIU + `cuda-checkpoint`), bỏ KV cache khỏi checkpoint, tăng tốc CRIU và tách weight sang GPU Memory Service [[nvidia-2026-dynamo-snapshot-khoi-dong-nhanh]]. Sau đó dùng chính GPU Memory Service để giữ một engine dự phòng trên cùng GPU dùng chung weight, phục hồi lỗi process trong 7,3 giây thay vì 283 giây [[nvidia-2026-dynamo-shadow-engine]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Dynamo Snapshot: checkpoint/restore worker inference; restore CRIU gpt-oss-120b 119 → 15 giây, start nhanh hơn 21 lần (bài 5/2026). | [[nvidia-2026-dynamo-snapshot-khoi-dong-nhanh]] |
| 2026 | 3. Quy mô lớn | (Nhà cung cấp) Shadow engine: standby trên cùng GPU dùng chung weight, bầu active bằng flock; 283 → 7,3 giây (bài 8/2026). | [[nvidia-2026-dynamo-shadow-engine]] |

## Concept liên quan
- [[failover-va-replica]]
- [[ha-tang-llm-inference]]
- [[tu-dong-hoa-van-hanh]]
