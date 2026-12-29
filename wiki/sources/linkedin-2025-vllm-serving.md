---
type: "source"
company: "LinkedIn"
year: 2025
year_note: "Ngày đăng trong metadata: 26/8/2025."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/ai/how-we-leveraged-vllm-to-power-our-genai-applications"
tags: "vLLM, LLM serving, Prefix caching, gRPC, CUDA Graph"
concepts: ["ha-tang-llm-inference", "chi-phi-ha-tang"]
fulltext: true
---
# vLLM ở LinkedIn: năm bước từ chạy offline tới server tách khỏi engine (LinkedIn, 2025)

**[[linkedin]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/ai/how-we-leveraged-vllm-to-power-our-genai-applications)

> Số liệu là theo LinkedIn, 2025.

## Bối cảnh
LinkedIn dùng vLLM từ cuối 2023. Tới 2025 nó phục vụ hơn 50 use case trên hàng nghìn host. Platform mở sẵn một số tham số như prefix caching, chunked prefill và tỉ lệ GPU memory, để từng team tự tinh chỉnh mà không sửa engine.

## Năm bước
1. **Offline, v0.6.1:** gọi thẳng `engine.step()`. Đủ để kiểm tra độ đúng, nhưng concurrency thấp.
2. **AsyncLLMEngine:** xử lý request async, chịu được nhiều request cùng lúc hơn.
3. **v0.7.0:** tăng `--num-scheduler-steps` lên 8, được thêm khoảng 10% token mỗi giây ở 1,5 QPS.
4. **Engine v1:** ngang bản v0.7.0 đã tinh chỉnh, khoảng 1.245 token mỗi giây khi bão hoà. So với v0.6.1 là hơn 10%, bớt được trên 60 GPU cho workload này. Họ chọn v1 vì cấu hình đơn giản hơn và lập lịch tốt ở QPS cao.
5. **Tách server khỏi engine:** server gRPC riêng dịch request sang API kiểu OpenAI rồi chuyển cho client của vLLM. Trước đó hai phần dính nhau nên mỗi tính năng mới của vLLM phải chép lại logic.

## Hai workload khác nhau
- **Hiring Assistant:** mỗi ứng viên sinh gần 1.000 token, một người tuyển có thể cần xét hàng nghìn ứng viên. Hơn 50% request chung tiền tố, nên prefix caching bớt được nhiều phần prefill.
- **AI Job Search:** hiểu câu tìm việc với p95 dưới 600 ms ở hàng nghìn QPS, nhờ batching ở cả hai phía và chạy tool ngay khi nhận ra chúng trong output đang stream.

## Đóng góp ngược
Profiling cho thấy attention bị bỏ ngoài CUDA graph; đưa vào thì thời gian mỗi token giảm 7%. Bỏ một lần sync thừa từ GPU về CPU ở sampler giúp decode nhanh hơn 8% với model nhỏ.

Bài không nêu incident, tổng chi phí hay cách rollout giữa các phiên bản.

## Bài học cho SWE
- Khi dựng platform trên một engine đổi nhanh thì giữ ranh giới bằng API phổ biến (vì mỗi lần nâng cấp sẽ không phải chép logic của engine).
- Khi nhiều request chung phần đầu prompt thì bật prefix caching trước khi thêm GPU (vì phần đó không cần tính lại).

## Liên quan
- [[ha-tang-llm-inference]] · [[chi-phi-ha-tang]]
- [[linkedin-2025-speculative-decoding]] (tối ưu thêm trên cùng stack) · [[mistral-2026-ro-ri-bo-nho-vllm]]
