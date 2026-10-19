---
type: concept
name: Bảo mật hạ tầng và quản lý secret
sources: [slack-2023-migrate-imdsv2, stackoverflow-2021-su-co-bao-mat-2019, dropbox-2022-su-co-phishing, flyio-2024-macaroons, rust-2025-crates-io-session-cookie, uber-2025-quan-ly-secret-multi-cloud, rust-2026-miri-cache-lo-secret]
---
# Bảo mật hạ tầng và quản lý secret

## Bài toán
Khi hệ thống lớn lên, số credential (mật khẩu DB, API key, SSH key, token, cookie phiên) tăng theo số service, pipeline, nhà cung cấp, và chúng rải vào code, cấu hình, hệ build, log. Các nguồn trong wiki cho thấy kẻ tấn công hiếm khi phá thẳng sản phẩm; họ đi qua **đường vòng của hạ tầng**: môi trường dev, build server, tài khoản CI/CD, cache, hệ giám sát lỗi. Bài toán là thu hẹp quyền của mỗi credential, biết credential nằm ở đâu, xoay vòng được hàng loạt khi lộ, và chặn các đường rò mà không ai để ý.

Trang này nói về phía hạ tầng và vận hành (secret, quyền, sự cố bảo mật). Mật mã ứng dụng và bảo mật sản phẩm nằm ngoài phạm vi; quy trình xử lý sự cố chung ở [[xu-ly-su-co-va-on-call]].

## Diễn tiến theo thời gian
- **2019 · Stack Overflow:** chuỗi tấn công 12 ngày: tầng dev mở Internet cho phép giả danh mọi user và xem email khôi phục; site settings chứa credential của một tính năng đã bỏ nhưng còn hiệu lực; TeamCity mở Internet và gán quyền admin mặc định; SSH key plaintext trên build server dẫn tới clone mã nguồn; cuối cùng một build chạy SQL nâng quyền trên production. Truy vết được nhờ **log toàn bộ traffic**. Sau đó: build và source control ra sau firewall, gỡ secret khỏi code và xoay vòng, secret chỉ ghi không đọc, tách build khỏi deploy, kho secret lúc chạy. [[stackoverflow-2021-su-co-bao-mat-2019]]
- **2019→2023 · Slack:** gỡ IMDSv1 (credential instance dễ lấy qua SSRF) khỏi khoảng 60.000 instance: đo bằng metric, tìm process gọi, đổi mặc định trong module Terraform dùng chung với danh sách ngoại lệ co dần, chặn bằng SCP, lưới cuối là cảnh báo và tự khắc phục. [[slack-2023-migrate-imdsv2]]
- **2022 · Dropbox:** email giả CircleCI lừa nhân viên nhập mật khẩu GitHub và **mã OTP từ khoá phần cứng** vào trang giả; mất 130 repo (không phải repo lõi) chứa API key. Xoay vòng credential, đẩy nhanh WebAuthn vì chỉ xác thực gắn tên miền mới chống được phishing. [[dropbox-2022-su-co-phishing]]
- **2022→2024 · Fly.io:** token OAuth2 quá nhiều quyền được thay bằng Macaroon: user tự thu hẹp token bằng caveat, caveat bên thứ ba cho SSO và chính sách ngoài; dịch vụ xác minh cách ly vật lý; service token cho worker suy ra từ token của khách và khoá vào đúng máy. [[flyio-2024-macaroons]]
- **2025 · Rust (crates.io):** cookie phiên (đủ để giả danh user) bị gửi kèm payload lỗi lên Sentry; header `Authorization` đã được che nhưng cookie thì không. Che mọi cookie, vô hiệu mọi phiên. [[rust-2025-crates-io-session-cookie]]
- **2025 · Uber:** hơn 150.000 secret: pre-commit hook chặn secret, quét real-time và định kỳ; gom 25 kho của nhiều team thành 6 kho của một team; metadata (provider, nền tảng phân phối, mức ảnh hưởng); xoay vòng tự động 20.000 secret mỗi tháng; trao đổi secret với nhà cung cấp không qua tay người. Hướng tới không dùng secret (workload identity). [[uber-2025-quan-ly-secret-multi-cloud]]
- **2026 · Rust (Miri):** Miri ghi toàn bộ biến môi trường vào `target/`; nếu `target/` được cache trong GitHub Actions và job có secret, PR có thể đọc secret từ cache. Sửa Miri và khuyến nghị chỉ cấp secret theo step. [[rust-2026-miri-cache-lo-secret]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Secret tiêm lúc build | Đơn giản, có sẵn trong CI | Build server thành kho secret; artifact mang secret | [[stackoverflow-2021-su-co-bao-mat-2019]] |
| Kho secret lúc chạy, một đội sở hữu | Áp chuẩn đồng nhất, xoay vòng được | Phải migrate từ kho tự dựng; một đội chịu tải | [[uber-2025-quan-ly-secret-multi-cloud]] |
| Token thu hẹp được (Macaroon) | Least privilege tại chỗ, plugin chính sách | Phức tạp; dịch vụ xác minh riêng | [[flyio-2024-macaroons]] |
| Workload identity, không secret | Không có gì để lộ | Cần tích hợp từng hệ; chưa phủ hết | [[uber-2025-quan-ly-secret-multi-cloud]] |
| MFA OTP/push | Dễ triển khai | Vẫn bị phishing | [[dropbox-2022-su-co-phishing]] |
| WebAuthn | Chống phishing | Phải cấp khoá phần cứng/sinh trắc cho mọi người | [[dropbox-2022-su-co-phishing]] |
| Đổi mặc định ở nền tảng + danh sách ngoại lệ | Phủ cả fleet, chặn tái phát | Cần đo và đuổi phần đuôi | [[slack-2023-migrate-imdsv2]] |

## Quy tắc rút ra
1. **Đường vào thường là hạ tầng phụ:** môi trường dev, build server, CI/CD bên thứ ba, cache CI, hệ giám sát lỗi. Bảo vệ chúng ngang production. [[stackoverflow-2021-su-co-bao-mat-2019]] [[dropbox-2022-su-co-phishing]] [[rust-2026-miri-cache-lo-secret]] [[rust-2025-crates-io-session-cookie]]
2. **"Secret không chỉ là mật khẩu":** SSH key, chuỗi kết nối, cookie phiên, biến môi trường đều là secret; credential của tính năng đã bỏ phải bị thu hồi. [[stackoverflow-2021-su-co-bao-mat-2019]]
3. **Biết secret nằm ở đâu trước khi xoay vòng được:** inventory + metadata là nền cho tự động hoá. [[uber-2025-quan-ly-secret-multi-cloud]]
4. **Dữ liệu chia sẻ giữa các mức tin cậy khác nhau (cache CI, log, telemetry) không được chứa secret;** che theo danh sách cho phép bền hơn danh sách cấm. [[rust-2026-miri-cache-lo-secret]] [[rust-2025-crates-io-session-cookie]]
5. **Credential cho máy chủ nên suy ra từ hành động của khách và bị khoá vào đúng máy,** thay vì để máy tự quyết lấy gì. [[flyio-2024-macaroons]]
6. **Không chắc đã lộ hay chưa thì vô hiệu hoá hàng loạt** (xoay vòng, đăng xuất mọi người): rẻ hơn điều tra. [[rust-2025-crates-io-session-cookie]] [[dropbox-2022-su-co-phishing]]
7. **Log toàn bộ traffic vào:** không log thì không điều tra được. [[stackoverflow-2021-su-co-bao-mat-2019]]

## Câu hỏi mở
- Chưa có nguồn đo chi phí vận hành của kho secret tập trung (độ trễ, sự cố của chính kho secret làm sập dịch vụ).
- Xoay vòng tự động lỗi là rủi ro độ tin cậy (Uber nêu, muốn coi cập nhật secret như deploy code); chưa có nguồn kể sự cố do xoay vòng.
- Workload identity (SPIFFE/SPIRE) mới được nhắc là hướng đi; chưa có nguồn kể triển khai trọn vẹn. Đã có nơi dùng SPIFFE ID làm định danh khi phân quyền (Uber Charter 2023, Coinbase 2026), xem [[xac-thuc-va-phan-quyen]].
- Liên hệ: [[xac-thuc-va-phan-quyen]] (thiết kế hệ xác thực, phân quyền), [[ci-va-build-quy-mo-lon]] (cache CI), [[nen-tang-noi-bo-cho-service]] (đổi mặc định ở nền tảng), [[su-co-va-postmortem]], [[observability-va-monitoring]] (telemetry là nơi rò).
