---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-08-14 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2024/08/14/production-engineering/how-meta-animates-ai-generated-images-at-scale/"
tags: "Meta AI, Image animation, Diffusion, Distillation, bfloat16, TorchScript, Traffic management, Retry, Backoff, GPU"
concepts: ["ha-tang-llm-inference", "load-shedding-va-backpressure"]
fulltext: true
---
# Chạy tính năng animate của Meta AI ở quy mô toàn cầu (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/08/14/production-engineering/how-meta-animates-ai-generated-images-at-scale/)

> Theo Meta, 2024. Bài nêu số step (15, rồi 8) nhưng không có số latency hay số GPU.

## Bối cảnh
Tính năng animate của Meta AI tạo một animation ngắn từ ảnh đã sinh. Model phải phục vụ hàng tỉ user, ra kết quả trong vài giây, ít lỗi và dùng ít GPU, vì GPU còn phải dành cho các việc khác trong công ty (2024).

## Thay đổi chính
Năm tối ưu trên model trước khi ra mắt:
1. Đổi float32 sang float16/bfloat16 để giảm một nửa memory footprint và chạy phép tính nhanh hơn.
2. Làm temporal-attention gọn hơn: tránh nhân bản context tensor cho từng frame trước cross-attention, giảm compute và memory.
3. Dùng DPM-Solver với thời gian linear-in-log SNR, giảm số sampling step xuống 15.
4. Kết hợp guidance distillation (ba forward pass mỗi step, tức unconditional, image-conditional và text-and-image, thành một, giảm inference ba lần) với step distillation; model cuối chỉ cần 8 solver step.
5. Chuyển sang TorchScript và freezing (constant folding, fuse operation), sau đó chuyển toàn bộ media inference sang PyTorch 2.0 để dùng `torch.compile` theo component, context parallel và sequence parallel.

Triển khai quy mô lớn:
1. Ước lượng request từ traffic các lần launch media AI trước, đối chiếu benchmark tốc độ để tính số GPU, rồi chạy load test và xử lý từng bottleneck.
2. Load test cho thấy end-to-end latency cao hơn dự kiến vì traffic bị route toàn cầu, thêm vài giây overhead giữa các region. Hệ thống traffic management tính routing table giữ request càng nhiều càng tốt trong region của requester, và dùng ngưỡng load cùng routing ring để chuyển bớt sang region gần khi một region sắp đầy.
3. Sau đó success rate tụt. Mỗi GPU chỉ xử lý một request tại một thời điểm (mỗi request chiếm hết GPU), nên server giữ tổng queued cộng in-flight tối đa một và từ chối request mới. Khi routing không còn global, số host khả dụng giảm, và retry của router (không có delay lẫn backoff) làm các spike lan thành cascade.
4. Meta thêm exponential backoff và delay nhỏ cho một phần job lúc schedule để job được thực thi dần thay vì đồng thời.

## Vì sao
Request global đi qua network liên region làm tăng latency; route theo region sửa việc đó nhưng thu hẹp pool host, nên retry không backoff gây overload cascade.

## Cái giá
Giữ request trong region làm giảm số host thay thế và buộc phải chỉnh retry. Bài không nêu số latency và success rate trước/sau.

## Bài học cho SWE
- Khi tối ưu model xong mà latency end-to-end vẫn cao thì đo đường đi của request qua region (vì overhead network liên region có thể thêm vài giây).
- Khi chuyển routing từ global sang theo region thì rà lại cấu hình retry (vì pool host nhỏ hơn làm retry không backoff khuếch đại spike).

## Liên quan
- [[ha-tang-llm-inference]] · [[load-shedding-va-backpressure]]
- [[meta-2024-genai-infrastructure]]
