---
type: "company"
name: "Rust"
years: "2020–2026"
sources: 5
---
# Rust

## Mạch tiến hoá
Năm 2020: để giữ master luôn xanh, Rust test và merge từng PR một qua bors, nên với 57 builder chạy mỗi lượt 3–4 giờ, PR thường chờ nhiều ngày; chuyển CI sang GitHub Actions với VM 8 core được tài trợ là để rút ngắn mỗi lượt [[rust-2020-ci-sang-github-actions]]. Hai thông báo bảo mật sau đó đều là secret rò qua hạ tầng phụ: cookie phiên của crates.io lọt vào hệ giám sát lỗi (2025) [[rust-2025-crates-io-session-cookie]], và biến môi trường lọt vào cache CI qua Miri (2026) [[rust-2026-miri-cache-lo-secret]]. Năm 2025, trình tự bootstrap của compiler được đổi để std chỉ phải dựng bằng một compiler, bỏ phần lớn `cfg(bootstrap)` và cho cache dùng lại khi rebase [[rust-2025-bootstrap-compiler]]. Năm 2026, trait solver viết lại được đưa vào bằng cách bật mặc định trên nightly và đo trên 20.000 crate trước khi ổn định [[rust-2026-trait-solver-moi]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 2. Tăng trưởng | CI sang GitHub Actions (VM 8 core thay 2 core); merge từng PR một qua bors, 57 builder, mỗi lượt 3–4 giờ trên hệ cũ. | [[rust-2020-ci-sang-github-actions]] |
| 2025 | 2. Tăng trưởng | crates.io: cookie phiên lọt vào Sentry; che cookie, đăng xuất mọi user. | [[rust-2025-crates-io-session-cookie]] |
| 2025 | 4. Điều chỉnh | Đổi trình tự bootstrap: tải cả rustc lẫn std beta dựng sẵn, std chỉ cần dựng bằng một compiler, rebase không dựng lại tất cả. | [[rust-2025-bootstrap-compiler]] |
| 2026 | 2. Tăng trưởng | Miri ghi biến môi trường vào target/; cache CI làm secret lọt sang PR; sửa Miri, khuyến nghị secret theo step. | [[rust-2026-miri-cache-lo-secret]] |
| 2026 | 4. Điều chỉnh | Trait solver thế hệ mới (khoảng 4 năm) bật mặc định trên nightly, đo trên 20.000 crate, có cờ tắt. | [[rust-2026-trait-solver-moi]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[doi-ngon-ngu-va-runtime]]
- [[observability-va-monitoring]]
- [[supply-chain-va-lo-hong]]
