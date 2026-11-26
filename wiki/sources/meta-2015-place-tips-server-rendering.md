---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-08-18 (trong URL), sau Lollapalooza 2015 (\"tháng trước\"). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2015/08/18/ios/under-the-hood-place-tips-at-lollapalooza/"
tags: "Server-driven UI, Place Tips, Template, Style contract, Capability negotiation, Mobile release cycle"
concepts: ["kien-truc-frontend", "deploy-va-release-an-toan"]
fulltext: true
---
# Under the hood: Place Tips at Lollapalooza (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/08/18/ios/under-the-hood-place-tips-at-lollapalooza/)

> Theo Facebook, 2015: bài kể một tính năng sản phẩm, wiki chỉ giữ phần framework render do server điều khiển. Nhịp release mobile cùng thời: [[meta-2012-timed-mobile-releases]].

## Bối cảnh
- Place Tips hiện feed card gom dữ liệu tuỳ ý (ảnh bạn bè ở một nơi, bài cũ với một người bạn), phải render linh hoạt nhưng nhất quán trên mọi app và version app.

## Thay đổi chính
- Framework cho server điều khiển native render bằng template có sẵn trên client:
  1. **Style:** mỗi template có một định danh style, là hợp đồng không được phá giữa client và server về cách render, hành vi tương tác và dữ liệu mong đợi. Thiết kế mới = thêm style vào bản build client kế tiếp.
  2. **Client** gửi kèm mỗi request danh sách style nó hỗ trợ.
  3. **Server** chỉ trả card dùng style đã khai báo, nên không cần logic đặc biệt theo version app.
  4. **Card** ghép từ sub-template (header, attachment, footer) trộn tự do; client gần như không có logic riêng của sản phẩm.
- Với Lollapalooza: bản client cuối trước lễ hội bị cắt cuối tháng 6, nên cả tháng chỉ làm trên server; nhiều card gần như không cần sửa client.

## Vì sao
- Client mỏng, hợp đồng style tường minh nên server biết chính xác client nào render được gì, bỏ được phỏng đoán theo version; logic sản phẩm nằm trên server nên lặp nhanh mà không chờ chu kỳ release mobile.
- Bài không nêu cái giá (giới hạn của template có sẵn, chi phí giữ style cũ).

## Bài học cho SWE
- Khi UI mobile phải đổi nhanh hơn chu kỳ release app thì để client khai báo các template nó hỗ trợ và server chỉ trả những template đó (vì hợp đồng tường minh thay được logic rẽ nhánh theo version app).

## Liên quan
- [[kien-truc-frontend]] · [[deploy-va-release-an-toan]]
- [[meta-2012-timed-mobile-releases]] · [[yelp-2026-server-driven-ui-nhat-quan]]
