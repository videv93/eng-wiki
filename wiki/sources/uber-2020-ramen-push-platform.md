---
type: "source"
company: "Uber"
year: 2020
year_note: "Năm theo queue; bản Wayback sớm nhất 2020-12-18."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/real-time-push-platform/"
tags: "Push, SSE, Priority, TTL, ZooKeeper, Helix, Cassandra"
concepts: ["notification-platform", "realtime-va-fan-out"]
fulltext: true
---
# RAMEN: push platform thay cho polling ở Uber (Uber, 2020)

**[[uber]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/real-time-push-platform/)

> Theo Uber, 2020. Push ở đây là message tới app đang mở qua persistent connection, không phải thông báo của hệ điều hành.

## Bối cảnh
Có lúc 80% request tới API gateway của Uber là polling. App hỏi hàng chục API, tốn pin và data, và lúc mở app thì mọi tính năng tranh nhau gọi server.

## Thay đổi chính
Uber tách push thành ba việc do ba phần khác nhau lo:
1. **Fireball** nghe event và quyết định *khi nào* gửi, *cho ai*.
2. **API gateway** dựng *nội dung* bằng đúng logic của API polling cũ, nên chuyển một API từ pull sang push không phải viết lại.
3. **RAMEN** giữ kết nối và *giao* message, bảo đảm at-least-once.

Mỗi loại message khai báo ba thứ:
- **Priority** (cao, vừa, thấp): message cao đi trước khi kết nối lại, được retry và replicate xuyên region.
- **TTL** từ vài giây tới 30 phút; hết hạn thì thôi gửi.
- **Dedup:** đa số chỉ cần bản mới nhất của mỗi loại.

Giao thức chạy trên SSE: mỗi message có sequence number, client nối lại kèm số lớn nhất đã nhận, server gửi tiếp từ đó. Heartbeat mỗi 4 giây; im lặng 7 giây thì client nối lại.

## Vì sao
Bản đầu dùng Node.js và Ringpop, chia kết nối theo user bằng gossip. Khi thêm node, gossip hội tụ chậm, event loop của Node.js làm chậm thêm, các node nhìn topology khác nhau và mất message. Từ 2017 Uber viết lại trên Netty, giao topology cho **ZooKeeper và Helix**, lưu message ở Cassandra với Redis đứng trước để chặn thundering herd khi deploy hay failover.

Quy mô tăng từ 600.000 kết nối và 70.000 message/giây lên hơn 1,5 triệu kết nối và 250.000 message/giây, độ tin cậy phía server 99,99%.

## Cái giá
Để tiết kiệm data, ack chỉ gửi 30 giây một lần, nên không phân biệt được mất message với mất ack. SSE cũng chỉ một chiều và chỉ chở text. Đây là lý do chuyển sang gRPC.

## Bài học cho SWE
- Khi chuyển từ polling sang push thì giữ nguyên chỗ dựng nội dung, chỉ đổi cách giao (vì viết lại từng API sẽ chặn việc migrate).
- Khi nhiều team cùng gửi qua một kết nối thì bắt khai báo priority, TTL và dedup (vì bandwidth của điện thoại là tài nguyên chung).
- Khi shard kết nối có state trên nhiều node thì cân nhắc topology tập trung (vì gossip hội tụ chậm dần theo số node).

## Liên quan
- [[notification-platform]] · [[realtime-va-fan-out]]
- [[uber-2022-push-platform-grpc]] (thế hệ giao thức sau)
