---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-10-16 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/10/16/developer-tools/branching-in-a-sapling-monorepo/"
tags: "Sapling, Monorepo, Directory branching, Mergeable directory branching, sl subtree, Commit graph, Full-repo branching"
concepts: ["ci-va-build-quy-mo-lon", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Branching in a Sapling monorepo (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/10/16/developer-tools/branching-in-a-sapling-monorepo/)

> Số liệu là theo Meta, năm 2025 (bài không nêu số đo).

## Bối cảnh
- Meta làm việc trong một monorepo với một branch main duy nhất, cho unified dependency management, refactor quy mô lớn và tái dùng code. Nhưng team cần nhiều version code đồng thời.
- Branch toàn repo (**full-repo branching**) đóng băng cả những project không liên quan nên chúng nhanh cũ.
- Full-repo branching vẫn tốt cho luồng không cần merge ngược về main (ví dụ release product); Sapling hỗ trợ bằng nhóm lệnh `sl bookmark`.
- Với luồng cần merge lại main, full-repo merge tạo merge commit nhiều parent, làm commit graph rộng và phi tuyến, khiến `sl log` và `sl blame` chậm.

## Thay đổi chính
Sapling thêm **directory branching** để xem thư mục như branch, và **mergeable directory branching** để merge giữa các thư mục:
1. `sl subtree copy` copy thư mục (hoặc file) ở revision hiện tại hoặc lịch sử sang chỗ mới, ghi metadata vào commit về thư mục nguồn, revision nguồn và quan hệ copy để tái dựng đầy đủ lịch sử.
2. Cherry-pick và merge giữa các thư mục như branch, kèm xem lịch sử của từng thư mục trong ngữ cảnh các lần copy và merge.
3. Trong commit graph của monorepo, các merge này vẫn là commit tuyến tính.

## Vì sao
- Cách làm cũ của các team là copy code thành nhiều thư mục, mất công cụ quản lý branch, trùng công sức và dễ sai khi chép patch.
- Giữ commit graph tuyến tính (đa số commit chỉ có một parent) là điều kiện để các thao tác `log` và `blame` nhanh ở monorepo lớn.
- Directory branching giải được hai nhu cầu cùng lúc: patch phiên bản cũ hoặc biến thể riêng của một phần mà không phải fork toàn bộ repo.
- Cái giá: bài không nêu số liệu hiệu năng hay mức độ dùng; full-repo branching vẫn dùng cho luồng không merge ngược.

## Bài học cho SWE
- Khi nhiều team trong monorepo cần nhiều version của một phần code, branch ở mức thư mục thay vì toàn repo (vì branch toàn repo đóng băng phần không liên quan và làm phình commit graph).
- Khi thiết kế công cụ source control cho repo lớn, ưu tiên commit graph tuyến tính (vì log, blame và các thao tác lịch sử phụ thuộc vào đó).

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2014-scaling-mercurial]] · [[meta-2023-buck2]]
