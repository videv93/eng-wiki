---
type: "source"
company: "LinkedIn"
year: 2017
year_note: "Ngày đăng 2017-02-22 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://www.linkedin.com/blog/engineering/archive/lessons-learned-from-decommissioning-a-legacy-service"
tags: "Decommissioning, Legacy service, Endpoint migration, Dead code"
concepts: ["deprecation-va-technical-debt", "monolith-va-microservices"]
fulltext: true
---
# LinkedIn tắt một service cũ: từng endpoint, trong bốn tháng (LinkedIn, 2017)

**[[linkedin]] · 2017 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://www.linkedin.com/blog/engineering/archive/lessons-learned-from-decommissioning-a-legacy-service)

> Theo một kỹ sư LinkedIn. Bài không nêu chi phí giữ service cũ.

## Bối cảnh
inbox-war là service frontend từ năm 2009, giữ giao diện tin nhắn cũ, vài endpoint RPC và một phần thông báo. Phần lớn chức năng đã chuyển đi, nhưng lúc đỉnh nó vẫn nhận hơn **1.400 QPS**. Đưa con số đó về gần 0 mất gần bốn tháng.

## Cách làm
1. Người phụ trách dùng log, metric và event gọi service để lập bảng: endpoint nào còn ai gọi, bao nhiêu.
2. Tìm endpoint thay thế cho từng cái.
3. Tắt từng endpoint một, bắt đầu từ cái có thay thế rõ ràng nhất.
4. Chừa thời gian cho những nơi gọi không hiện ra trong phân tích.

## Chỗ vấp
Một endpoint trông đơn giản được chuyển hướng sang bản mới, rồi team khác báo hỏng. Hoá ra 99% traffic dùng GET, còn một phần rất nhỏ dùng **POST**, nên bị bỏ sót.

Lần khác, tác giả mất nhiều ngày sửa một file mà không thấy gì đổi, vì file đó đã chết từ lâu nhưng không ai xoá.

## Vì sao kéo dài
Người viết đã nghỉ, và nơi gọi có thể thuộc team khác. Người tắt service phải tự đọc lại code, rồi giải thích cho team kia vì sao nên chuyển.

## Bài học cho SWE
- Khi đếm traffic trước lúc tắt thì tách theo method và nơi gọi (vì phần 1% thường là phần làm hỏng).
- Khi code hết dùng thì xoá ngay (vì người hiểu nó hôm nay xoá mất vài phút, người sau mất vài ngày).

## Liên quan
- [[deprecation-va-technical-debt]] · [[monolith-va-microservices]]
- [[meta-2023-automating-product-deprecation]] (tự động hoá việc này)
