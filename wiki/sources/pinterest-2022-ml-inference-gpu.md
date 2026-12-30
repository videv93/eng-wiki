---
type: "source"
company: "Pinterest"
year: 2022
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://medium.com/@Pinterest_Engineering/gpu-accelerated-ml-inference-at-pinterest-ad1b6a03a16d"
tags: "GPU, CUDA Graph, Model serving, Batching, CacheLib"
concepts: ["nen-tang-ml", "ha-tang-llm-inference", "chi-phi-ha-tang"]
fulltext: true
---
# Đưa model gợi ý sang GPU: phần khó là bỏ việc vụn, không phải phép tính (Pinterest, 2022)

**[[pinterest]] · 2022 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/@Pinterest_Engineering/gpu-accelerated-ml-inference-at-pinterest-ad1b6a03a16d)

> Số liệu là theo Pinterest, 2022. Đây là model gợi ý, không phải LLM.

## Bối cảnh
Scorpion Model Server chạy trên CPU và đã được tối ưu tới sát giới hạn. Model kiểu transformer cho chất lượng tốt hơn hẳn, nhưng chạy trên CPU thì chi phí và latency có thể tăng tới 40 lần. Pinterest chuyển sang GPU, và chạy nguyên trạng thì chưa đủ rẻ.

## Vì sao GPU không tự nhanh
Model gợi ý xử lý riêng hàng trăm feature rồi mới ghép lại. Profiler cho thấy rất nhiều CUDA kernel nhỏ, nên chi phí khởi chạy kernel lớn hơn phần tính toán. Batch lúc serving lại nhỏ hơn lúc training, làm vấn đề nặng thêm.

## Thay đổi chính
1. **Gộp op:** hàng trăm lần tra embedding thành một, dùng hash table trên GPU (cuCollections).
2. **Gộp copy:** xếp mọi tensor vào một buffer cấp sẵn rồi copy một lần thay vì hàng trăm lần. P50 của bước copy từ 10 ms xuống dưới 1 ms.
3. **CUDA Graph:** ghi lại cả lượt inference thành một graph tĩnh khi load model, sau đó chạy như một khối.
4. **Batch lớn hơn:** bỏ root layer chia nhỏ request của kiến trúc scatter-gather. Layer này vốn giúp mỗi leaf giữ một shard dữ liệu, nhờ đó cache hit cao; để bù, họ dùng cache lai DRAM và SSD của CacheLib.

## Kết quả
Model lớn gấp 77 lần chạy với latency thấp hơn 30% và throughput cao hơn 20%, chi phí không đổi. Trong một năm, engagement ở một bề mặt chính tăng 16%.

## Cái giá
- Phải tự quản vòng đời buffer và alignment trên GPU.
- CUDA Graph đòi shape cố định, nên input phải pad tới vài kích thước chọn trước.

## Bài học cho SWE
- Khi chuyển sang GPU thì profile trước để đếm kernel và lần copy (vì với nhiều op nhỏ, chi phí khởi chạy mới là phần lớn).
- Khi đổi phần cứng thì xét lại cả kiến trúc phân tán (vì chia nhỏ request có lợi cho CPU nhưng có hại cho GPU).

## Liên quan
- [[nen-tang-ml]] · [[ha-tang-llm-inference]] · [[chi-phi-ha-tang]]
- [[meta-2026-adaptive-ranking-model]] · [[zillow-2026-foundation-user-behavior-model]] (đi hướng ngược lại, giữ CPU)
