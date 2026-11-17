---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-01-15 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 71, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://engineering.fb.com/2013/01/15/core-infra/under-the-hood-building-graph-search-beta/"
tags: "Graph Search, Unicorn, Structured search, Substring parser, Typeahead, Consolidation, Privacy check"
concepts: ["ha-tang-tim-kiem", "xac-thuc-va-phan-quyen"]
fulltext: true
---
# Under the Hood: Building Graph Search Beta (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/01/15/core-infra/under-the-hood-building-graph-search-beta/)

> Số liệu là theo Facebook, 2013. Bài mở đầu series Graph Search: hạ tầng [[meta-2013-graph-search]], ranking [[meta-2013-graph-search-ranking]], ngôn ngữ tự nhiên [[meta-2013-graph-search-natural-language]], post [[meta-2013-posts-search]].

## Bối cảnh
- Search thời đầu chỉ tìm bạn, group, event, không bao quát và không scale theo site; vẫn nhận hàng trăm triệu query mỗi ngày.
- Năm 2011, team được giao làm lại khả năng search toàn bộ social graph. Dữ liệu có cấu trúc rõ hơn văn bản Web nhiều, nên search theo keyword chưa chắc hợp.

## Thay đổi chính
- **Một cơ chế search có cấu trúc chung**, thay vì làm từng sản phẩm hẹp trước (search tuyển dụng, search địa phương).
- **Query là tiêu đề trang:** user gõ tiêu đề nội dung muốn xem ("bạn sống ở New York"); bỏ các prototype UI dựng query bằng click vì quá phức tạp. Đặt ngay trong ô search có sẵn.
- **Substring parser:** prototype đầu là parser JavaScript exponential-time viết trong một tuần; bản sau sinh mọi tiêu đề chứa input ("friends New York" ra "friends who live in New York"), rồi xếp hạng cho typeahead.
- **Hạ tầng hai bước:** chuyển mọi search hiện có sang Unicorn (một trong ba hệ team đang giữ), rồi mở rộng Unicorn cho Graph Search.

## Vì sao
- Quy mô: hơn 1 tỉ user mỗi tháng, hơn 240 tỉ ảnh, hơn 1.000 tỉ kết nối, nội dung mới phải vào index trong vài giây.
- Team đã giữ ba hệ search; thêm hệ thứ tư sẽ tốn thêm thời gian bảo trì. Unicorn vốn được thiết kế cho query cách nhiều bước nhảy.
- **Privacy check** realtime: "ảnh của nhân viên Facebook" phải vừa chỉ trả ảnh chủ sở hữu chia sẻ cho người tìm, vừa đảm bảo mỗi ảnh có ít nhất một người đã chia sẻ nơi làm việc với người tìm; query càng phức tạp càng nhiều kiểm tra.
- Cái giá theo bài: bản beta chưa index post và comment, tập dữ liệu lớn nhất.

## Bài học cho SWE
- Khi kết quả search ghép từ nhiều cạnh của graph, kiểm quyền trên mọi cạnh dùng để lọc chứ không chỉ object trả về, vì chính điều kiện lọc có thể làm lộ dữ liệu.
- Khi đang giữ nhiều hệ search, gom về hệ có mô hình tổng quát nhất trước khi làm tính năng mới, vì thêm hệ nữa nhân chi phí bảo trì.

## Liên quan
- [[ha-tang-tim-kiem]] · [[xac-thuc-va-phan-quyen]]
- [[meta-2013-graph-search]] · [[meta-2013-graph-search-ranking]] · [[meta-2013-graph-search-natural-language]] · [[meta-2013-posts-search]]
