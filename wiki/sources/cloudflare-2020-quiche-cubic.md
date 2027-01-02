---
type: "source"
company: "Cloudflare"
year: 2020
year_note: "Ngày đăng 2020-05-08 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://blog.cloudflare.com/cubic-and-hystart-support-in-quiche/"
tags: "QUIC, quiche, CUBIC, HyStart++, Reno, Packet loss, qlog"
concepts: ["transport-protocol"]
fulltext: true
---
# Congestion control trong QUIC: CUBIC và HyStart++ (Cloudflare, 2020)

**[[cloudflare]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://blog.cloudflare.com/cubic-and-hystart-support-in-quiche/)

> Theo Cloudflare, 2020 (nhà cung cấp, kể về thư viện của mình). Số đo trong phòng lab: 5 Mbps, RTT 60 ms, file 8 MB.

## Bối cảnh
quiche là bản QUIC của Cloudflare. Bản nháp chuẩn QUIC gợi ý bắt đầu bằng **Reno** vì đơn giản, và để ngỏ cho ai muốn dùng thuật toán khác. Cloudflare đã chạy CUBIC trên production, rồi thêm HyStart++.

## Ba thuật toán khác nhau ở đâu
| | Việc nó làm |
|---|---|
| Reno | Mất packet thì cắt cửa sổ 50%, sau đó tăng đều từng chút |
| CUBIC | Cắt 30%, tăng nhanh lúc đầu, chậm lại khi gần mức từng bị nghẽn |
| HyStart++ | Chỉ sửa **giai đoạn khởi động**: thấy RTT tăng thì bớt tăng tốc, không đợi tới lúc mất packet |

## Kết quả trong lab
- **Không mất packet:** TCP và QUIC gần như nhau, QUIC chậm hơn một chút.
- **Mất packet từ 0 tới 8%:** càng mất nhiều, QUIC với CUBIC càng hơn TCP với CUBIC.
- **HyStart++:** không làm tải nhanh hơn, nhưng **bớt nhiều packet mất**, vì không bắn quá sức đường truyền lúc đầu.

## Vì sao QUIC chịu mất packet tốt hơn
QUIC gộp kinh nghiệm của TCP vào ngay trong chuẩn: phát hiện mất packet theo cả thứ tự lẫn thời gian, và ACK mang được danh sách dài hơn về những gì đã nhận. Mất nhiều packet cùng lúc thì vẫn hồi phục nhanh.

Thuật toán nằm trong thư viện chứ không trong kernel, nên đổi được bằng một lời gọi API cho từng kết nối. quiche xuất log dạng qlog; vẽ ra là thấy cửa sổ lên xuống thế nào.

Bài không nêu số từ production; lúc này quiche cũng chưa có pacing và BBR.

## Bài học cho SWE
- Khi so QUIC với TCP thì thử ở nhiều mức mất packet (vì ở mức 0% gần như không thấy khác biệt).
- Khi đánh giá congestion control thì đo cả số packet mất (vì HyStart++ không đổi thời gian tải mà vẫn có ích cho đường truyền).

## Liên quan
- [[transport-protocol]]
- [[dropbox-2019-bbrv2-edge]] · [[meta-2019-copa]] · [[dropbox-2021-upload-windows-tcp]] (RACK và HyStart++ trên Windows)
