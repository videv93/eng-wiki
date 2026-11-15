---
type: "source"
company: "Meta"
year: 2010
year_note: "Ngày đăng 2010-12-15 (trong URL); bài cũng đăng trên Hive wiki. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2010/12/15/core-infra/join-optimization-in-apache-hive/"
tags: "Hive, Map join, Common join, Shuffle, Distributed cache, Hash table, Conditional task, HIVE-1641, HIVE-1642"
concepts: ["query-planner-va-hieu-nang-truy-van", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Join Optimization in Apache Hive (2010)

**[[meta]] · 2010 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2010/12/15/core-infra/join-optimization-in-apache-hive/)

> Theo Facebook, 2010, benchmark của dự án thực tập. Hive lúc đầu: [[meta-2009-hive]].

## Bối cảnh
- Hive dịch SQL thành job MapReduce. Common join: mapper đọc các bảng và ghi cặp (join key, value); shuffle sort và merge; reducer làm join. Shuffle là phần đắt.
- Map join bỏ shuffle và reduce khi một bảng đủ nhỏ để mọi mapper giữ trong memory. Nhưng khi hàng nghìn mapper cùng đọc bảng nhỏ từ HDFS, bảng đó thành nghẽn và mapper bị timeout. Người dùng còn phải tự viết hint `/*+mapjoin(a)*/`, có khi sai hoặc quên.

## Thay đổi chính
- **HIVE-1641, map join qua distributed cache:**
  1. Một local task chạy trước job join, đọc bảng nhỏ từ HDFS vào hash table rồi serialize ra file.
  2. Khi job join khởi động, file được đẩy vào distributed cache của Hadoop, chép xuống disk local của từng máy.
  3. Mapper nạp file vào memory và join tại chỗ. Bảng nhỏ chỉ bị đọc từ HDFS một lần.
- **HIVE-1642, tự đổi sang map join theo kích thước:** lúc compile chưa biết kích thước bảng (bảng có thể là kết quả trung gian của sub-query), nên query processor sinh một conditional task chứa common join và một map join cho mỗi giả định "bảng này là bảng lớn". Lúc chạy, task chọn map join nếu tổng các bảng nhỏ không quá 25 MB, không thì chạy common join.
- **HIVE-1792:** ghi lại mỗi lần đổi sang map join (và lần map join hỏng vì mapper hết memory), để biết mỗi ngày tiết kiệm bao nhiêu CPU.

## Vì sao
- Kết quả trên benchmark: map join mới nhanh hơn bản cũ 12–26 lần, chủ yếu nhờ bỏ thành phần JDBM; join đổi được sang map join nhanh hơn 57–163%.
- Cái giá theo bài: ngưỡng 25 MB rất bảo thủ (file nén, toàn hàng khác nhau có thể hơn 100 triệu hàng), nên bỏ lỡ nhiều lần đổi được; local task giữ 2 triệu cặp key/value tốn 1,47 GB memory; file hash table tăng replica từ 3 lên 10 không đồng bộ và không đoán được thời điểm, làm mapper chạy nhanh chậm thất thường.

## Bài học cho SWE
- Khi execution plan phụ thuộc kích thước dữ liệu chưa biết lúc compile, sinh sẵn các phương án rồi chọn lúc chạy, thay vì bắt người dùng viết hint.
- Khi hàng nghìn worker cần cùng một file nhỏ, phát file một lần xuống từng máy thay vì để worker cùng đọc từ storage chung, vì một file đó sẽ thành nghẽn.

## Liên quan
- [[query-planner-va-hieu-nang-truy-van]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2009-hive]] · [[meta-2010-hadoop-three-uses]]
