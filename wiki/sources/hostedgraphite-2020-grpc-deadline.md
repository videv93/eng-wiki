---
type: "source"
company: "Hosted Graphite"
year: 2020
year_note: "Ngày trên trang 2020-11-18; nội dung kể lúc gRPC ra bản 1.14 tới 1.16, bài không nêu năm."
stage: "2. Tăng trưởng"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://blog.hostedgraphite.com/blog/deadlines-lies-and-videotape-the-tale-of-a-grpc-bug"
tags: "gRPC, Deadline, TCP_USER_TIMEOUT, tcp_syn_retries, Keepalive, Linux"
concepts: ["timeout-va-tail-latency", "rpc-va-schema-evolution", "transport-protocol", "su-co-va-postmortem"]
fulltext: true
---
# Đặt deadline cho gRPC mà vẫn treo tới 20 phút (Hosted Graphite, 2020)

**[[hostedgraphite]] · 2020 · 2. Tăng trưởng · Độ khó: Nâng cao** — [bài gốc](https://blog.hostedgraphite.com/blog/deadlines-lies-and-videotape-the-tale-of-a-grpc-bug)

> Số liệu là theo Hosted Graphite, 2020.

## Bối cảnh
Hosted Graphite tách một phần pipeline nhận metric thành hai tầng nối bằng gRPC. Mỗi node tầng trên gửi tới hàng trăm node tầng dưới. Họ đặt deadline cho từng call, để một node hỏng không giữ chân các node khác.

Vậy mà thỉnh thoảng cả tầng trên đứng im, từ vài giây tới vài phút, ngừng gửi cho **mọi** node. Manh mối đến từ một incident: đứng im đúng lúc mất network tới vài node.

## Cách truy
1. Dùng `iptables` cắt network giữa hai node khoẻ là tái hiện được.
2. Trace lời gọi thư viện cho thấy chỗ kẹt nằm trong gRPC.
3. Ví dụ helloworld lúc đầu không lỗi. Gửi message **lớn hơn** thì kẹt gần như ngay.

## Hai lỗi chồng nhau
| Lúc nào | Vì sao kẹt | Kẹt tối đa | Cách gỡ |
|---|---|---|---|
| Kết nối đang mở thì mất network | TCP send buffer đầy, lần ghi kế tiếp bị chặn; deadline của gRPC không cứu được | Khoảng 15–20 phút, tới khi kernel bỏ cuộc | Keepalive cùng `TCP_USER_TIMEOUT`, có từ gRPC 1.16 |
| Đang mở kết nối mới | Kernel gửi lại SYN 6 lần, mỗi lần nghỉ gấp đôi | 127 giây | Hạ `tcp_syn_retries` còn 2 hoặc 3 (7 hoặc 15 giây) |

Lỗi thứ hai chỉ lộ ra sau khi đã sửa lỗi đầu và deploy, vì `TCP_USER_TIMEOUT` chỉ áp dụng cho kết nối đã mở.

## Cái giá
- `tcp_syn_retries` là cấu hình của cả server, không riêng gRPC. Lúc viết bài, gRPC chưa cho đặt riêng từng socket.
- Keepalive quá dày thì tốn traffic và dễ báo nhầm khi latency tăng.
- Bản gRPC cho Python cài qua `pip` không bật `TCP_USER_TIMEOUT`; muốn có thì phải tự build từ source.

## Bài học cho SWE
- Khi dựa vào deadline của thư viện thì thử bằng cách cắt network thật (vì timeout ở tầng trên không chắc gỡ được chỗ kẹt ở tầng dưới).
- Khi tái hiện lỗi network thì thử cả message lớn (vì buffer phải đầy thì lỗi mới hiện).
- Khi thấy treo đúng 127 giây thì nghĩ tới lúc mở kết nối (vì đó là tổng thời gian gửi lại SYN mặc định của Linux).

## Liên quan
- [[timeout-va-tail-latency]]
- [[rpc-va-schema-evolution]] · [[transport-protocol]] · [[su-co-va-postmortem]]
- [[gitlab-2019-tcp-keepalive]] · [[janestreet-2026-network-maintenance-6-bugs]] (timeout không bao DNS)
