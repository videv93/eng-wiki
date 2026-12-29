---
type: "source"
company: "GitHub"
year: 2021
year_note: "Ngày đăng 2021-04-27 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://github.blog/engineering/infrastructure/ship-code-faster-safer-feature-flags/"
tags: "Feature flag, Dark shipping, Trunk-based, Technical debt, rubocop-ast"
concepts: ["feature-flag-va-dynamic-config", "deploy-va-release-an-toan"]
fulltext: true
---
# Feature flag ở GitHub: chọn đúng đối tượng để bật (GitHub, 2021)

**[[github]] · 2021 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://github.blog/engineering/infrastructure/ship-code-faster-safer-feature-flags/)

> Theo GitHub, 2021.

## Bối cảnh
GitHub deploy suốt ngày đêm. Rollback một lần deploy mất vài phút và chặn các deploy khác; tắt flag mất vài giây và không ảnh hưởng ai.

## Cách dùng
- **Không giữ feature branch lâu.** Việc lớn được chia thành PR nhỏ, merge sau flag.
- **CI chạy hai build:** một tắt hết flag, một bật hết flag, để cả hai nhánh code đều được test.
- **Rollout theo mức:** từng cá nhân, nhân viên, nhóm beta, rồi phần trăm. Đổi phần trăm thì báo lên kênh deploy.
- **Dark shipping:** bật theo phần trăm *lời gọi* thay vì theo người, cho thay đổi không ai nhìn thấy như sửa một query.

## Chọn đối tượng
Flag không chỉ gắn với user mà còn với repository, tổ chức, hay GitHub App:
- Đổi giao diện thì bật theo user.
- Đổi **cách lưu dữ liệu** thì bật theo repository, nếu không cùng một repository sẽ có dữ liệu kiểu mới của người này và kiểu cũ của người kia.
- Bật cho repository của nhân viên thì chỉ chọn repository private, để không lộ tính năng.

## Cái giá
- **Lúc chạy:** metadata của flag nằm ở MySQL, có memcached. Flag bật cho rất nhiều đối tượng, như GitHub Actions, phải query MySQL cho từng đối tượng.
- **Trong code:** flag bật xong để lại nhánh chết và test cũ. GitHub viết script dùng `rubocop-ast` để xoá nhánh và mở PR. Test cho trường hợp flag tắt thì script không xoá mà làm cho fail, để người quyết định.

## Bài học cho SWE
- Khi flag chạm vào dữ liệu thì bật theo đối tượng sở hữu dữ liệu (vì bật theo user làm dữ liệu chung lẫn hai định dạng).
- Khi thêm flag thì tính luôn việc gỡ nó (vì mỗi flag để lại một nhánh phải đọc và phải test).

## Liên quan
- [[feature-flag-va-dynamic-config]] · [[deploy-va-release-an-toan]]
- [[doordash-2026-don-feature-flag-bang-agent]] (dọn flag bằng agent)
