---
type: "source"
company: "Linear"
year: 2026
year_note: "Ngày đăng 2026-09-21 theo sheet 'Thu thập thủ công'."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "Thu thập thủ công (ngoài Roadmap đọc)"
url: "https://linear.app/now/ci-bottleneck-reworked"
tags: "CI, GitHub Actions, third-party runner, tsgo, Oxlint, critical path, sparse checkout, pnpm filter, test sharding, Vitest isolate:false, merge queue, AI coding"
concepts: ["coding-agent-trong-engineering", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# AI coding has made CI a bottleneck, so we reworked ours to keep up

**[[linear]] · 2026 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://linear.app/now/ci-bottleneck-reworked)

> Số liệu là theo Linear (2026).

## Bối cảnh
- Agent làm code ra nhanh hơn, nhưng mọi PR vẫn qua CI, nên CI thành bottleneck: chi phí tăng, người và agent chờ feedback lâu hơn. Test suite gần gấp bốn từ đầu 2026 (agent viết phần lớn test). Codebase TypeScript, monorepo pnpm.

## Thay đổi chính
- **Máy và toolchain nhanh hơn:** chuyển khỏi runner của GitHub Actions sang runner bên thứ ba (CPU, storage, cache tốt hơn): job nhanh hơn 34% trung bình. `tsgo` (compiler TypeScript native) cắt 73% median của bước `tsc`. Lint rule dựa trên type được viết lại bằng phân tích AST để ESLint bỏ TypeScript (lint API giảm 68%), rồi port sang Oxlint.
- **Rút ngắn các job đứng chắn trước mọi thứ:** job dò path thay đổi và kiểm cache nằm trên critical path của tám shard test.
  1. Giới hạn fetch depth (gate chậm nhất từ 94 s xuống 20 s), bỏ checkout ở job không cần working tree.
  2. Runner ngoài network của GitHub làm checkout đôi khi treo: thay `actions/checkout` bằng action riêng có retry kèm backoff, abort kết nối treo sau khoảng 30 s, dùng git mirror.
  3. Dời bước ghi cache marker ra job không chặn gì, bớt 42 s trên đường merge.
- **Bớt setup lặp lại:** base image có sẵn Postgres client; chỉ cài package API (44–73 s xuống 16–18 s); bỏ cache `node_modules` vì restore (khoảng 28 s) chậm hơn cài lọc (khoảng 7,5 s); nạp schema snapshot thay vì chạy lại migration (12 s xuống 1–2 s); gộp bảy check nhỏ vào hai job (khoảng 87.000 runner-minute mỗi tháng, 11,8% tổng CI).
- **Chạy test hiệu quả hơn:** Vitest chia việc theo file nên tách file lớn, tăng lên tám shard; thêm project opt-in `isolate: false` để file an toàn dùng chung module registry. Đây là cải thiện lớn nhất (shard chậm nhất từ 300–379 s xuống khoảng 195 s).

## Vì sao
- Thêm shard chỉ có lời khi chi phí cố định mỗi shard thấp: ở 110–140 s setup, tám shard tốn 15–19 phút runner chỉ để setup. Setup giờ khoảng 40 s, nên tám shard tốn ít setup hơn bốn shard trước kia.
- `isolate: false` rủi ro correctness cao nhất: mỗi file opt-in bằng comment, thêm teardown cho state dùng chung, file dùng fake timer giữ ở project cô lập; skill của agent được sửa để test agent viết theo cùng ràng buộc.
- Kết quả: thời gian chờ PR từ hơn 6 phút xuống hơn 5 phút dù suite gần gấp bốn, runner time mỗi test giảm khoảng một nửa; không làm gì thì suite hôm nay mất khoảng 11 phút.

## Bài học cho SWE
- Khi agent tăng số PR thì xem CI như một hệ thống và tối ưu critical path trước (job gate, checkout, bước không cần chặn merge), vì một gate chậm làm chậm mọi shard phía sau.
- Khi định tăng song song bằng thêm shard thì cắt chi phí setup mỗi shard trước, vì shard nhân đôi thì setup cũng nhân đôi.

## Liên quan
- [[coding-agent-trong-engineering]] · [[ci-va-build-quy-mo-lon]]
- [[github-2026-git-cho-agent]] (tải Git do agent sinh ra)
