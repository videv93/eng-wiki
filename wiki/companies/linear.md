---
type: "company"
name: "Linear"
years: "2026–2026"
sources: 1
---
# Linear

## Mạch tiến hoá
Công ty làm công cụ quản lý issue cho đội phần mềm; codebase TypeScript, monorepo pnpm. Nguồn đầu tiên trong wiki (2026) kể lại việc CI thành bottleneck khi agent làm số PR và số test tăng nhanh: test suite gần gấp bốn trong năm, nên Linear tối ưu CI như một hệ thống (runner nhanh hơn, cắt critical path, bớt setup lặp lại, chia shard sau khi setup rẻ) [[linear-2026-ci-thanh-bottleneck-vi-ai]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2026 | 2. Tăng trưởng | CI thành bottleneck vì AI: test suite gần gấp bốn, Linear cắt gate trên critical path, setup mỗi shard từ 110–140 s xuống khoảng 40 s rồi tăng lên tám shard, thêm Vitest isolate:false opt-in; PR chờ CI từ hơn 6 xuống hơn 5 phút (bài 9/2026). | [[linear-2026-ci-thanh-bottleneck-vi-ai]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
