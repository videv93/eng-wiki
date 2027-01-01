---
type: "source"
company: "Trigger.dev"
year: 2026
year_note: "Ngày đăng 2026-03-05 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://trigger.dev/blog/how-trql-works"
tags: "ClickHouse, DSL, ANTLR, Multi-tenancy, Query limits"
concepts: ["olap-va-query-engine", "multi-tenancy-va-co-lap-tenant"]
fulltext: true
---
# Cho khách viết SQL trên một ClickHouse dùng chung (Trigger.dev, 2026)

**[[triggerdev]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://trigger.dev/blog/how-trql-works)

> Theo Trigger.dev, 2026; ý tưởng lấy từ HogQL của PostHog.

## Bối cảnh
Trigger.dev muốn khách tự viết SQL trên dữ liệu của mình. Nhưng mọi khách nằm chung một cluster ClickHouse. Hai điều phải chặn: đọc được dữ liệu của người khác, và một query nặng làm chậm tất cả.

## Thay đổi chính
Họ không mở SQL của ClickHouse mà làm ngôn ngữ riêng, TRQL, trông như SQL. Một query đi qua:

1. **Parser** chỉ biết `SELECT`. `DELETE` hay `DROP` không có trong ngữ pháp, nên không thể viết ra.
2. **Bộ kiểm schema** xem bảng, cột, hàm và giá trị có hợp lệ không.
3. **Bộ biên dịch** tự chèn điều kiện `organization_id`. Người dùng không tắt được.
4. Nó chèn tiếp giới hạn thời gian, và tách mọi giá trị ra thành tham số.
5. Câu SQL cuối chạy ở chế độ chỉ đọc; trên bản cloud là một replica riêng.

## Giới hạn, mỗi cái chặn một kiểu hỏng
| Giới hạn | Chặn |
|---|---|
| Số query cùng lúc của mỗi tổ chức | Một khách chạy vòng lặp chiếm cả cluster |
| 10.000 dòng kết quả | Trả về vô hạn |
| Khoảng thời gian theo gói | Quét toàn bộ lịch sử |
| RAM, thời gian chạy, độ phức tạp của cây cú pháp | Query lồng quá sâu |

Họ xin ClickHouse 10.001 dòng, để biết còn nữa hay không mà báo cho người dùng.

## Được thêm gì từ ngôn ngữ riêng
- Tên cột công khai khác tên thật, nên schema bên dưới đổi được mà query của khách không hỏng.
- Cột ảo như `total_cost` được tính từ hai cột thật.
- `timeBucket()` tự chọn độ mịn theo khoảng thời gian, nên biểu đồ một năm không trả về hàng triệu điểm.

## Cái giá
Họ phải nuôi ngữ pháp, bộ biên dịch và trình soạn thảo riêng, với hai parser: một để tô màu ngay khi gõ, một để báo lỗi đúng. Bài không nêu số khách, lượng query hay lần nào giới hạn đã cứu hệ.

## Bài học cho SWE
- Khi mở query cho khách trên hệ dùng chung thì chèn điều kiện tenant ở bộ biên dịch (vì chỉ cần một query quên lọc là lộ dữ liệu).
- Khi muốn cấm một thao tác thì bỏ nó khỏi ngữ pháp thay vì lọc ra sau (vì danh sách cấm luôn có chỗ sót).

## Liên quan
- [[olap-va-query-engine]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[triggerdev-2026-su-co-runs-list]] (ba tháng sau, ClickHouse của họ gặp incident)
