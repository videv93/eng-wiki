---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-11-03 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2026/11/03/ml-applications/f3-lightning-how-meta-accelerates-ads-ml-features-to-production/"
tags: "Feature store, DAG, Deployment granularity, Deduplication, CPU cache locality, Compiler"
concepts: ["nen-tang-ml", "deploy-va-release-an-toan", "he-thong-do-tre-thap"]
fulltext: true
---
# F3 Lightning: mỗi feature một release mà vẫn chung execution (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/11/03/ml-applications/f3-lightning-how-meta-accelerates-ads-ml-features-to-production/)

> Theo Meta, 2026. Feature framework của ads ranking.

## Bối cảnh
F3 compile mọi feature thành một DAG gộp để phép tính trùng chỉ chạy một lần. Nhưng graph đó cũng là đơn vị release: một định nghĩa hỏng chặn tất cả. Từ vài trăm lên hơn 20.000 feature, lỗi build ngày càng thường.

## Thay đổi chính
Mỗi feature compile thành config riêng, validate, ship, rollback độc lập. Prototype đầu tốn CPU hơn hẳn vì không còn chia sẻ, nên gộp lại lúc khởi động:
1. Compiler đặt identifier theo nội dung phép tính (operation, tham số, identifier của input).
2. Service topological sort thành một execution plan phẳng; node lỗi chỉ làm phần phụ thuộc nó "not ready".
3. Một buffer mỗi request thay container riêng từng feature.
4. Identifier đổi thành index mảng ngay lúc khởi động.

## Vì sao
Sau bước 2 không còn phép tính lặp mà CPU vẫn cao: kết quả nằm rải rác nên mỗi bước là một cache miss. Buffer chung trả lại locality, lookup bằng index bỏ hashing trên request path. Feature tương đương lên production nhanh hơn khoảng 3,6 lần, chi phí compute infrastructure không tăng.

## Cái giá
Lúc khởi động phải dựng plan; một plan chung cần cơ chế fault isolation.

## Bài học cho SWE
- Khi một artifact quyết định cả cách chạy lẫn lúc ship thì tách hai thứ (vì một lỗi sẽ chặn mọi phần còn lại).
- Khi việc giống nhau ở mọi request thì làm một lần lúc khởi động (vì request path không phải trả).

## Liên quan
- [[nen-tang-ml]] · [[deploy-va-release-an-toan]] · [[he-thong-do-tre-thap]]
- [[meta-2026-template-driven-ml]]
