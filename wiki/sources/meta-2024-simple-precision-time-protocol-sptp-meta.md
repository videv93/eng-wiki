---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-02-07 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2024/02/07/production-engineering/simple-precision-time-protocol-sptp-meta/"
tags: "SPTP, PTP, IEEE 1588, Clock synchronization, Clock ensemble, Window of uncertainty, Unicast, Data center"
concepts: ["he-thong-do-tre-thap", "chi-phi-ha-tang", "dong-ho-va-thoi-gian"]
fulltext: true
---
# Simple Precision Time Protocol (SPTP) ở Meta (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/02/07/production-engineering/simple-precision-time-protocol-sptp-meta/)

> Theo Meta, 2024. Số đo là từ thử nghiệm của Meta với một time appliance; mức cải thiện phụ thuộc số time server mà client theo dõi.

## Bối cảnh
Khi triển khai PTP vào data center, Meta nhận ra unicast profile IEEE 1588 (G.8265.1, G.8275.2) mang nhiều phức tạp không cần thiết (2024):
- Một luồng PTPv2 unicast dùng khoảng 11 loại message (kèm negotiation, grant cancellation...), tốn network trên time appliance phục vụ nhiều client.
- Mô hình subscription buộc cả client và server giữ state, nên tốn CPU và memory, có giới hạn capacity cứng, code phức tạp và fragile.
- Một client crash khiến "abandoned sync": server vẫn gửi sync và followup tới khi subscription hết hạn, có thể hàng giờ.
- Server-driven, tin hoàn toàn timestamp của server, và có hệ số khuếch đại DoS gần như vô hạn. Data center có hàng trăm nghìn client và không có multicast nên các đánh đổi này đắt.

## Thay đổi chính
SPTP bỏ subscription và state, chỉ còn trao đổi do client điều khiển với 3 packet:
1. Client gửi delay request (gắn cờ profile-specific 1 để phân biệt với PTPv2), ghi T3.
2. Server trả sync chứa T4, ghi T1.
3. Server gửi ngay followup/announce chứa T1 và correction field CF1; client ghi T2.

Client tính mean path delay và clock offset bằng công thức PTPv2 hai bước, nên tương thích phần cứng sẵn có. Vì client chủ động hỏi nhiều server cùng lúc, nó có thể so offset giữa các nguồn và phát hiện server sai. Phía trên, Meta dùng clock ensemble: loại clock lệch bằng tiêu chí Chauvenet trên 400 mẫu gần nhất, rồi lấy trung bình có trọng số nghịch với variance của các clock còn lại, cấp cho ứng dụng thời gian kèm window of uncertainty qua `fbclock`.

## Vì sao
Không còn state giữa các lần trao đổi nên không có abandoned sync và không có giới hạn số subscriber. Client quản lý cuộc trao đổi nên theo dõi được nhiều nguồn thời gian và tăng độ tin cậy.

## Kết quả
Trên một client, độ chính xác clock sync không giảm so với PTP. Khi chỉ có một time appliance phục vụ cả network, SPTP cải thiện hơn 40% CPU, 70% memory và 50% network (2024).

## Cái giá
SPTP mất signaling message nên chưa hợp hệ cần subscription và authentication (bài nói có thể bù bằng PTP TLV). Bài không nêu số cho các cấu hình nhiều server.

## Bài học cho SWE
- Khi giao thức nhiều bước giữ state trên cả hai phía mà môi trường là network tin cậy thì rút xuống trao đổi ngắn do client điều khiển, không lưu state (vì state là nguồn chi phí và lỗi như abandoned sync).
- Khi cần độ tin cậy của thời gian thì để client đối chiếu nhiều nguồn và loại nguồn lệch (vì một server sai sẽ không bị phát hiện nếu client chỉ theo một nguồn).

## Liên quan
- [[dong-ho-va-thoi-gian]]
- [[he-thong-do-tre-thap]] · [[chi-phi-ha-tang]]
- [[meta-2020-ntp-time-service]] · [[meta-2022-ptp-deployment]]
