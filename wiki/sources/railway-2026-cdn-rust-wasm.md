---
type: "source"
company: "Railway"
year: 2026
year_note: "Ngày đăng 2026-06-04 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://blog.railway.com/p/railway-cdn"
tags: "CDN, Rust, WASM, Anycast, BGP"
concepts: ["cdn-va-edge", "deploy-va-release-an-toan", "chi-phi-ha-tang"]
fulltext: true
---
# Tự xây CDN, bắt đầu từ cách deploy (Railway, 2026)

**[[railway]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.railway.com/p/railway-cdn)

> Theo Railway, 2026; bài của vendor giới thiệu sản phẩm. 30 triệu RPS trong tiêu đề là mức DDoS đã chịu được; đỉnh thường ngày khoảng 1 triệu.

## Bối cảnh
Edge của Railway trước đây chỉ chạy ở 4 region. Họ đã mua CDN ngoài và tích hợp thử, rồi bỏ vì hai lý do: vendor đổi chậm hơn sản phẩm của họ, và nhiều khách có kiểu kết nối lạ mà vendor không hỗ trợ. Khoảng 20% ticket hỗ trợ là về network.

Họ còn có một lợi thế: **giữ cả edge lẫn origin**. Họ biết chính xác ứng dụng chạy ở đâu, và biết lúc nào khách deploy để tự xoá cache HTML.

## Nghĩ về deploy trước
Railway từng sợ nâng cấp proxy cũ vì một lỗi chạm vào mọi traffic. Nên họ tách làm hai phần theo tốc độ thay đổi:

| Phần | Việc | Đổi thường xuyên? |
|---|---|---|
| `hikari` (Rust) | Giữ kết nối, TLS, cache | Hiếm; bản cũ chuyển socket cho bản mới |
| `hikari-guest` (WASM) | Luật cache, WAF, giới hạn theo domain | Liên tục, lên edge trong vài giây |

Một process nạp được nhiều phiên bản guest và chọn theo **từng request**. Đổi luật vì vậy không đụng tới kết nối đang mở.

Hai phần còn lại: agent `hikari-keeper` trên mỗi node liên tục đưa máy về trạng thái mong muốn (thay Ansible, vốn chậm và khó kiểm), và một control plane theo dõi, dừng rollout khi có lỗi.

## Cho WASM đủ nhanh
Tạo một guest mất khoảng 10 μs, nên họ giữ sẵn. Một pool chung cho mọi core sẽ bắt các core tranh nhau cache line. Họ cho **mỗi core một thread và một pool riêng**, kết nối ở nguyên trên một core.

## Anycast không biết khoảng cách
BGP chọn đường ít network nhất. Nếu ISP của user và Railway cùng nối với một nhà transit, nhưng Railway chỉ nối ở bên kia địa cầu, traffic đi vòng cả thế giới. Cách chỉnh là gắn BGP community, kiểu "đừng quảng bá route này ra ngoài Nhật". Có transit không hỗ trợ thì đành chịu.

Node chỉ quảng bá IP khi health check cục bộ tốt, nên node hỏng tự rời khỏi anycast.

## Quy mô
60 PoP, hơn 180 node, phục vụ toàn bộ traffic của Railway. "30 ngày" chỉ tính phần mềm: phần cứng đặt từ vài tháng trước, và lúc viết bài khoảng 40% địa điểm **chưa nhận được máy**. Bài không nêu chi phí hay latency so với CDN cũ.

## Bài học cho SWE
- Khi một process giữ kết nối lâu mà luật lại đổi liên tục thì tách luật ra module nạp được lúc chạy (vì deploy luật không nên làm rớt kết nối).
- Khi pool chung thành chỗ tranh chấp thì chia theo core (vì mỗi lần lấy và trả đều tốn atomic op).
- Khi dùng anycast thì theo dõi đường đi thật theo từng ISP (vì BGP không nhìn thấy latency).

## Liên quan
- [[cdn-va-edge]]
- [[deploy-va-release-an-toan]] · [[chi-phi-ha-tang]]
- [[railway-2026-su-co-cache-du-lieu-user]] (incident với CDN của vendor, ba tháng trước) · [[dropbox-2018-traffic-infrastructure]]
