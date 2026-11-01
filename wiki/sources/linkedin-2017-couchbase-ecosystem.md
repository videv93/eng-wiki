---
type: "source"
company: "LinkedIn"
year: 2017
year_note: "Năm theo URL (/blog/2017/12/). Mốc 2012 (bắt đầu dùng Couchbase) theo bài. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.linkedin.com/blog/2017/12/couchbase-ecosystem-at-linkedin"
tags: "Couchbase, caching platform, SaltStack, range, li-couchbase-client, amf-cbstats, inGraphs, AutoAlerts, dashboard generator, Macy's fleet view"
concepts: ["cache-va-invalidation", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Couchbase Ecosystem at LinkedIn

**[[linkedin]] · 2017 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.linkedin.com/blog/2017/12/couchbase-ecosystem-at-linkedin)

## Bối cảnh
- LinkedIn dùng Couchbase từ **2012**. Năm 2017: **hơn 10 triệu query/giây, hơn 200 cluster** (production, staging, corp), cluster từ 3 tới 72 node. Dùng làm cache backend cho recruiter và jobs, counter cho cơ chế chống tấn công, và cả làm source of truth cho một số ứng dụng nội bộ.

## Thay đổi chính
- Để số cluster tăng mà vận hành không tăng theo, team Couchbase-SRE dựng một hệ sinh thái quanh nó:
  - **Cài đặt:** SaltStack + `range` làm kho cấu hình cluster (dữ liệu này cũng nuôi monitoring và công cụ fleet). Dự định chuyển sang hệ deploy nội bộ LID.
  - **Thư viện client** bọc client Java open source, thêm số liệu QPS, latency, lỗi phía client; client Python sẽ được bọc tương tự để có metric và tự tìm server.
  - **Monitoring:** daemon `amf-cbstats` lấy số liệu server mỗi phút đẩy vào hệ metric; công cụ sinh dashboard và alert mặc định trên inGraphs khi tạo cluster, ngưỡng chỉnh qua dữ liệu `range`.
  - **Macy's:** góc nhìn toàn fleet, báo cấu hình hoặc monitoring lệch chuẩn và mức sử dụng từng cluster.

## Vì sao
- Theo bài, thành công của Couchbase như một nền tảng cache ở LinkedIn đến từ tooling bao quanh (client, monitoring, deploy, quản lý) hơn là bản thân phần mềm.

## Bài học cho SWE
- Khi một hệ open source thành hạ tầng dùng chung, việc chính là chuẩn hoá: client bọc sẵn metric, cluster mới có sẵn dashboard và alert, một nơi thấy toàn fleet.

## Liên quan
- [[linkedin-2015-brief-history-scaling]] (Couchbase ở mid-tier rồi bị gỡ bớt) · [[linkedin-2019-authorization-quy-mo]] (Couchbase làm cache trước Espresso) · [[linkedin-2019-nuage]]
- [[cache-va-invalidation]] · [[nen-tang-noi-bo-cho-service]]
