---
type: "source"
company: "Rust"
year: 2025
year_note: "Ngày đăng 2025-04-11 (trong URL). Bài rất ngắn (khoảng 1.400 ký tự) nhưng là một postmortem trọn vẹn."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://blog.rust-lang.org/2025/04/11/crates-io-security-session-cookies/"
tags: "crates.io, Session cookie, Sentry, Error monitoring, Redaction, Invalidate session, API token"
concepts: ["bao-mat-ha-tang-va-secret", "observability-va-monitoring"]
fulltext: true
---
# crates.io security incident: improperly stored session cookies

**[[rust]] · 2025 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://blog.rust-lang.org/2025/04/11/crates-io-security-session-cookies/)

## Chuyện gì đã xảy ra
- Đội crates.io phát hiện giá trị cookie `cargo_session` (giá trị đã ký, định danh user đang đăng nhập, **đủ để giả danh** user đó) bị gửi kèm payload sự kiện lỗi lên dịch vụ giám sát lỗi **Sentry** mỗi khi backend gặp lỗi.
- Quyền vào Sentry chỉ có một nhóm nhỏ vốn đã có quyền vào production; không có dấu hiệu giá trị bị truy cập hay dùng.

## Thay đổi chính
- Deploy ngay thay đổi **che mọi giá trị cookie** trong mọi sự kiện gửi lên Sentry.
- **Vô hiệu mọi phiên đăng nhập**, làm cookie đã lưu ở Sentry thành vô dụng: mọi user bị đăng xuất khỏi trình duyệt.
- API token không bị ảnh hưởng vì đi qua header `Authorization`, vốn **đã được che** từ trước.

## Bài học cho SWE
- Hệ giám sát lỗi và log là nơi secret lọt ra ngoài phổ biến: payload request được gửi nguyên văn trừ khi có quy tắc che.
- Che theo danh sách cho phép (chỉ gửi trường đã biết là an toàn) bền hơn che theo danh sách cấm; ở đây header được che nhưng cookie thì không.
- Khi không chắc credential có bị dùng hay chưa, vô hiệu hoá toàn bộ (đổi khoá ký, đăng xuất mọi người) rẻ hơn điều tra.

## Liên quan
- [[rust-2026-miri-cache-lo-secret]] (secret lọt qua cache CI) · [[rust-2020-ci-sang-github-actions]]
- [[bao-mat-ha-tang-va-secret]] · [[observability-va-monitoring]]
