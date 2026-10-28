# Engineering Blog Wiki — schema

Wiki tri thức về cách hệ thống của các công ty tiến hoá từ đơn giản đến phức tạp, xây từ engineering blog.
LLM viết và bảo trì toàn bộ `wiki/`. Người chỉ thêm nguồn vào `raw/` và đặt câu hỏi.

**Bắt đầu session mới: đọc `HANDOFF.md`** (hiện trạng, cách chạy tools, quy ước bổ sung, việc tiếp theo).

## Cấu trúc thư mục

```
raw/                 # nguồn gốc, KHÔNG BAO GIỜ sửa. Mỗi bài 1 file <slug>.md
wiki/
  index.md           # mục lục — đọc file này ĐẦU TIÊN khi query
  log.md             # nhật ký append-only: ingest / query / lint
  overview.md        # lộ trình tổng: từ đơn giản → phức tạp
  sources/<slug>.md  # 1 trang / 1 bài nguồn
  companies/<co>.md  # timeline kiến trúc của 1 công ty
  concepts/<c>.md    # 1 pattern / bài toán, xuyên nhiều công ty, theo thời gian
  deep-dives/<slug>.md  # bài tổng hợp trả phí (mỗi thứ Tư), xuyên nhiều nguồn
tools/               # script crawl, build
```

## Quy ước

- Slug: `<cong-ty>-<nam>-<mo-ta-ngan>`, chữ thường, không dấu, gạch nối.
- Link nội bộ dùng wikilink Obsidian: `[[slug]]`. Mọi wikilink phải trỏ tới file có thật.
- Ngôn ngữ: tiếng Việt; giữ nguyên thuật ngữ kỹ thuật tiếng Anh (sharding, fan-out, GC...).
- Mỗi trang có frontmatter YAML. Trục thời gian là xương sống: luôn ghi `year`.
- Mỗi nhận định trong trang concept/company phải dẫn về ít nhất một `[[source]]`.
- Ý kiến riêng của một công ty (ví dụ lý do bỏ Postgres của Uber) ghi rõ "theo X", không trình bày như sự thật chung.
- Số liệu (QPS, số node, số user) ghi kèm năm.

## Template

### sources/<slug>.md
```yaml
---
type: source
company: Discord
year: 2017
stage: "2. Tăng trưởng"     # 1. Khởi đầu | 2. Tăng trưởng | 3. Quy mô lớn | 4. Điều chỉnh
difficulty: Trung bình
url: https://...
concepts: [chon-database-theo-workload]
fulltext: false             # true khi raw/ đã có toàn văn
read_via: browser           # (tuỳ chọn) site chặn crawler: đã đọc toàn văn qua trình duyệt,
                            # raw/ vẫn chỉ là tóm tắt; không chép nguyên văn bài vào raw/
---
```
Các mục: Bối cảnh · Thay đổi chính · Vì sao · Bài học cho SWE · Liên quan.

### companies/<co>.md
Frontmatter `type: company`. Mục: Mạch tiến hoá (đoạn văn) · Timeline (bảng năm/giai đoạn/thay đổi/nguồn) · Concept liên quan.

### concepts/<c>.md
Frontmatter `type: concept`. Mục: Bài toán · Diễn tiến theo thời gian (sắp theo năm, xuyên công ty) · Các lựa chọn và đánh đổi · Quy tắc rút ra · Câu hỏi mở.

### deep-dives/<slug>.md
```yaml
---
type: deep-dive
is_premium: true
format: "Bài học xuyên sự cố + lộ trình đọc"   # (tuỳ chọn) dạng bài
written: 2026-10-28
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"      # MỘT giá trị hợp lệ: Cơ bản | Dễ | Trung bình | Khó | Nâng cao
concepts: [slug-concept, ...]
sources: [slug-source, ...]
---
```
Tổng hợp riêng của wiki, không dịch hay tóm một bài; mọi chi tiết dẫn `[[source]]`, phần của wiki ghi rõ nhãn "tổng hợp/nhận định/minh hoạ của wiki", cuối trang có bảng ghi công kèm link bài gốc. Phải có ít nhất một link vào từ overview hoặc concept. Index chỉ liệt kê **tiêu đề** (không mô tả, không kết luận) vì index có thể nằm ở phía miễn phí. Site builder: `is_premium: true` không vào sitemap/RSS/feed công khai.

## Quy trình

### Ingest (thêm 1 nguồn)
1. Đọc `raw/<slug>.md`.
2. Tạo/cập nhật `wiki/sources/<slug>.md` theo template.
3. Cập nhật `companies/<co>.md` (thêm dòng vào `ADD`/`STORY` trong `tools/build_companies.py` rồi chạy nó): chèn dòng timeline đúng thứ tự năm, sửa đoạn "Mạch tiến hoá" nếu nguồn mới đổi câu chuyện.
4. Với mỗi concept liên quan: chèn vào "Diễn tiến theo thời gian" đúng vị trí năm (sắp theo **năm bắt đầu** của mốc, ví dụ `2008→2016` xếp theo 2008); tạo concept mới nếu ≥2 nguồn cùng nói về một pattern chưa có trang.
5. Cập nhật `index.md`; append 1 dòng vào `log.md`: `- YYYY-MM-DD ingest <slug> — <đã sửa những trang nào>`.

### Query
1. Đọc `index.md` → mở concept/company liên quan → mở source khi cần chi tiết.
2. Nếu wiki không đủ, tìm trong `raw/` (grep hoặc qmd).
3. Trả lời có dẫn `[[slug]]`. Câu trả lời có giá trị lâu dài → lưu thành trang concept mới, ghi log.

### Lint
- Wikilink hỏng, trang mồ côi (không ai link tới).
- Source chưa gắn concept; concept chỉ còn 1 nguồn.
- Mâu thuẫn giữa các nguồn → ghi vào "Câu hỏi mở", không tự chọn bên.
- Source có `fulltext: false` → ưu tiên crawl toàn văn rồi ingest lại (thử `--only <slug> --force`; site chặn bot thì đọc qua trình duyệt, ghi `read_via: browser`).
- Raw có xử lý đặc biệt (bỏ phần trafilatura trích lặp, thiếu khối mã nguồn, chọn một trong hai bản trích…) thì ghi `fulltext_note: "..."` (tuỳ chọn) vào frontmatter của raw; `tools/fetch_urls.py` tự bỏ phần lặp (`undouble`) nhưng không tự ghi note.
- `stage`, `difficulty`, `tags` lấy theo sheet "Bài chọn lọc", không tự đặt. Nguồn từ "Roadmap đọc" (sheet không có hai cột này) thì wiki tự đánh giá và ghi `assessed_by: wiki` + `roadmap: <giai đoạn đọc>`. Bài không ghi ngày thì ghi `year_note` nói rõ năm lấy từ đâu. Năm trong timeline company phải có trong bài; không rõ thì ghi "(năm không nêu)".
