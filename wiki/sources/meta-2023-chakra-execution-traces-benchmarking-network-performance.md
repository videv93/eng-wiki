---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-09-07 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2023/09/07/networking-traffic/chakra-execution-traces-benchmarking-network-performance-optimization/"
tags: "Chakra, Execution trace, MLCommons, Benchmarking, Mystique, PARAM, Collective communication, AI network"
concepts: ["nen-tang-ml", "load-test-va-capacity"]
fulltext: true
---
# Chakra execution traces cho benchmark AI network (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/09/07/networking-traffic/chakra-execution-traces-benchmarking-network-performance-optimization/)

> Theo Meta, 2023. Bài giới thiệu định dạng và kế hoạch; không có số đo trước/sau.

## Bối cảnh
Benchmark AI truyền thống (như MLPerf) chạy toàn bộ workload ML, nên không dự đoán được hệ thống chưa có (compute engine, topology, bandwidth mới), tốn compute cỡ hàng nghìn GPU và không theo kịp workload đổi nhanh.

## Thay đổi chính
Chakra execution trace biểu diễn workload thành graph (compute, memory, communication, dependency, timing, metadata). Vì trace của các framework ML lệch schema, Chakra đặt schema chuẩn kèm tool convert, visualize, generate, simulate.

Cách Meta dùng (2023):
1. Mỗi ngày thu execution trace từ production server.
2. Mystique replay các operator compute và communication trong trace để tái tạo performance của workload; PARAM là tool benchmark thứ hai.
3. Tool phân tích trace tìm mất cân bằng kích thước collective message giữa các rank để engineer sửa.
4. Cùng MLCommons (hơn 50 công ty) lập working group chuẩn hoá schema và gom trace thành benchmark suite.

## Vì sao
Trace thu từ máy thật chứa kernel đã tối ưu cho đúng hệ thống đó, nên mô phỏng trên GPU, topology hay bandwidth khác sẽ lệch. Vì vậy Meta muốn thu pre-execution trace trước bước tối ưu operator, và dùng generative model chọn tập trace đại diện (kèm obfuscation để chia sẻ mà không lộ IP) vì chạy hết trace production là không khả thi.

## Cái giá
Replay gắn với hệ thống đã thu trace; hai hướng giải (pre-execution trace, AI sinh trace) mới là kế hoạch. Bài không nêu mức chính xác của mô phỏng.

## Bài học cho SWE
- Khi cần đánh giá hạ tầng chưa tồn tại thì mô tả workload bằng trace graph độc lập framework rồi mô phỏng (vì chạy full workload trên hàng nghìn GPU quá đắt và chậm).
- Khi trace thu từ máy thật dùng để so hệ thống khác thì tách bước thu trước lúc tối ưu operator (vì kernel đã tối ưu gắn với phần cứng gốc).

## Liên quan
- [[nen-tang-ml]] · [[load-test-va-capacity]]
- [[meta-2024-genai-infrastructure]] · [[meta-2024-roce-ai-training]]
