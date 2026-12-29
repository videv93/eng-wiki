---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-12-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2018/12/13/data-infrastructure/hyperloglog/"
tags: "HyperLogLog, HLL, Presto, APPROX_DISTINCT, APPROX_SET, Cardinality estimation, Count distinct, Sketch, LogLog, Sparse layout, Dense layout, Roll-up, Hive"
concepts: ["query-planner-va-hieu-nang-truy-van", "pipeline-du-lieu-va-analytics", "counter-va-aggregation-gan-dung"]
fulltext: true
---
# HyperLogLog in Presto: A significantly faster way to handle cardinality estimation (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/12/13/data-infrastructure/hyperloglog/)

> Số liệu là "theo Facebook", năm 2018. Phần lớn bài giải thích toán của HLL; ở đây chỉ giữ cơ chế cần để hiểu quyết định.

## Bối cảnh
- Đếm số phần tử khác nhau (ví dụ số người vào Facebook trong một tuần, mỗi người đăng nhập nhiều lần) bằng SQL thường trên một máy sẽ mất nhiều ngày và hàng terabyte bộ nhớ. Sort hay giữ tập phần tử đã gặp đều quá tốn CPU hoặc RAM.
- Presto đã dùng HyperLogLog (HLL) bên dưới `APPROX_DISTINCT`: theo bài, phép tính trên còn 12 giờ với dưới 1 MB bộ nhớ, có query xong trong vài phút, kể cả các query phân tích hàng nghìn A/B test. Nhưng sketch HLL bị giấu bên trong, nên mỗi lần đếm lại phải quét lại dữ liệu gốc.

## Thay đổi chính
**Cơ chế HLL, rút gọn:**
1. Hash từng phần tử; vài bit đầu của hash chọn một trong *m* bucket.
2. Mỗi bucket giữ độ dài dãy bit 0 dài nhất thấy được ở phần còn lại (dãy *k* số 0 trung bình xuất hiện một lần mỗi 2^k phần tử khác nhau).
3. Ước lượng bằng trung bình điều hoà của các bucket, giảm ảnh hưởng của giá trị ngoại lai. Khoảng 1 KB bộ nhớ, bất kể dữ liệu lớn cỡ nào.
4. Hợp hai sketch là lấy max từng bucket, không mất thông tin, nên tính song song trên nhiều máy rồi gộp được.

**Presto mở sketch ra cho người dùng:** `APPROX_SET` trả sketch, `MERGE` hợp sketch, `CARDINALITY` ra con số, cast sang `VARBINARY` để lưu trong table Hive. Sketch bắt đầu ở dạng sparse (gần như đếm chính xác khi ít giá trị) và tự chuyển sang dense (bucket cố định, lưu delta 4 bit so với giá trị nhỏ nhất, phần vượt vào danh sách overflow) khi vượt ngưỡng bộ nhớ. Kiểu `P4HYPERLOGLOG` luôn dense cho ai cần một format cố định để đọc ở nơi khác.

## Vì sao
- Vì hợp sketch không mất mát, chỉ cần quét dữ liệu một lần ở mức chi tiết nhất rồi roll up. Ví dụ trong bài: đếm job theo server, cluster, data center bằng `GROUPING SETS` phải quét nhiều lần; lưu sketch theo (cluster, server) thì mức cluster chỉ cần gộp 1.000 dòng thay vì quét lại 1.000.000 dòng.
- Lưu sketch theo ngày hay tuần cho phép đếm trên khoảng ngày bất kỳ (7, 28, 84 ngày, nửa đầu tháng 7) mà không đụng dữ liệu gốc, kể cả khi dữ liệu gốc có retention ngắn.
- Kết quả: tuỳ bài toán, nhanh hơn từ 7 tới 1.000 lần.
- Cái giá: kết quả là xấp xỉ. Standard error đo được khoảng 2,3% với `APPROX_DISTINCT` (dense khoảng 8 KB) khi trên 256 giá trị, bằng 0 khi dưới 256 (sparse là chính xác); `APPROX_SET` dùng 4.096 bucket nên khoảng 1,6%.

## Bài học cho SWE
- Khi pipeline phải đếm distinct ở nhiều mức gộp hoặc nhiều cửa sổ thời gian, lưu sketch có thể merge thay vì con số cuối, vì con số distinct không cộng được còn sketch thì gộp được.
- Khi chấp nhận xấp xỉ, ghi rõ sai số theo cấu hình (số bucket), vì sai số là tham số người dùng chọn chứ không phải lỗi.

## Liên quan
- [[counter-va-aggregation-gan-dung]]
- [[query-planner-va-hieu-nang-truy-van]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2013-presto]] · [[meta-2009-hive]]
