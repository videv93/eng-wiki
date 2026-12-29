---
type: "source"
company: "PostHog"
year: 2025
year_note: "`datePublished` 2025-11-26; bản đã đọc cập nhật tới 2026-12-02."
stage: "2. Tăng trưởng"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://posthog.com/blog/nov-24-shai-hulud-attack-post-mortem"
tags: "npm, GitHub Actions, pull_request_target, Token, Worm, Postmortem"
concepts: ["supply-chain-va-lo-hong", "su-co-va-postmortem", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# PostHog: một pull request lấy token và mở đầu con worm npm (PostHog, 2025)

**[[posthog]] · 2025 · 2. Tăng trưởng · Độ khó: Nâng cao** — [bài gốc](https://posthog.com/blog/nov-24-shai-hulud-attack-post-mortem)

> Theo PostHog, 2025. Bài không nêu bao nhiêu khách đã cài bản độc hại.

## Bối cảnh
Ngày 24/11/2025, nhiều package npm của PostHog có bản mới chứa worm Shai-Hulud 2.0. Script `preinstall` tìm credential trên máy cài, đẩy lên một repo GitHub công khai, rồi dùng token npm tìm được để tự đăng tiếp. PostHog là một trong các điểm xuất phát.

## Chuỗi tấn công (giờ UTC)
1. **18/11:** kẻ tấn công mở một pull request sửa script mà workflow tự chạy, lấy token của bot, rồi đóng ngay. Tất cả trong một phút.
2. **23/11, 15:43:** chúng dùng token đó push một commit sửa workflow khác. Token có quyền ghi trên các repo của cả tổ chức.
3. **15:45:** workflow bị sửa gửi ra ngoài mọi secret, trong đó có token npm. Chúng xoá luôn lần chạy.
4. **24/11, 4:11:** bản độc hại lên npm.
5. **9:30:** PostHog đã xoá các bản đó và thu hồi token.

Dấu vết của bước 2 và 3 chỉ tìm lại được nhờ **audit log của GitHub**.

## Vì sao cửa mở
Workflow gán người review cho pull request từ bên ngoài. Để nó tự chạy, một kỹ sư đổi trigger sang `pull_request_target`, vốn chạy workflow theo bản của repo gốc và có secret. Người viết và người review đều tin script cũng là bản gốc. Nhưng bước checkout lại lấy code của pull request, nên **người ngoài quyết định code nào chạy**.

Công cụ phân tích tĩnh đã cảnh báo trước khi merge. Cảnh báo bị bỏ qua vì tưởng là an toàn, và lỗ hổng nằm đó từ 11/9.

## Thay đổi sau đó
- Phát hành package qua trusted publisher, không giữ token npm lâu dài.
- Pull request sửa workflow phải có người của team bảo mật duyệt.
- Dùng pnpm 10: chặn script lúc cài, và đợi một thời gian mới nhận version mới.
- Làm lại cách quản lý secret để xoay vòng nhanh hơn.

## Bài học cho SWE
- Khi workflow có secret thì không checkout code của người ngoài (vì `pull_request_target` chỉ bảo vệ file workflow, không bảo vệ code nó gọi).
- Khi cấp token cho bot thì giới hạn theo từng repo (vì một token rộng biến lỗi ở một script thành mất cả tổ chức).

## Liên quan
- [[supply-chain-va-lo-hong]] · [[su-co-va-postmortem]] · [[bao-mat-ha-tang-va-secret]]
- [[tanstack-2026-npm-compromise]] (cùng cửa vào, đi tiếp bằng cache của CI)
