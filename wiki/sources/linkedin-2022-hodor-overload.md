---
type: "source"
company: "LinkedIn"
year: 2022
year_note: "Ngày đăng 2022-02-18 (trên trang gốc)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/data-management/hodor-detecting-and-addressing-overload-in-linkedin-microservic"
tags: "Overload detection, JVM, Concurrency limit, Retry budget"
concepts: ["load-shedding-va-backpressure"]
fulltext: true
---
# Hodor: phát hiện và xử lý quá tải trong microservice JVM (LinkedIn, 2022)

**[[linkedin]] · 2022 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/data-management/hodor-detecting-and-addressing-overload-in-linkedin-microservic)

> Theo LinkedIn, 2022.

## Bối cảnh
LinkedIn chạy hơn 1.000 microservice trên JVM. Overprovision tốn phần cứng, circuit breaker chỉ bảo vệ client, còn ước lượng năng lực không tính được hỏng bất ngờ. LinkedIn chưa có cách chuẩn ở phía server để giữ chất lượng khi quá tải.

## Thay đổi chính
Hodor gồm detector, load shedder và adapter theo platform.
1. Một thread nền ngủ theo chu kỳ rồi đo thời gian ngủ thật. Ví dụ trong bài: ngủ 10 ms, P99 của một giây vượt 55 ms là cửa sổ vi phạm, 8 cửa sổ liên tiếp là quá tải CPU.
2. Load shedder giới hạn số request đồng thời, khởi đầu từ mức đồng thời ghi được trước lúc quá tải.
3. Khi đã cân bằng, nó thăm dò nới thêm; detector báo lại thì quay về limit cũ và lùi theo exponential backoff.
4. Request bị từ chối (503) được client retry sang instance khác, trong retry budget ở cả client và server.

## Vì sao
- Đo khả năng được cấp CPU ngay trong JVM phản ánh cả safepoint pause như GC hay thread dump, thứ mà chỉ số CPU thông thường có thể không thấy, và không phụ thuộc bare metal, container hay VM.
- Giới hạn đồng thời tự thích nghi khi traffic lên xuống; cắt theo phần trăm thì cắt thiếu hoặc thừa.
- Retry an toàn kể cả với request không idempotent vì request bị chặn trước mọi logic ứng dụng. Khi budget phía server cạn, server ngừng bảo client retry để tránh retry storm.

## Triển khai
Detector chạy ở monitoring mode trước, đối chiếu với metric ít nhất một tuần để tìm false positive. Nền tảng và JRE khác nhau cho tín hiệu khác nhau; trên Azul Zing, thread nền thường không phát hiện được quá tải. Việc này còn lộ ra vấn đề mà chủ service không biết, như thread dump định kỳ gây pause vài giây.

## Cái giá
Request bị bỏ vẫn là user không được phục vụ. Một số service, chủ yếu do GC, không dùng được ngưỡng mặc định cho tới khi chỉnh GC hoặc code.

## Bài học cho SWE
- Khi đưa cơ chế tự cắt traffic vào fleet thì chạy chế độ chỉ quan sát trước (vì cắt nhầm là tự gây hại).
- Khi server từ chối trước lúc chạy logic thì cho client retry nơi khác kèm budget (vì vừa an toàn vừa không khuếch đại quá tải).

## Liên quan
- [[load-shedding-va-backpressure]]
- [[linkedin-2023-hodor-evolution]] (thêm detector và traffic tier)
