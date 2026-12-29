---
type: "source"
company: "Mixpanel"
year: 2019
year_note: "Bài ghi đăng lần đầu ngày 18/7/2019."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://medium.com/mixpaneleng/petabyte-scale-data-deduplication-mixpanel-engineering-e808c70c99f8"
tags: "Deduplication, Lambda architecture, Compaction, Columnar storage"
concepts: ["idempotency-va-dedup", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Nhận hết event, đánh dấu bản trùng lúc compaction, bỏ qua lúc đọc (Mixpanel, 2019)

**[[mixpanel]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/mixpaneleng/petabyte-scale-data-deduplication-mixpanel-engineering-e808c70c99f8)

> Số liệu là theo Mixpanel, 2019.

## Bối cảnh
Client của Mixpanel gửi lại event tới khi nhận 200 OK, nên có bản trùng. Hệ nhận hơn 1 triệu event mỗi giây.

Cách phổ biến là chặn lúc nhận bằng một kho ID. Mixpanel không theo, vì nó chỉ bắt được trong một cửa sổ, bỏ rồi không lấy lại được, và thêm một service phải sống 24/7.

## Thay đổi chính
Hai bản trùng luôn cùng project, cùng user, cùng thời điểm. Database của Mixpanel vốn chia shard theo đúng ba thứ đó, nên bản trùng **luôn nằm chung shard**.

1. Mọi event được ghi vào file append-only, kể cả bản trùng.
2. Tiến trình nền gộp chúng thành file dạng cột. Nó giữ một tập ID trong RAM cho phần đang gộp, gặp lại thì bật một bit "trùng".
3. Query đọc file dạng cột và bỏ qua dòng có bit đó.
4. Với phần append-only còn nhỏ, query tự dedup bằng hash.

## Cái giá
- File có 2% bản trùng thì gộp nền lâu hơn 4–10%.
- Đọc thêm một bit làm query chậm khoảng 2%.
- Bản trùng vẫn chiếm chỗ. Đó là chủ ý.

## Bài học cho SWE
- Khi bản trùng chắc chắn nằm chung shard thì dedup trong shard (vì khỏi cần một kho ID toàn cục).
- Khi luật dedup có thể sai thì đánh dấu thay vì xoá (vì đánh dấu thì bỏ được).

## Liên quan
- [[idempotency-va-dedup]] · [[pipeline-du-lieu-va-analytics]]
- [[segment-2017-dedup-kafka-rocksdb]] (dedup lúc nhận)
