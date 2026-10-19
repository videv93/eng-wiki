---
type: "company"
name: "Go"
years: "2023–2023"
sources: 1
---
# Go

## Mạch tiến hoá
Nguồn duy nhất của dự án Go trong wiki (2023): thư viện chuẩn thêm log có cấu trúc `log/slog` sau hơn một năm thiết kế công khai, tách frontend Logger khỏi backend Handler để các thư viện log sẵn có (logrus, zap, logr) dùng chung một backend thay vì bị thay thế [[go-2023-structured-logging-slog]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2023 | 3. Quy mô lớn | log/slog trong Go 1.21: Logger/Handler, tối ưu theo khảo sát code thật (≤ 5 thuộc tính), proposal hơn 800 bình luận. | [[go-2023-structured-logging-slog]] |

## Concept liên quan
- [[observability-va-monitoring]]
