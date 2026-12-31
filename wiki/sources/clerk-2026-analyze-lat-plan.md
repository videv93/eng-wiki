---
type: "source"
company: "Clerk"
year: 2026
year_note: "Incident ngày 19/2/2026, theo tiêu đề và nội dung bài."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://clerk.com/blog/2026-02-19-system-outage-postmortem"
tags: "PostgreSQL, Auto analyze, Plan flip, Failover, Postmortem"
concepts: ["query-planner-va-hieu-nang-truy-van", "su-co-va-postmortem"]
fulltext: true
---
# Auto analyze lật plan: 90 phút, hơn 95% request nhận 429 (Clerk, 2026)

**[[clerk]] · 2026 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://clerk.com/blog/2026-02-19-system-outage-postmortem)

> Số liệu là theo Clerk, 2026.

## Bối cảnh
Clerk cung cấp đăng nhập cho ứng dụng của khách. Khi database chậm, request xếp queue rồi bị từ chối bằng 429.

## Plan lật như thế nào
1. Auto analyze lấy mẫu một cột có 99,9996% giá trị NULL.
2. Mẫu quá nhỏ, chỉ gặp NULL, nên planner kết luận cột này 100% là NULL.
3. Planner chọn plan dựa trên giả định phần đó trả về không dòng nào. Thực tế là hơn 17.000 dòng.
4. Query này chạy rất thường xuyên, nên nó chiếm gần hết tài nguyên database.

## Vì sao mất 90 phút
- Một khách có traffic tăng vọt đúng lúc đó. Team chặn khách này rồi mới nhận ra đó là retry, tức hậu quả chứ không phải nguyên nhân.
- Failover tự động không kích hoạt, vì database vẫn online, chỉ chậm. Cơ chế failover mới phải bật tay.
- Tìm ra nguyên nhân thì chỉ hai phút sau đã chạy lại `ANALYZE`, và plan trở về như cũ.

## Sửa lâu dài
Clerk tăng statistics target, viết lại query để plan không phụ thuộc thống kê, rà các query còn lại và thêm alert riêng cho plan flip.

Bài không nêu query cụ thể hay cái giá của statistics target cao hơn.

## Bài học cho SWE
- Khi cột gần như toàn NULL mà query dựa vào phần còn lại thì đừng tin mẫu mặc định (vì mẫu có thể không gặp giá trị nào).
- Khi thiết kế failover thì tính cả trường hợp chậm (vì hệ chậm vẫn được tính là đang online).

## Liên quan
- [[query-planner-va-hieu-nang-truy-van]] · [[su-co-va-postmortem]]
- [[gocardless-2019-postgres-query-planner]] (cũng do mẫu thống kê lệch) · [[neon-2026-cai-thien-do-tin-cay]]
