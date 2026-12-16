---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-06-28 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2021/06/28/data-center-engineering/asicmon/"
tags: "Asicmon, Asimov, Atrace, Accelerator, ASIC, AI inference, Video encoding, Observability, Tracing, Shard Manager, Critical path, Abstraction"
concepts: ["observability-va-monitoring", "nen-tang-ml"]
fulltext: true
---
# Asicmon: A platform agnostic observability system for AI accelerators (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2021/06/28/data-center-engineering/asicmon/)

> Theo Facebook, 2021. Số liệu là theo bài.

## Bối cảnh
- Hạ tầng Facebook chạy khoảng 150 nghìn tỉ dự đoán AI mỗi ngày (2021). Theo bài, yêu cầu compute của model AI tăng khoảng 10 lần mỗi năm, vượt xa mức CPU cải thiện; vì vậy từ 2019 Facebook triển khai server dùng accelerator (ASIC).
- Hệ thế hệ đầu nhanh hơn 10–30 lần cho model AI lớn nhất và hơn CPU 3–10 lần về hiệu năng trên watt; accelerator video cho hiệu năng trên watt cao gấp 10 lần khi xử lý video 4K (xử lý khoảng 250 triệu video upload mỗi ngày).
- Vận hành hàng trăm nghìn accelerator cần observability cho health monitoring (quá nhiệt, lỗi; tự reboot hoặc đưa vào trạng thái repair), performance monitoring (scale job AI theo nhu cầu trong ngày, phát hiện regression khi deploy) và profiling. Mỗi loại accelerator có driver interface riêng, và thế hệ hai dự kiến thêm hai tới ba loại.

## Thay đổi chính
Facebook dựng ba công cụ (2021):
1. **Asicmon:** framework observability, mỗi accelerator có một monitoring module; module giữ cache thống kê, cập nhật định kỳ bằng cách thăm dò driver và tính metric dẫn xuất, còn truy vấn counter chỉ là tra cache nên counter request không làm quá tải device. Tool bên trên (health check tự sửa ASIC, telemetry daemon, Shard Manager) dùng một interface chuẩn, ví dụ metric trừu tượng `device_utilization`.
2. **Asimov:** ngôn ngữ giống Python để viết phần glue giữa driver và metric chuẩn; compiler (ANTLR) sinh C++ có sẵn cache, đọc định kỳ và thread safety. Thời gian onboard một accelerator mới giảm từ một tháng xuống dưới một tuần; độ phủ metric của accelerator AI tăng từ khoảng 30% lên khoảng 75%.
3. **Atrace:** thu trace từ xa trên server production, lưu vào shared storage rồi xử lý. Có tóm tắt theo loại operator, phân tích critical path theo dependency graph của model AI, và prototype trace correlation tới Glow và PyTorch. Bản đầu giúp đóng khoảng cách hiệu năng 10% giữa bản Caffe2 và PyTorch của một model lớn.

Ví dụ dùng: Shard Manager dựa vào device utilization để load balancing và scale số shard của inference service khi rollout model và khi traffic tăng; trong test accelerator video, counter bộ nhớ trống phát hiện memory leak của driver, sửa trong nhiều lần trước khi lên production.

## Vì sao
- Mỗi accelerator có interface riêng và timeline chồng nhau, nên lặp code observability cho từng loại là không khả thi; trừu tượng hoá cho tool bên trên dùng một metric chung.
- Accelerator không có khái niệm function stack trên core như CPU nên sampling stack không dùng được; trace là cách profile phù hợp cho inference accelerator. Tool trace của vendor chỉ chạy trên một server và khó dùng, nên Facebook làm một layer thu thập và xử lý trên đó.

## Cái giá
Facebook nêu Asimov mất thời gian hơn để làm bản đầu cùng accelerator video thứ nhất, và interface giám sát của accelerator chưa có chuẩn chung (họ hợp tác với ODSA). Bài không nêu overhead của Atrace trên production.

## Bài học cho SWE
- Khi sắp có nhiều loại phần cứng với driver khác nhau thì định nghĩa metric trừu tượng cho tool bên trên và một ngôn ngữ nhỏ để viết phần glue từng driver (vì onboard accelerator mới giảm từ một tháng xuống dưới một tuần).
- Khi thiết bị không có call stack như CPU thì dùng trace từ xa với tóm tắt theo operator thay vì sampling (vì không có function stack để lấy mẫu).

## Liên quan
- [[observability-va-monitoring]] · [[nen-tang-ml]]
- [[meta-2020-shard-manager]] · [[meta-2021-reverse-debugging]]
