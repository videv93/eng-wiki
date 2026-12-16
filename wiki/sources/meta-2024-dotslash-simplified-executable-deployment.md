---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-02-06 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hạ tầng phát triển"
url: "https://engineering.fb.com/2024/02/06/developer-tools/dotslash-simplified-executable-deployment/"
tags: "DotSlash, Executable deployment, Monorepo, Buck2, Chef, Content-addressable storage, Cache, CI, Rust"
concepts: ["ci-va-build-quy-mo-lon", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# DotSlash: phân phối executable bằng file mô tả (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/02/06/developer-tools/dotslash-simplified-executable-deployment/)

> Theo Meta, 2024. Bài nêu quy mô "hàng trăm triệu lần chạy mỗi ngày" nhưng không có số đo thời gian hay kích thước repo.

## Bối cảnh
Meta cần đưa rất nhiều tool command line (của mình và bên thứ ba) tới đủ loại môi trường dev. Ba cách cũ đều có giới hạn (2024):
- `buck2 run` build từ source: cập nhật tool và project dùng nó trong cùng một commit, nhưng chậm hơn nhiều so với chạy binary dựng sẵn dù đã có cache và remote execution.
- Commit binary lớn vào repo: virtual filesystem giảm bớt nhưng vẫn có ca bệnh lý, nên tốt hơn là giữ chúng ngoài repo.
- Chef recipe cài vào `/usr/local/bin` (như Buck2, Sapling): hợp với tool dùng nhiều, nhưng với long tail có thể tốn hàng chục đến hàng trăm GB disk mà ít khi chạy, khiến Chef run đắt và dễ lỗi.

## Thay đổi chính
Thay nhiều executable theo platform bằng một DotSlash file: text nhỏ bắt đầu bằng `#!/usr/bin/env dotslash`, mô tả cho từng platform `size`, `hash` (BLAKE3 hoặc SHA-256), `digest`, `format` nén và danh sách `providers`. Khi chạy:
1. Shebang biến `./node --version` thành `dotslash ./node --version`.
2. DotSlash đọc file bằng JSON parser dễ tính, chọn entry khớp OS và CPU.
3. Nó băm entry để ra đường dẫn trong cache cục bộ rồi `exec` thẳng vào đó, nên cache hit gần như chạy ngay.
4. Cache miss (`exec` lỗi `ENOENT`) thì fetch từ provider, kiểm size và digest, giải nén, `mv` nguyên tử vào cache rồi `exec` lại.

Phần lớn DotSlash file ở Meta do CI sinh: job build artifact, đẩy lên blobstore nội bộ rồi tạo diff cập nhật file; nếu mọi check sạch thì diff tự commit. File sinh ra kèm metadata về build để truy provenance. Với artifact trong content-addressable storage nội bộ, key là hash BLAKE3 cộng size, qua provider `meta-cas`. Bản open source có provider `http` và provider GitHub release (có token cho repo private), kèm GitHub Action để sinh file.

## Vì sao
DotSlash tách "tool nào, phiên bản nào" (file nhỏ nằm trong repo) khỏi "binary" (tải theo nhu cầu, xác minh hash), nên repo và disk không phình theo số tool và chỉ trả chi phí cho tool thật sự được chạy.

## Cái giá
Bài thừa nhận DotSlash không phải silver bullet; máy phải cài sẵn lệnh `dotslash` trong `$PATH`.

## Bài học cho SWE
- Khi có nhiều tool theo platform nằm trong repo hoặc cài sẵn trên mọi máy thì commit một file mô tả có digest và tải khi cần (vì repo và disk không phải mang binary ít dùng).
- Khi artifact do CI sinh thì để CI tự mở diff cập nhật file mô tả và tự land khi check sạch (vì giữ được provenance mà không cần người).

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2023-buck2]]
