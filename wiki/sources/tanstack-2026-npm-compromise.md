---
type: "source"
company: "TanStack"
year: 2026
year_note: "`datePublished` 2026-05-11; bản đã đọc cập nhật 2026-05-15."
stage: "2. Tăng trưởng"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://tanstack.com/blog/npm-supply-chain-compromise-postmortem"
tags: "npm, GitHub Actions, Cache poisoning, OIDC, Trusted publishing, Postmortem"
concepts: ["supply-chain-va-lo-hong", "su-co-va-postmortem", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# TanStack: package độc hại được đăng mà không ai mất token npm (TanStack, 2026)

**[[tanstack]] · 2026 · 2. Tăng trưởng · Độ khó: Nâng cao** — [bài gốc](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem)

> Theo TanStack, 2026. Bài còn để mở nhiều câu hỏi, gồm số người đã tải bản độc hại.

## Bối cảnh
Ngày 11/5/2026, từ 19:20 tới 19:26 UTC, **84 version** độc hại của **42 package** lên npm. TanStack đã dùng trusted publishing: không có token npm lâu dài để đánh cắp, và cũng không ai đánh cắp token nào.

## Ba lỗ hổng nối nhau
1. **Pull request chạy code trong vùng tin cậy.** Workflow đo kích thước bundle dùng `pull_request_target`, checkout code của fork rồi build.
2. **Cache bắc cầu sang nhánh chính.** Code đó ghi vào thư mục pnpm. Lúc job kết thúc, cache được lưu đúng key mà workflow phát hành sẽ tìm. Kẻ tấn công đưa pull request về rỗng rồi đóng, nhưng cache còn đó.
3. **Lấy token OIDC từ bộ nhớ.** Khoảng tám giờ sau, workflow phát hành chạy, khôi phục cache độc. Code trong đó đọc bộ nhớ của runner, lấy token và tự gọi npm.

Bước đăng package chính thức **không hề chạy**, vì test hỏng.

## Vì sao không bị chặn
Tác giả workflow đã đặt quyền chỉ đọc cho job. Nhưng việc lưu cache dùng token riêng của runner, không theo `permissions`. Cache lại dùng chung giữa job của pull request và nhánh `main`. Còn npm tin workflow phát hành, bất kể đoạn code nào trong đó xin token.

## Phát hiện và xử lý
- Người ngoài phát hiện sau khoảng **26 phút**. TanStack không có alert nào của mình.
- Deprecate hết 84 version mất khoảng 1 giờ 43 phút từ lúc đăng.
- npm không cho gỡ package đang có người phụ thuộc, nên phải đợi npm tự xoá; bản cuối mất hơn 4 giờ rưỡi.

TanStack nhận là may: payload làm hỏng test nên vụ việc ồn ào. Kẻ cẩn thận hơn có thể im lặng thêm nhiều giờ.

## Bài học cho SWE
- Khi workflow phát hành dùng cache thì tách cache đó khỏi mọi job chạy code của pull request (vì cache đi qua được ranh giới mà quyền không đi qua).
- Khi dùng trusted publishing thì vẫn theo dõi mỗi lần đăng, đối chiếu với bước đã chạy (vì mọi code trong workflow đều xin được token).

## Liên quan
- [[supply-chain-va-lo-hong]] · [[su-co-va-postmortem]] · [[ci-va-build-quy-mo-lon]]
- [[posthog-2025-shai-hulud]] (cùng lỗi `pull_request_target`) · [[rust-2026-miri-cache-lo-secret]] (cache CI làm lộ secret)
