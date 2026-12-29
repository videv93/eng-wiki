---
type: "company"
name: "Go"
years: "2013–2025"
sources: 5
---
# Go

## Mạch tiến hoá
Năm 2023, thư viện chuẩn thêm log có cấu trúc `log/slog` sau hơn một năm thiết kế công khai, tách frontend Logger khỏi backend Handler để các thư viện log sẵn có (logrus, zap, logr) dùng chung một backend thay vì bị thay thế [[go-2023-structured-logging-slog]]. Năm 2025, Go 1.24 thêm thử nghiệm `testing/synctest`: goroutine trong một bubble chạy trên đồng hồ giả, để test code đồng thời vừa nhanh vừa deterministic [[go-2025-testing-synctest]]. Năm 2024, bài về `math/rand/v2` đặt nguyên tắc đổi thư viện chuẩn khi bị ràng buộc tương thích: sửa v1 tới mức có thể, rồi mới ra v2 chạy song song với v1 [[go-2024-math-rand-v2]]. Sớm hơn cả (12/2013), Playground chạy code không tin cậy trong sandbox và giả lập thời gian, file, network ngay trong runtime [[go-2013-go-playground]]. Năm 2022, nhóm Go giải thích vì sao toolchain không tự nâng version và không chạy code lúc cài [[go-2022-chong-supply-chain]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2010 | 2. Tăng trưởng | Playground: code người dùng trong Native Client, đồng hồ giả trong scheduler, file system và network giả, output phát lại theo nhịp (bài 12/2013). | [[go-2013-go-playground]] |
| 2012 | 4. Điều chỉnh | math/rand bị khoá bởi tương thích (kể cả chuỗi số theo seed); Go 1.20 tự seed + bộ sinh theo thread; math/rand/v2 ở Go 1.22 chạy song song v1 (bài 5/2024). | [[go-2024-math-rand-v2]] |
| 2022 | 3. Quy mô lớn | Thiết kế module và Checksum Database để dependency độc hại khó lan. | [[go-2022-chong-supply-chain]] |
| 2023 | 3. Quy mô lớn | log/slog trong Go 1.21: Logger/Handler, tối ưu theo khảo sát code thật (≤ 5 thuộc tính), proposal hơn 800 bình luận. | [[go-2023-structured-logging-slog]] |
| 2025 | 3. Quy mô lớn | testing/synctest (thử nghiệm, Go 1.24): bubble với đồng hồ giả, Wait chờ mọi goroutine bị chặn bền; test đồng thời nhanh và không flaky. | [[go-2025-testing-synctest]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[ci-va-build-quy-mo-lon]]
- [[doi-ngon-ngu-va-runtime]]
- [[dong-ho-va-thoi-gian]]
- [[kiem-thu-do-tin-cay]]
- [[observability-va-monitoring]]
- [[quan-ly-fleet-va-migrate-code]]
- [[supply-chain-va-lo-hong]]
