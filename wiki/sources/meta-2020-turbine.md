---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-04-21 (trong URL). Bài tóm tắt paper, lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2020/04/21/data-infrastructure/turbine/"
tags: "Turbine, Stream processing, Scheduler, Autoscaler, Shard Manager, Tupperware, SLO"
concepts: ["stream-processing", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Turbine: Facebook’s service management platform for stream processing (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2020/04/21/data-infrastructure/turbine/)

> Bài ngắn tóm tắt paper. Số liệu là "theo Facebook", năm 2020.

## Bối cảnh
- Cluster manager chung (Tupperware) không đủ cho stream processing, nơi nhiều pipeline cần latency đầu-cuối 90 giây.

## Thay đổi chính
- **Đặt task hai tầng:** shard được đặt lên container qua shard manager chung, rồi task được hash vào shard. Shard được load balance định kỳ, task được reschedule an toàn; failure handling riêng đảm bảo lỗi không gây hỏng, mất hay trùng dữ liệu.
- **Autoscaler dự đoán:** ước lượng CPU, memory, disk mỗi job, đổi số task và tài nguyên mỗi task để giữ SLO, rồi tự chỉnh ước lượng.
- **Update có tính ACID:** provisioner, autoscaler và người vận hành cùng sửa một job; config phân cấp gộp theo ưu tiên, bản dự kiến tách khỏi bản đang chạy, một service sync hai bản và rollback nếu lỗi.
- Chạy trên hàng chục nghìn máy, vài nghìn pipeline.

## Vì sao
- Tách ba câu hỏi (chạy gì, ở đâu, thế nào) cho các microservice loose coupling, nên cần rất ít người can thiệp.

## Bài học cho SWE
- Khi nhiều bên cùng sửa một config, tách trạng thái mong muốn khỏi trạng thái thực và để một vòng sync hội tụ.

## Liên quan
- [[stream-processing]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2020-shard-manager]] · [[meta-2019-twine]]
