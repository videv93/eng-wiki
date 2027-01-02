---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-10-21 (trong URL). Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2020/10/21/networking-traffic/how-facebook-is-bringing-quic-to-billions/"
tags: "QUIC, HTTP/3, mvfst, Proxygen, Head-of-line blocking, BBR, GSO, Flow control, Rollout"
concepts: ["he-thong-do-tre-thap", "thu-nghiem-ab-va-experimentation", "transport-protocol"]
fulltext: true
---
# How Facebook is bringing QUIC to billions (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2020/10/21/networking-traffic/how-facebook-is-bringing-quic-to-billions/)

> Số liệu là "theo Facebook", năm 2020.

## Bối cảnh
- Facebook muốn thay TCP + HTTP/2 bằng QUIC + HTTP/3. QUIC tránh head-of-line blocking của TCP (một packet mất làm chậm mọi stream trên connection), có loss recovery tốt hơn trên network kém, và mã hoá toàn bộ nên middlebox không "đóng băng" protocol.
- Lúc viết hơn 75% traffic internet của Facebook đã dùng QUIC.

## Thay đổi chính
- **Tự viết implementation mvfst**, nối với Proxygen và Proxygen Mobile, để thử nhanh trong lúc chuẩn IETF còn đổi.
- **Thử trên traffic nội bộ trước:** nếu không ổn bên trong thì khó ổn trên internet. Bước này còn làm load balancer hiểu QUIC mà vẫn giữ release không downtime.
- **Rollout theo loại request:** đầu tiên là request GraphQL động trong app Facebook (request lỗi −6%, tail latency −20%, header −5% so với HTTP/2). Sau đó mới tới ảnh và video, sau khi tối ưu CPU (GSO gửi UDP theo batch, pacing, cấu trúc dữ liệu cho dữ liệu chưa ack) và kiểm BBR bằng load test tổng hợp.
- Video: thời gian giữa hai lần rebuffer tốt hơn tới 22%, lỗi −8%, stall −20%, rõ nhất ở network kém.

## Vì sao
- Regression đến từ app chứ không từ protocol: heuristic tuned cho TCP. Request động nhanh hơn làm app đòi quá nhiều ảnh/video cùng lúc; bộ ước lượng bandwidth đoán cao, chọn video nét quá sức network; flow control cố định cho HTTP/2 phải dò lại.

## Bài học cho SWE
- Đổi tầng transport thì kiểm cả heuristic phía client dựa trên timing cũ; thử nghiệm phải theo dõi metric của các loại request khác, không chỉ loại vừa chuyển.
- Rollout từ traffic nội bộ, rồi từng loại request, từng app.

## Liên quan
- [[transport-protocol]]
- [[he-thong-do-tre-thap]] · [[thu-nghiem-ab-va-experimentation]]
- [[meta-2020-live-streaming]]
