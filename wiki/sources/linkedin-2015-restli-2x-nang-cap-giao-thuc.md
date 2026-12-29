---
type: "source"
company: "LinkedIn"
year: 2015
year_note: "Ngày đăng 2015-03-26 (ghi trong bài); rollout diễn ra Q4/2014. Lấy qua Wayback 2026. Bài ngoài sheet, lấy ở đợt 55."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.linkedin.com/restli/restli-2x-and-protocol-upgrade-story"
tags: "Protocol upgrade, Backward incompatible, Handshake, D2 config, ZooKeeper push, Closed beta, A/B ramp, Rest.li 2.0"
concepts: ["migration-khong-downtime", "nen-tang-noi-bo-cho-service", "quan-ly-fleet-va-migrate-code", "rpc-va-schema-evolution"]
fulltext: true
---
# Rest.li 2.x and a Protocol Upgrade Story

**[[linkedin]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.linkedin.com/restli/restli-2x-and-protocol-upgrade-story)

## Bối cảnh
- Rest.li 2.0 đổi định dạng URL (gọn hơn, nhất quán giữa compound key và complex key, biểu diễn được list/map/chuỗi rỗng) và **không tương thích ngược** với 1.0. Server mới hiểu cả hai, client mới gửi 2.0 tới server cũ thì hỏng. Đồ thị gọi gồm hàng chục service.

## Thay đổi chính
- **Handshake qua D2:** phiên bản giao thức cao nhất mỗi service hiểu được lưu trong cấu hình D2; client đọc rồi chọn phiên bản theo luật. Object `Request` chỉ giữ dữ liệu, URL được sinh **sau khi** biết phiên bản.
- **Beta kín:** ép 2.0 giữa các service mà server chắc chắn đã nâng cấp (frontend–backend feed homepage; trang profile–graph service), ramp bằng hệ A/B test lên 100% traffic và chạy nhiều tuần.
- **Rollout có kiểm soát:** mỗi tuần một nhóm service; chỉ cần sửa cấu hình D2 của service, ZooKeeper đẩy tới mọi client; client cũ vẫn gửi 1.0. Khoảng 100 service trong Q4/2014, không cần chủ service tham gia.

## Bài học cho SWE
- Thay đổi giao thức không tương thích: nâng server trước, để client chọn phiên bản theo thông tin server công bố qua discovery, rollout bằng cấu hình chứ không bằng deploy client.

## Liên quan
- [[rpc-va-schema-evolution]]
- [[linkedin-2013-restli]] · [[linkedin-2020-t-rex-experimentation]] (hệ A/B dùng để ramp)
- [[migration-khong-downtime]] · [[nen-tang-noi-bo-cho-service]] · [[quan-ly-fleet-va-migrate-code]]
