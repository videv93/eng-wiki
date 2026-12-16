---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-05-20 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/05/20/web/metas-full-stack-hhvm-optimizations-for-genai/"
tags: "HHVM, Hack, GenAI, Thread pool, JIT, Jump-Start, Request warm-up, Shadow traffic, Web tenant"
concepts: ["ha-tang-llm-inference", "doi-ngon-ngu-va-runtime"]
fulltext: true
---
# Meta's full-stack HHVM optimizations for GenAI (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/05/20/web/metas-full-stack-hhvm-optimizations-for-genai/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Web tier monolith của Meta chạy Hack trên HHVM, mỗi request có một worker thread (số thread hữu hạn), nên có quy tắc "good citizen": mỗi request tối đa 30 giây. Request front-end có latency hàng trăm mili giây đến vài giây, một host xử lý khoảng 500 query mỗi giây và dùng khoảng hai phần ba thời gian cho I/O, nên Hack hỗ trợ asyncio.
- Sản phẩm GenAI khác: model trả một stream token kéo dài vài giây đến vài phút, vì thế request lâu hơn nhiều.

## Thay đổi chính
Team Web Foundation dựng một **web tenant riêng** (deployment độc lập của www) cho GenAI và chỉnh nó theo workload:
1. **Request timeout**: tăng giới hạn runtime cho GenAI, nhưng chỉ trên tenant riêng để traffic dài không ảnh hưởng tier chung.
2. **Thread pool**: lấy tổng memory của host chia cho giới hạn memory mỗi request ra số request đồng thời; host GenAI chạy khoảng 1.000 thread so với vài trăm trên server thường.
3. **JIT cache và Jump-Start**: seed JIT cache từ server đã warm, được lợi dù code overlap không hoàn toàn trùng.
4. **Request warm-up**: chạy request giả lúc khởi động để cache config và service discovery.
5. **Shadow traffic**: chạy request bóng để các code path đứng sau gating bằng real-time configuration vẫn có trong JIT cache.

## Vì sao
- Cách làm là tách tenant để nới quy tắc thread/timeout mà không làm hỏng quy tắc chung cho mọi team.
- Vì request GenAI giữ worker lâu hơn nên cần nhiều thread hơn; số thread được tính từ memory host và giới hạn memory mỗi request.
- Jump-Start chỉ nhận profile lúc khởi động, mà feature rollout dùng real-time config thay đổi liên tục, nên cần shadow traffic để cover path mới (cơ chế do bài nêu).
- Cái giá: bài không nêu số đo latency hay chi phí; nêu rằng phải duy trì thêm một deployment riêng với cấu hình riêng.

## Bài học cho SWE
- Khi workload mới có hồ sơ khác hẳn (request dài, stream), tách deployment riêng và chỉnh timeout, thread pool theo workload (vì giữ chung quy tắc cũ ép workload mới vào giới hạn sai).
- Khi dùng JIT warm-up từ server khác, bù bằng shadow traffic cho code path gating bởi config động (vì profile lúc khởi động không bao phủ tương lai).

## Liên quan
- [[ha-tang-llm-inference]] · [[doi-ngon-ngu-va-runtime]]
- [[meta-2016-hhvm-jit-redesign]] · [[meta-2024-genai-infrastructure]]
