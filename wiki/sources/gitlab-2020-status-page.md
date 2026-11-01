---
type: "source"
company: "GitLab"
year: 2020
year_note: "datePublished 2020-04-29 (đăng lại 2020-05-08 từ blog GitLab Unfiltered); sheet không ghi năm."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://about.gitlab.com/blog/how-we-built-status-page-mvc/"
tags: "status page, incident communication, background job, JSON tĩnh, S3, phụ thuộc ngoài, dogfooding, VueJS"
concepts: ["xu-ly-su-co-va-on-call"]
fulltext: true
---
# How we built Status Page

**[[gitlab]] · 2020 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://about.gitlab.com/blog/how-we-built-status-page-mvc/)

> Bài giới thiệu một tính năng của sản phẩm GitLab (Ultimate), nhưng khách hàng đầu tiên là chính đội vận hành GitLab.com; ghi chú này giữ phần thiết kế.

## Bối cảnh
- Incident của GitLab.com được xử lý trong issue của một project công khai; on-call engineer tự đăng cập nhật lên status.gitlab.com mỗi 15 phút. Người xử lý mất thời gian đổi công cụ và chép lại thông tin.
- Dùng project công khai cho incident có hại: tải dồn vào instance đúng lúc khó khăn, chi phí cao, **không xem được cập nhật khi chính GitLab sập**, và thông tin nhạy cảm trong thảo luận lộ ra trong khi lỗ hổng chưa vá.

## Thay đổi chính
- Yêu cầu rút từ đội nội bộ: cập nhật ở một nơi (issue incident), chọn được bình luận nào công khai, hiện đủ loại nội dung (ảnh, chart nhúng).
- Làm spike trước; các status page open source không đáp ứng đủ nên tự viết. Cân năm cách lấy dữ liệu (webhook do người dùng dựng, alert từ Alertmanager, status page tự giám sát service, đẩy markdown/gọi API tay, CI job theo lịch) và bỏ cả năm vì cần thao tác tay, tốn tài nguyên CI, hoặc quá phức tạp.
- Chọn: **background job** chuyển mô tả issue và các bình luận được đánh dấu công khai thành JSON, đẩy lên object storage. Frontend (VueJS, dùng thư viện UI của GitLab) là app tĩnh riêng, repo riêng, giấy phép MIT, đọc các file JSON đó.
- Chỉ hỗ trợ Amazon S3: GitLab.com chạy trên Google Cloud, nên trang trạng thái phải sống được khi Google Cloud (và GitLab.com) sập.

## Vì sao
- Theo GitLab: không over-engineer, và người xem thấy cập nhật gần như ngay khi on-call engineer viết vào issue.

## Bài học cho SWE
- Kênh báo incident không được phụ thuộc vào hệ đang incident: khác nhà cung cấp cloud, nội dung tĩnh, không gọi về backend chính.
- Cho người xử lý viết một lần ở chỗ họ đang làm việc, còn việc phát hành ra ngoài là một bước sinh tự động có lọc.

## Liên quan
- [[xu-ly-su-co-va-on-call]]
- [[cloudflare-2025-outage-dashboard-api]] (phụ thuộc cứng lúc incident) · [[gitlab-2017-postmortem-mat-du-lieu-db]] · [[dropbox-2021-incident-management]]
