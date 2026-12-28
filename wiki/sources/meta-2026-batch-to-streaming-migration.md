---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-12-14 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2026/12/14/data-infrastructure/from-batch-to-streaming-reusing-a-migration-methodology-at-meta-scale/"
tags: "XStream, RocksDB, ZippyDB, Shadow, Reverse shadow, Cutover, Rollback, Backfill"
concepts: ["migration-khong-downtime", "stream-processing"]
fulltext: true
---
# Dùng lại phương pháp migrate batch cho streaming pipeline (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/12/14/data-infrastructure/from-batch-to-streaming-reusing-a-migration-methodology-at-meta-scale/)

> Theo Meta, 2026. Số đo là trên pipeline ads ranking của Meta.

## Bối cảnh
Pipeline streaming stateful tính signal cho ads ranking giữ state trong ZippyDB, mỗi lookup và update là một network request, capacity đặt theo peak. XStream chuyển state sang RocksDB trên local disk, backup định kỳ lên cloud storage. Phần khó là chuyển hàng trăm pipeline đang chạy mà không downtime.

## Thay đổi chính
Giữ vòng đời shadow → reverse shadow → cleanup từ đợt migrate data ingestion, viết lại phần phụ thuộc thời gian:
1. Cutover theo event time: bản cũ bỏ window kết thúc sau mốc, bản mới bỏ window kết thúc trước mốc; đúng mốc thì cả hai cùng ghi.
2. Chỉ so giá trị khi hai bản ghi cùng user gần như cùng lúc, cho lệch tối đa 2% mỗi giờ; phần còn lại chỉ kiểm có mặt, thêm kiểm write volume.
3. "Không đủ dữ liệu" là một verdict riêng, có check chậm đọc cả ngày.
4. Bản cũ tiếp tục chạy dry run; state được backup đủ một cửa sổ lịch sử trước khi bản mới được ghi.
5. Rollback một lệnh: bản cũ ghi lại ngay, backfill replay event để sửa thứ bản mới đã ghi.

## Vì sao
Hai pipeline sống luôn lệch nhau vài giây, nên đòi khớp 100% sẽ chôn bug thật trong nhiễu; ngưỡng 2% đến từ 30 ngày đo, 98,5% lượt kiểm trên pipeline khoẻ nằm dưới. So hai tập rỗng thì luôn khớp, nên pipeline hỏng có thể qua cổng.

## Cái giá
Giữ bản cũ ấm ít nhất một tuần là nuôi hai hệ thống; backfill càng lâu nếu bản mới đã ghi càng lâu. Quanh mốc cutover, giá trị cũ có thể đè giá trị mới cho tới update kế tiếp của user.

## Bài học cho SWE
- Khi cutover một stream thì chia quyền ghi theo event time (vì wall clock và processing lag làm ranh giới trôi).
- Khi cổng kiểm không có đủ mẫu thì trả "chưa kết luận" (vì im lặng coi là pass sẽ thả pipeline hỏng đi qua).

## Liên quan
- [[migration-khong-downtime]] · [[stream-processing]]
- [[meta-2026-migrate-data-ingestion]] · [[meta-2020-turbine]]
