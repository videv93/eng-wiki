---
type: "source"
company: "Discord"
year: 2026
year_note: "Ngày đăng 2026-06-11 (`datePublished`)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://discord.com/blog/how-we-moved-discord-voice-to-the-edge"
tags: "Voice, UDP, Cloudflare, Peering, Tokio, eBPF"
concepts: ["cdn-va-edge", "realtime-va-fan-out"]
fulltext: true
---
# PoP gần nhất chưa chắc là PoP tốt nhất (Discord, 2026)

**[[discord]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://discord.com/blog/how-we-moved-discord-voice-to-the-edge)

> Số liệu là theo Discord, 2026; so với nhà cung cấp trước đó.

## Bối cảnh
Voice server của Discord nằm ở khoảng 30 thành phố có data center của cloud lớn. Người ở Reykjavik hay Auckland phải đi xa. Cloudflare có mặt ở hơn 300 thành phố, nên từ 2025 Discord dời voice và video sang đó.

## Hai bài học đầu tiên
**Iceland (2/2025): gần một người là xa người khác.** Một cuộc gọi chỉ nằm trên một server. Gọi trong Iceland thì ping giảm 9%. Nhưng khi người Iceland gọi với người nước khác, cuộc gọi có thể rơi vào Reykjavik, và ping của những người kia tăng **2,7 lần**. Discord đổi kế hoạch: thay từng region đang có trước, chưa phủ chỗ trống.

**Rotterdam sang Amsterdam (4/2025): đường tới PoP bị nghẽn.** Trong vài giờ, user của ISP Orange bị trễ hơn một giây vào giờ cao điểm. Đoạn nối giữa nhà transit và Orange đã đầy sẵn, càng dời thêm càng tệ. Khoảng mười ngày sau họ quay lại. Từ đó, region nào cũng phải kiểm tra peering với ISP lớn còn chỗ trống rồi mới nhận traffic.

## Chạy voice trên nền làm cho việc khác
- **Host tự đến, tự đi.** Cloudflare bật và thu hồi máy theo lịch của họ. Mỗi host tự đăng ký vào Valkey với TTL mười phút. Hệ cũ trên etcd đã đuối ở mức 25.000 host nên được bỏ.
- **Deploy là tạo lại container.** Host cũ hoãn tắt năm phút để host mới kịp lên, tránh cảnh cả PoP không còn máy nào.
- **Mật độ phải dò.** Bốn worker mỗi host làm mất 1,5–2% packet vì dùng chung một queue của NIC. Giảm còn hai, chờ Cloudflare sửa buffer, rồi lên tám.

## Ping tăng vọt ở châu Âu
Đầu 2026, ping có lúc vượt nửa giây. Nghi routing, peering, DDoS đều sai. Cloudflare dùng eBPF đo giờ từng health check ở NIC, và thấy thời gian mất **bên trong VM**. Có hai nguyên nhân chồng lên nhau:

1. **Code của Discord:** vòng lặp đọc packet luôn có việc nên không nhường lượt cho bước gửi. Sửa: quá 9 ms chưa gửi thì tạm ngừng đọc.
2. **VM của Cloudflare:** mọi ngắt nhận packet dồn vào một vCPU, chen ngang worker trên đó. Sửa: ghim worker sang các vCPU khác.

Sửa xong cái đầu, p99 giảm ngay nhưng giờ cao điểm vẫn còn đỉnh; phải sửa cả hai mới hết.

## Kết quả
Hơn 80% traffic voice và video đã chuyển. Hơn 70% region đã chuyển tốt hơn năm trước; Frankfurt giảm 34% ping và 42% mất packet.

## Cái giá
Lộ trình chậm hơn dự tính: thay vì xong trong năm thì đi từng region. Reykjavik và Auckland, lý do ban đầu của dự án, vẫn chưa làm vì còn chờ cách đặt cuộc gọi thông minh hơn.

## Bài học cho SWE
- Khi nhiều người dùng chung một host thì chọn chỗ theo cả nhóm (vì gần nhất với một người có thể làm mọi người khác chậm đi).
- Khi dời traffic sang PoP mới thì kiểm tra peering với từng ISP lớn trước (vì PoP khoẻ vẫn vô ích nếu đường tới đó đã đầy).
- Khi vòng lặp vừa đọc vừa gửi thì đặt trần thời gian cho phía đọc (vì lúc tải cao phía đọc không bao giờ hết việc).

## Liên quan
- [[cdn-va-edge]]
- [[realtime-va-fan-out]]
- [[discord-2026-voice-outage]] (incident voice cùng năm) · [[meta-2017-edge-fabric]] (BGP không biết link đã đầy) · [[cloudflare-2026-500-tbps-16-nam]]
