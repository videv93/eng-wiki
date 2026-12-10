---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-03-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2018/03/13/android/profilo-understanding-app-performance-in-the-wild/"
tags: "Profilo, Android, Performance tracing, Stack unwinder, Systrace, atrace, Regression, Cold start, Remote configuration"
concepts: ["observability-va-monitoring", "kien-truc-frontend"]
fulltext: true
---
# Profilo: tracing hiệu năng app Android trên production (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/03/13/android/profilo-understanding-app-performance-in-the-wild/)

> Theo Facebook, 2018. Số liệu là theo bài. Bài liên quan: [[meta-2016-mobile-device-lab]], [[meta-2015-ct-scan-mobile-performance]].

## Bối cảnh
- Metric hiệu năng tổng thể giảm thì Facebook biết, nhưng thường không biết vì sao: telemetry chỉ có duration và vài proxy metric như CPU time.
- Quy trình cũ: cô lập bằng configuration/experiment; không được thì tái hiện cục bộ bằng profiler (Systrace). Bước cuối hay kẹt với outlier chỉ xảy ra trên ít thiết bị, vì device lab mô phỏng trải nghiệm phổ biến. Kết quả là turnaround dài.

## Thay đổi chính
Facebook xây Profilo, thư viện tracing hiệu năng cho mobile (bản đầu open source cho Android):
1. Ghi nhiều stream dữ liệu từ nhiều nguồn trong lúc một interaction chạy, đủ để dựng lại trạng thái app và hệ thống.
2. Throughput cao: từ 3.000 event mỗi giây trở lên mà ít làm méo interaction được đo.
3. Cấu hình trace đổi từ xa: bật theo thiết bị, tăng sampling cho A/B test đáng ngờ, bật provider tốn hơn khi debug.
4. Java stack unwinder riêng đọc cấu trúc VM thay vì API Java chính thức, lấy stack theo CPU time thay vì wall time.
5. Thu atrace (như Systrace) ở production để xem GC và sự kiện VM.

## Vì sao
- Kết quả theo bài: tìm root cause cho regression nhỏ đến vài chục ms CPU time; regression cold start trước đây tồn tại nhiều tháng thì nay dưới một giờ nhờ so sánh CPU stack trace giữa các release.
- Cái giá: unwinder tự viết hy sinh compatibility. Bài không nêu overhead pin/CPU hay tỉ lệ thiết bị bật trace.

## Bài học cho SWE
- Khi chỉ biết metric hiệu năng đổi mà không biết nguyên nhân thì thu trace chi tiết trên production, bật từ xa theo thiết bị (vì outlier trên ít thiết bị không tái hiện được ở device lab).

## Liên quan
- [[observability-va-monitoring]] · [[kien-truc-frontend]]
- [[meta-2016-mobile-device-lab]] · [[meta-2015-ct-scan-mobile-performance]]
