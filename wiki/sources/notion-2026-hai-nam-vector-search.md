---
type: "source"
company: "Notion"
year: 2026
year_note: "Ngày trong metadata: 19/2/2026. Các mốc trong bài từ 11/2023 tới 7/2025."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.notion.com/blog/two-years-of-vector-search-at-notion"
tags: "Vector database, turbopuffer, Embedding, Ray, DynamoDB"
concepts: ["vector-search-va-index-ann", "chi-phi-ha-tang", "migration-khong-downtime"]
fulltext: true
---
# Hai năm vector search ở Notion: quy mô gấp 10, chi phí còn một phần mười (Notion, 2026)

**[[notion]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://www.notion.com/blog/two-years-of-vector-search-at-notion)

> Số liệu là theo Notion, 2026.

## Bối cảnh
Notion AI Q&A ra mắt tháng 11/2023. Vector được shard theo workspace ID trên cluster trả tiền theo thời gian chạy, gộp cả storage lẫn compute. Có hai đường nạp: Spark cho dữ liệu cũ, Kafka cho từng lần sửa trang, trễ dưới một phút.

## Diễn tiến
1. **Hết chỗ sau một tháng.** Chia lại shard thì phải làm đi làm lại hai tuần một lần, cấp dư thì quá đắt. Notion mở một bộ index mới và đưa workspace mới vào đó, mỗi bộ mang một số **generation** để định tuyến. Tới 4/2024 họ dọn xong danh sách chờ hàng triệu workspace.
2. **5/2024: sang bản serverless** tách storage khỏi compute, tính tiền theo mức dùng. Chi phí giảm 50% so với đỉnh.
3. **Cuối 2024 tới 1/2025: sang turbopuffer**, chạy trên object storage. Mỗi namespace là một index riêng nên không còn shard hay generation. Họ index lại từ đầu, đổi luôn embedding model, và cutover từng generation sau khi kiểm tra. Chi phí search giảm thêm 60%, p50 từ 70–100 ms xuống 50–70 ms.
4. **7/2025: chỉ làm lại phần đã đổi.** Trước đó sửa một ký tự cũng embed lại cả trang. Giờ mỗi đoạn có hai hash lưu trong DynamoDB, một cho text và một cho metadata. Text đổi thì embed lại đoạn đó; chỉ quyền đổi thì patch metadata. Khối lượng dữ liệu giảm 70%.
5. **Từ 7/2025: tự chạy embedding model trên Ray**, thôi trả tiền cả Spark lẫn API. Bước này còn đang triển khai; mức giảm hơn 90% chi phí embedding là **dự kiến**.

## Cái giá
Nhiều generation giúp qua giai đoạn tăng nóng nhưng làm vận hành phức tạp và tốn tiền. Bài không nêu recall trước và sau khi đổi engine hay đổi model, cũng không nêu số tiền tuyệt đối ngoài mức vài triệu USD mỗi năm.

## Bài học cho SWE
- Khi index đầy mà không kịp chia lại thì mở bộ mới cho khách mới (vì ghi mới có chỗ ngay, dữ liệu cũ không phải dời).
- Khi embed tài liệu dài thì hash riêng nội dung và metadata (vì đổi quyền không làm vector thay đổi).

## Liên quan
- [[vector-search-va-index-ann]] · [[chi-phi-ha-tang]] · [[migration-khong-downtime]]
- [[notion-2021-shard-postgres]] (cách shard theo workspace mà bản đầu mượn lại)
