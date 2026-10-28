---
type: "source"
company: "GitLab"
year: 2019
year_note: "Trang ghi 'Published on: July 16, 2019' và nội dung nói bật tích hợp ngày 24/6/2019; URL trong sheet có ngày 2020/04/28 (đã redirect về /blog/elasticsearch-update/). Wiki dùng năm 2019."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://about.gitlab.com/blog/2020/04/28/elasticsearch-update/"
tags: "Elasticsearch, Selective indexing, Dogfooding, Production readiness review, Backfill, Staging drift, Rollout"
concepts: ["ha-tang-tim-kiem", "deploy-va-release-an-toan"]
fulltext: true
---
# Update: Elasticsearch lessons learnt for Advanced Global Search

**[[gitlab]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://about.gitlab.com/blog/2020/04/28/elasticsearch-update/)

> Phần 2 trong hai bài; phần 1 (3/2019): [[gitlab-2019-elasticsearch-phan-1]].

## Bối cảnh
- Deadlock "con gà quả trứng": muốn giảm kích thước index thì cần dữ liệu từ một deployment thật, mà chưa có deployment thật vì index quá lớn. Phản hồi khách và test nhỏ không đủ; dogfooding là cách tốt nhất.

## Thay đổi chính
- **Index chọn lọc theo project và group** (từ bản 12.0), để bật trên GitLab.com mà không phải index tất cả.
- Ngày **24/6/2019** bật cho group `gitlab-org`: khoảng 500 project, **2,2 triệu document, 15 GB**, dễ quản trị. Việc index lần đầu không suôn sẻ như mong đợi.
- Trước khi bật chạy **Production Readiness Review**: lộ ra nhiều bug cũ và regression mới, sửa trong 12.0.
- **Staging lệch xa production:** staging làm mới lần cuối hơn một năm trước, chỉ khoảng 150 project, nên một số bug và vấn đề scale chỉ lộ trên production; sửa ưu tiên ở 12.1, 12.2.
- **Tự động hoá quản trị:** khi thêm group/project vào danh sách index, GitLab tự xếp hàng tác vụ **backfill**, và tự gỡ record khi bị bỏ khỏi danh sách (trước đó phải chạy tay chuỗi rake task chậm, sai bước là kết quả thiếu); cấu hình số shard và replica ngay trong admin; thêm nút "Start indexing".
- Còn lại: khó xem trạng thái index của một project (support cần để trả lời "sao không tìm thấy"); đổi schema vẫn **re-index tất cả**, không scale khi index lớn; mục tiêu là quản lý thay đổi index như migration database. Trách nhiệm tích hợp chuyển sang một nhóm khác (Editor, Create stage).

## Bài học cho SWE
- Bật tính năng nặng trên production bằng **phạm vi nhỏ có chọn lọc** (một group nội bộ) để có dữ liệu thật và dogfood ([[deploy-va-release-an-toan]]).
- Staging nhỏ và cũ không lộ vấn đề scale; biết rõ staging lệch production bao xa.
- Đổi schema index bằng re-index toàn bộ là cách đơn giản nhất nhưng không scale; cần migration index online, như Atlassian 2026 làm sau này ([[ha-tang-tim-kiem]], [[atlassian-2026-opensearch-aosc]]).
- Backfill và dọn dẹp index phải tự động theo vòng đời của dữ liệu nguồn.

## Liên quan
- Cùng công ty: [[gitlab-2019-delayed-replication]] · [[gitlab-2019-hanh-trinh-cicd-kubernetes]] · [[gitlab-2019-tyranny-of-the-clock]]
- [[ha-tang-tim-kiem]] · [[deploy-va-release-an-toan]]
