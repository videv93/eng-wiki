---
type: "source"
company: "Netflix"
year: 2014
year_note: "Đăng lần đầu 12/12/2014 (ghi cuối bài)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://medium.com/netflix-techblog/introducing-atlas-netflixs-primary-telemetry-platform-bd31f4d8ed9a"
tags: "Time series, Dimensional metrics, In-memory, Rollup, Cardinality"
concepts: ["time-series-storage", "observability-va-monitoring"]
fulltext: true
---
# Atlas: metric nhiều chiều nằm trong RAM ở Netflix (Netflix, 2014)

**[[netflix]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/netflix-techblog/introducing-atlas-netflixs-primary-telemetry-platform-bd31f4d8ed9a)

> Theo Netflix, 2014.

## Bối cảnh
Công cụ metric cũ của Netflix nghẽn ở khoảng hai triệu time series, trong khi cần ít nhất 20 triệu. Nó còn nhét mọi chiều vào **tên metric**: phiên bản, thiết bị, quốc gia nối thành một chuỗi tối đa 255 ký tự, muốn lọc phải viết regex.

## Thay đổi chính
Từ 2012 Netflix xây Atlas. Metric là một tập key–value tuỳ ý, nên thêm chiều không phải đổi quy ước tên.

**Gần như mọi dữ liệu truy vấn được đều nằm trong RAM,** chia theo tuổi:
- Cluster 6 giờ gần nhất chạy nhiều bản, mỗi bản một availability zone, không cần service ngoài để phục vụ.
- Các cluster lịch sử (dưới 4 ngày, dưới 16 ngày) thường chỉ có một bản, vì nạp lại được từ S3.
- Dữ liệu đủ chi tiết nằm ở S3. Job Hadoop gộp các bản, tính rollup rồi nạp vào cluster lịch sử.

Query layer xếp thành cây: gộp ở từng region rồi mới gộp toàn cầu, và che giấu backend để sau này thay được.

## Vì sao
Atlas phục vụ lúc có incident, nên ba nguyên tắc dẫn thiết kế: dữ liệu càng cũ càng ít quan trọng; khôi phục dịch vụ quan trọng hơn giữ đủ dữ liệu; hỏng thì suy giảm dần. Mất một cluster lịch sử chỉ tạo khoảng trống trên biểu đồ.

Autoscaling và deploy red/black thay máy liên tục, nên chưa tới 50% series của hôm nay còn xuất hiện hôm sau. Rollup bỏ các chiều gây thay đổi đó, ví dụ tên node, để index nhỏ lại.

Năm 2014 Atlas chịu hơn 1,2 tỉ time series khi dồn traffic Bắc Mỹ về một region.

## Cái giá
RAM đắt, và số chiều dễ bùng nổ: một service tách request theo thiết bị và quốc gia tạo 50.000 series mỗi node. Netflix muốn giới hạn là quyết định về chi phí, không phải trần kỹ thuật. Xem lại chi tiết theo node sau rollup phải dùng Hadoop.

## Bài học cho SWE
- Khi lưu metric thì chia theo tuổi và cho mỗi tuổi một mức dự phòng riêng (vì dữ liệu cũ dựng lại được, dữ liệu vài giờ gần nhất thì đang cần).
- Khi máy thay liên tục thì bỏ chiều theo máy khỏi dữ liệu lịch sử (vì cardinality đến từ chiều đó).

## Liên quan
- [[time-series-storage]] · [[observability-va-monitoring]]
- [[pinterest-2018-goku]] (cùng hướng in-memory, bốn năm sau)
