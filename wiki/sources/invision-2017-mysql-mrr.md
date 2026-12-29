---
type: "source"
company: "InVision"
year: 2017
year_note: "Ngày trong metadata: 2017-10-21. Bài nằm trên blog cá nhân của Ben Nadel, khi đó làm ở InVision; thân bài không nêu tên công ty."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.bennadel.com/blog/3357-mysql-multi-range-read-mrr-optimization-caused-a-partial-database-outage.htm"
tags: "MySQL, Multi-Range Read, Optimizer, Feature flag, Slow query log"
concepts: ["query-planner-va-hieu-nang-truy-van", "su-co-va-postmortem"]
fulltext: true
---
# Query nhanh ở mọi lần thử, rồi 21% số lần chạy quét hàng triệu dòng (InVision, 2017)

**[[invision]] · 2017 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://www.bennadel.com/blog/3357-mysql-multi-range-read-mrr-optimization-caused-a-partial-database-outage.htm)

> Số liệu là theo tác giả, 2017.

## Bối cảnh
Tác giả tách một query nhiều JOIN thành các query đơn giản và chuyển chúng sang read replica. Local, staging và production với user thử đều ổn, `EXPLAIN` cũng đẹp. Bật feature flag cho mọi người thì chỉ vài phút sau CPU của replica tăng vọt.

## Điều gì xảy ra
1. Query lọc theo hai cột, mỗi cột một danh sách ID. Danh sách thứ hai có thêm **số 0**, nghĩa là link trỏ ra ngoài.
2. Bảng có index ghép đúng cho hai cột này, và đa số lần chạy dùng nó.
3. Ở khoảng 21% query trong slow log, optimizer lại chọn Multi-Range Read trên index của riêng cột thứ hai.
4. Hàng triệu dòng có giá trị 0, nên MySQL đọc tất cả. Có query chạy hơn 20 phút.

MRR sinh ra để bớt đọc đĩa ngẫu nhiên. Tác giả nói không rõ ngưỡng nào khiến optimizer đổi sang nó.

## Xử lý
Team tắt flag và kill query bằng tay, app không sập. Sau đó họ bọc điều kiện thứ nhất trong một **derived table**, để MySQL lọc theo index đúng trước rồi mới xét số 0.

Hai cách khác không xong: đổi `IN` thành `OR` cho cùng plan, còn hint `NO_MRR` thì tác giả không làm cho chạy được.

## Cái giá
Derived table chỉ dùng được cột đầu của index ghép, nên chậm hơn plan lý tưởng. Đổi lại nó ổn định. Câu hỏi làm sao phát hiện trước khi deploy thì tác giả để ngỏ.

## Bài học cho SWE
- Khi chạy `EXPLAIN` thì thử nhiều bộ tham số, nhất là giá trị rất phổ biến (vì plan đổi theo tham số, không chỉ theo câu SQL).
- Khi thay query quan trọng thì đặt sau feature flag (vì tắt flag nhanh hơn nhiều so với tìm nguyên nhân).

## Liên quan
- [[query-planner-va-hieu-nang-truy-van]] · [[su-co-va-postmortem]]
- [[mattermost-2020-mysql-index-merge]] (cùng kiểu: giá trị kém chọn lọc đánh lừa MySQL) · [[doordash-2018-enforce-timeout]]
