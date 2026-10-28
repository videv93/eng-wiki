---
type: "source"
company: "Discord"
year: 2026
year_note: "Ngày trên trang: May 8, 2026 (datePublished trong metadata 2026-05-11). Trafilatura chỉ lấy được nửa sau; toàn văn tách từ HTML của trang. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Vận hành & tổ chức"
url: "https://discord.com/blog/how-discord-automates-scylladb-clusters-at-scale"
tags: "ScyllaDB, Scylla Control Plane, Rust, workflow YAML, precondition, idempotency, resumable job, SQLite, shadow cluster, rolling restart, zone-aware concurrency"
concepts: ["tu-dong-hoa-van-hanh", "deploy-va-release-an-toan"]
fulltext: true
---
# How Discord Automates ScyllaDB Clusters at Scale

**[[discord]] · 2026 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://discord.com/blog/how-discord-automates-scylladb-clusters-at-scale)

## Bối cảnh
- Đội Persistence Infrastructure 7 người vận hành Elasticsearch, Postgres và ScyllaDB; riêng ScyllaDB (tin nhắn, kênh, server, phần lớn dữ liệu user) là hàng chục cluster, hàng trăm node (2026).
- Công việc: rolling restart sau đổi cấu hình, mở rộng cluster, nâng OS, dựng **shadow cluster** (bản sao đầy đủ nhận cùng đọc/ghi như production trong thời gian ngắn) để thử bản ScyllaDB mới. Theo Discord, nhiều bug chỉ hiện ở tải của họ, có khi chỉ khi mọi node đã nâng cấp.
- Công cụ cũ là script Python/bash/Perl tích luỹ dần: dễ chạy sai thứ tự hoặc sai node, không kiểm điều kiện trước; hỏng giữa chừng là làm lại từ đầu; thêm thao tác mới bằng cách chép script. Dựng shadow cluster tốn khoảng 36 giờ công.

## Thay đổi chính
- **Scylla Control Plane (SCP)**, viết bằng Rust, ba lớp:
  - **Task** (một đơn vị việc trên một node hoặc cả cluster) khai báo `preconditions()` (ví dụ node quorum-safe, cluster bình thường) chạy mỗi lần, ai gọi cũng vậy. Bắt buộc **idempotent** để retry an toàn. **Condition** là task chờ trạng thái (ví dụ compaction về mức bình thường) bằng cách poll API Scylla/Prometheus, có cửa sổ thành công liên tục và timeout, thay cho `sleep` cứng.
  - **Workflow** khai báo bằng YAML (retry, abort, song song, biến template) để đổi tham số không cần build lại binary.
  - **Job** là một lần chạy workflow trên một cluster, có targeting theo node/zone; `concurrency_unit: zone` + `concurrency_limit` diễn tả "mỗi lần một zone, tối đa N node" để không mất quorum.
- Trạng thái job lưu trong **SQLite** cạnh binary: bị gián đoạn thì resume đúng chỗ, task đã xong không chạy lại. Chọn file DB vì đơn giản, không phụ thuộc ngoài.
- Phân loại lỗi **recoverable** (retry) và **unrecoverable** (dừng ngay, webhook vào kênh ops, tag người chạy). Theo Discord, webhook thay đổi trải nghiệm: không còn ngồi canh terminal hai giờ.
- Thêm node: join từng node một, theo zone, chờ `is-up-normal` liên tục 60 giây (timeout 24 giờ), báo on-call trước mỗi lần join.
- Đã tự động: dựng cluster mới, mở rộng cluster, rolling nâng Ubuntu, rolling restart, các xử lý thường gặp. Việc 36 giờ còn dưới 2 giờ, phần lớn là chờ bootstrap. Tiếp theo: vòng đời shadow cluster hoàn toàn tự động, join theo lô nhỏ xen repair.

## Vì sao
- Tải vận hành tăng còn đội không tăng; theo Discord, giao từng phần dùng được ngay (incremental delivery) là điều kiện để framework được dùng thật.

## Bài học cho SWE
- Precondition nằm trong định nghĩa task, không phụ thuộc người chạy nhớ kiểm.
- Thao tác dài trên cluster lớn chắc chắn bị gián đoạn: cần trạng thái bền và idempotency để resume.
- Phân loại lỗi đúng quan trọng: retry vòng lặp trên trạng thái hỏng thật có thể gây hại.
- Shadow cluster với traffic thật là cổng kiểm trước khi đổi phiên bản DB.

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[deploy-va-release-an-toan]]
- Dữ liệu trên ScyllaDB: [[discord-2023-trillions-messages]]; đĩa cho ScyllaDB: [[discord-2022-super-disk]]
