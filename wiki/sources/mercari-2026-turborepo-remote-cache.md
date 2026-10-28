---
type: "source"
company: "Mercari"
year: 2026
year_note: "Ngày đăng 2026-02-16 (trong URL); bài ghi chú viết từ 3/2025, chi tiết phản ánh tổ chức lúc đó."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.mercari.com/en/blog/entry/20260216-turborepo-remote-cache-accelerating-ci-to-move-fast/"
tags: "Turborepo, Remote cache, Monorepo, GitHub Actions, Ephemeral runner, Workload Identity, Sidecar, Cache pollution, Data transfer cost, Modularization"
concepts: ["ci-va-build-quy-mo-lon", "cache-va-invalidation"]
fulltext: true
---
# Turborepo Remote Cache: Accelerating CI to Move Fast

**[[mercari]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.mercari.com/en/blog/entry/20260216-turborepo-remote-cache-accelerating-ci-to-move-fast/)

> Dự án thực tập của đội Web Platform, viết 3/2025, đăng 2/2026. Cùng chủ đề runner tạm với [[mercari-2026-cache-ci-image-runner-tam]].

## Bối cảnh
- Nhiều repo web của Mercari là monorepo dùng **Turborepo** (song song hoá task, cache theo task). Runner GitHub Actions tự host là **runner tạm**, nên cache cục bộ của Turborepo mất sau mỗi job; action cache chung của GitHub không hiểu phụ thuộc giữa task. Mercari không dùng Vercel (nơi có remote cache được quản lý sẵn), nên phải tự host.

## Thay đổi chính
- **Ba phương án cho server cache:**
  - *Microservice trên GKE* như thông lệ công ty: cluster CI ở Mỹ, cluster GKE chính ở Nhật, nên latency cao và phí truyền dữ liệu **0,08 USD/GiB** quá đắt; một server chung cho mọi repo còn gây **cache pollution** và khó phân quyền.
  - *Cloud Run ở Mỹ*: rẻ về truyền dữ liệu, nhưng muốn tách cache theo repo thì phải có rất nhiều instance, tốn compute.
  - *Custom GitHub Action* (chọn): chạy chính server cache **ngay trong job**, lưu artifact trên storage của Google Cloud qua Workload Identity sẵn có của runner. Họ thừa nhận cách này "khác thường" nhưng rẻ và nhanh nhất.
- **Hai dạng:** action JavaScript khởi động server như tiến trình Node.js nền và tự đặt `TURBO_API`, `TURBO_TOKEN`, `TURBO_TEAM` (người dùng chỉ thêm một bước vào workflow); với build trong Docker thì chạy server như **container sidecar** chung network namespace, khởi động sau bước lấy credential (nên không dùng service container của GitHub, vốn khởi động từ đầu job).

## Kết quả (theo Mercari)
- Trên monorepo của chính đội: build vốn nhanh, cải thiện ít dù tỉ lệ cache hit cao.
- Trên một repo lớn, module hoá tốt: thời gian task Turbo giảm khoảng **50%**, tổng thời gian job giảm khoảng **30%**.
- Khi thay đổi chạm nhiều package, có lúc **chậm hơn**: server cache mất khoảng **10 giây** khởi động, ăn hết lợi ích với task ngắn; họ tính viết server nhẹ hơn.
- Repo có một ứng dụng lớn không phụ thuộc package nội bộ thì gần như không lợi gì; theo họ, đây là động lực để module hoá.

## Vì sao
- Cache theo task chỉ có ích khi codebase chia thành nhiều đơn vị có ranh giới phụ thuộc rõ; với runner tạm, cache phải nằm ngoài máy ([[ci-va-build-quy-mo-lon]], [[cache-va-invalidation]]).
- Chỗ đặt server cache quyết định chi phí: phí truyền giữa vùng có thể lớn hơn mọi tiết kiệm.

## Bài học cho SWE
- Tách cache theo repo để tránh nhiễm chéo và đơn giản hoá phân quyền.
- Đo chi phí cố định của chính cơ chế cache (khởi động 10 giây) so với task ngắn nhất.
- Remote cache không thay được module hoá; nó khuếch đại lợi ích của module hoá.

## Liên quan
- [[mercari-2026-cache-ci-image-runner-tam]] · [[uber-2022-giam-nua-ci-go-monorepo]] (remote cache Bazel) · [[soundcloud-2019-gradle-cache-miss-phan-1]] (cache có mà không trúng)
- [[ci-va-build-quy-mo-lon]] · [[cache-va-invalidation]]
