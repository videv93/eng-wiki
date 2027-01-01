---
type: "source"
company: "Yelp"
year: 2026
year_note: "Ngày 21/5/2026 ghi trong bài."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://engineeringblog.yelp.com/2026/05/partition-access-visualizations.html"
tags: "S3, Access log, Storage class, Data retention, Iceberg"
concepts: ["cdc-va-lakehouse", "chi-phi-ha-tang", "data-retention-va-xoa-du-lieu"]
fulltext: true
---
# Vẽ xem ai đọc partition nào, rồi giảm 33% tiền S3 (Yelp, 2026)

**[[yelp]] · 2026 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://engineeringblog.yelp.com/2026/05/partition-access-visualizations.html)

> Theo Yelp, 2026.

## Bối cảnh
Lake của Yelp cỡ petabyte. Chủ dữ liệu không biết chắc ai đang đọc bảng của mình, nên không dám xoá, cũng không dám chuyển sang storage rẻ có phí đọc. Hỏi nhau và đọc tài liệu thì nhanh lỗi thời.

## Thay đổi chính
1. S3 ghi access log cho mọi lần đọc.
2. Một job batch dùng SQL đổi đường dẫn file thành tên bảng và partition, đếm theo IAM role.
3. Biểu đồ đặt ngày của partition đối với ngày đọc.

Nhìn hình là biết ai làm gì: **đường chéo** là job hằng ngày, **đường dọc** là backfill, **điểm rải rác** là người query tay.

## Dùng vào đâu
- **Chọn storage class.** Khi chưa đoán được cách đọc thì mặc định là S3 Intelligent-Tiering, tự rẻ 40% sau 30 ngày không ai đọc và 81% sau 90 ngày. Biết rõ cách đọc thì chọn loại rẻ hơn, hoặc xoá sớm hơn.
- **Chặn đọc dữ liệu cũ.** Khi chủ bảng chưa dám xoá, dữ liệu quá hạn vẫn ở S3 nhưng bị IAM chặn. Muốn đọc phải mở PR Terraform, kèm ước tính chi phí; đắt thì cần cấp cao hơn duyệt.
- **Chuyển sang Iceberg.** Làm trước các bảng và partition được đọc nhiều.

## Vì sao phải chặn
Một query quét cả bảng kéo hàng petabyte về mức giá cao, mà người gõ SQL không hề biết. Chặn lại thì dữ liệu cũ chắc chắn rẻ dần.

## Cái giá
Người cần dữ liệu cũ thấy query báo Access Denied và phải chờ duyệt. Bài không tách 33% là nhờ xoá hay nhờ đổi storage class.

## Bài học cho SWE
- Khi không ai dám xoá dữ liệu thì đo ai đang đọc trước (vì quyết định khi đó dựa trên log, không dựa trên trí nhớ).
- Khi một lần đọc có thể rất đắt thì cho người đọc thấy giá trước (vì SQL không cho thấy).

## Liên quan
- [[cdc-va-lakehouse]] · [[chi-phi-ha-tang]] · [[data-retention-va-xoa-du-lieu]]
- [[grab-2026-data-lake-iceberg]] · [[uber-2026-export-workload-tiet-kiem]]
