---
type: "source"
company: "LinkedIn"
year: 2019
year_note: "Ngày 14/6/2019 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/open-source/star-tree-index-powering-fast-aggregations-on-pinot"
tags: "Apache Pinot, Star-tree index, Inverted index, Pre-aggregation"
concepts: ["olap-va-query-engine", "query-planner-va-hieu-nang-truy-van"]
fulltext: true
---
# Star-tree: cộng sẵn vừa đủ để latency có trần (LinkedIn, 2019)

**[[linkedin]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.linkedin.com/blog/engineering/open-source/star-tree-index-powering-fast-aggregations-on-pinot)

> Benchmark do LinkedIn tự chạy trên 48 triệu dòng TPC-H.

## Bối cảnh
Pinot phải giữ latency thấp trên bảng lớn. Các cách có sẵn đều hụt một phía:

| Cách | Được | Hụt |
|---|---|---|
| Sorted index | Tìm nhanh, dữ liệu nằm liền nhau | Chỉ một cột |
| Inverted index | Tìm nhanh trên mọi cột | Vẫn phải cộng từng dòng khớp |
| Cộng sẵn | Đọc một dòng là xong | Số tổ hợp tăng theo hàm mũ |

Index chỉ làm nhanh bước **tìm**. Khi điều kiện lọc khớp quá nhiều dòng thì bước **cộng** mới là phần lâu.

## Thay đổi chính
Star-tree là một cây. Mỗi bậc chia dữ liệu theo một cột, theo thứ tự cấu hình trước. Ở mỗi bậc có thêm một nhánh đặc biệt, **star node**, giữ tổng khi bỏ qua cột đó.

Dựng cây:

1. Giữ lại các cột đã chọn và gộp các dòng trùng nhau.
2. Sắp theo thứ tự cột.
3. Node nào còn hơn T dòng thì chia tiếp theo cột kế, kèm một star node.

Khi có query, Pinot xem cây có đủ cột và phép tính không. Cột nào có điều kiện lọc thì đi theo giá trị; cột không nhắc tới thì đi vào star node. Cây không đủ thì query chạy theo đường thường.

**T là núm chỉnh:** T lớn thì cây nhỏ nhưng mỗi query phải đọc thêm, tối đa T dòng mỗi nhánh. Nhờ vậy lượng việc mỗi query có trần, dù bảng lớn tới đâu.

## Giới hạn
Chỉ dùng được với phép tính có kết quả trung gian cỡ cố định: tổng, đếm, min, max, trung bình, và bản gần đúng của đếm duy nhất hay percentile. Đếm duy nhất chính xác thì không, vì phải mang theo cả tập giá trị.

## Kết quả
Index tốn thêm khoảng **12%** chỗ so với không có index, 6% so với inverted index. Số đo latency nằm trong hình, phần chữ không nêu.

## Bài học cho SWE
- Khi query lọc ra quá nhiều dòng thì cộng sẵn thay vì thêm index (vì index không giảm số dòng phải cộng).
- Khi cộng sẵn thì để một ngưỡng chỉnh được giữa chỗ chứa và latency (vì cộng mọi tổ hợp sẽ nổ dung lượng).

## Liên quan
- [[olap-va-query-engine]]
- [[query-planner-va-hieu-nang-truy-van]]
- [[linkedin-2014-pinot]] · [[grab-2025-pinot-partner-gateway]] (dùng thật, tốn gần gấp đôi chỗ)
