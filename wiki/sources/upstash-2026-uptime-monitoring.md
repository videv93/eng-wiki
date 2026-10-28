---
type: "source"
company: "Upstash"
year: 2026
year_note: "datePublished 2026-07-07 trong metadata trang."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://upstash.com/blog/how-upstash-monitors-uptime"
tags: "Monitoring, Synthetic check, Replica, Monitoring as code, Latency benchmark, Heartbeat, Incident"
concepts: ["su-co-va-postmortem", "failover-va-replica", "xu-ly-su-co-va-on-call", "observability-va-monitoring"]
fulltext: true
---
# How Upstash Monitors Uptime: Every Replica, Every Minute, From Everywhere

**[[upstash]] · 2026 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://upstash.com/blog/how-upstash-monitors-uptime)

> Bài của nhà cung cấp; mô tả cách họ tự giám sát dịch vụ của mình, nhận định ghi "theo Upstash".

## Bối cảnh
- Upstash Redis đa tenant, nhiều zone: mỗi database có ít nhất hai replica; mất một replica thì bầu replica khác ([[upstash-2026-redis-khi-mat-az]]). Theo Upstash, khách báo incident trước monitoring thì tính là **hai lỗi**: incident và lỗ hổng giám sát (lỗ hổng cũng có postmortem riêng).

## Thay đổi chính
- **Giám sát từng replica, không chỉ từng database:** cơ chế failover che lỗi một replica nên khách và check theo endpoint đều không thấy, trong khi độ dự phòng đã giảm và lỗi tiếp theo không còn vô hại. Luật: **mất một replica là incident**, page on-call dù không ai thấy.
- **Check đơn giản nhất:** Redis của Upstash có HTTP, nên check là HTTPS `/ping` tới từng replica. Dùng Checkly, **mọi check định nghĩa trong Terraform** (vài trăm block, mỗi replica một block): không có gì trong công cụ giám sát mà không có trong git.
- Chạy **mỗi phút từ 18 địa điểm** trên nhiều châu lục; lỗi thì retry sau một khoảng ngắn rồi mới báo. Tách **chậm** (quá 5 giây: degraded) khỏi **chết** (quá 10 giây: fail). Vector và Search không chỉ ping mà upsert rồi query, vì với index "sống" nghĩa là trả lời được truy vấn.
- Cảnh báo: Opsgenie page on-call khi fail; Slack nhận fail và phục hồi; kênh riêng cho degraded (cần người xem nhưng không đáng đánh thức). **Incident chỉ đóng khi check bên ngoài xanh lại từ cả 18 điểm**, không phải khi dashboard nội bộ đẹp; hai bên mâu thuẫn thì bên ngoài thắng.
- **Benchmark latency liên tục** mỗi replica, chạy ở cluster ECS riêng ngoài cluster Redis: đường page thứ hai độc lập với Checkly, cảnh báo khi latency lệch, và dashboard lịch sử bắt hồi quy chậm (bản phát hành mới, noisy neighbor). Sau failover phải chờ latency về nền mới coi là xong.
- **QStash: check bằng chính sản phẩm.** Publish một message thật, đích là heartbeat của Opsgenie. Publish lỗi thì Checkly đỏ; publish được mà không giao thì heartbeat im lặng và page. Cảnh báo cho biết **nửa nào của luồng** hỏng.

## Bài học cho SWE
- Dự phòng không được kiểm chứng thì không phải dự phòng: phải giám sát từng bản sao, vì failover tự động che mất việc mất bản sao ([[failover-va-replica]]).
- Định nghĩa "xong incident" bằng góc nhìn khách hàng (check bên ngoài + latency về nền), và tách chậm khỏi chết ([[su-co-va-postmortem]]).
- Monitoring as code giữ cho số check khớp với số tài nguyên khi fleet lớn lên.

## Liên quan
- [[observability-va-monitoring]]
- [[upstash-2026-redis-khi-mat-az]] · [[upstash-2026-qstash-tin-cay]]
- [[su-co-va-postmortem]] · [[failover-va-replica]] · [[xu-ly-su-co-va-on-call]]
