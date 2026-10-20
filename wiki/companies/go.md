---
type: "company"
name: "Go"
years: "2023–2025"
sources: 2
---
# Go

## Mạch tiến hoá
Năm 2023, thư viện chuẩn thêm log có cấu trúc `log/slog` sau hơn một năm thiết kế công khai, tách frontend Logger khỏi backend Handler để các thư viện log sẵn có (logrus, zap, logr) dùng chung một backend thay vì bị thay thế [[go-2023-structured-logging-slog]]. Năm 2025, Go 1.24 thêm thử nghiệm `testing/synctest`: goroutine trong một bubble chạy trên đồng hồ giả, để test code đồng thời vừa nhanh vừa tất định [[go-2025-testing-synctest]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2023 | 3. Quy mô lớn | log/slog trong Go 1.21: Logger/Handler, tối ưu theo khảo sát code thật (≤ 5 thuộc tính), proposal hơn 800 bình luận. | [[go-2023-structured-logging-slog]] |
| 2025 | 3. Quy mô lớn | testing/synctest (thử nghiệm, Go 1.24): bubble với đồng hồ giả, Wait chờ mọi goroutine bị chặn bền; test đồng thời nhanh và không flaky. | [[go-2025-testing-synctest]] |

## Concept liên quan
- [[kiem-thu-do-tin-cay]]
- [[observability-va-monitoring]]
