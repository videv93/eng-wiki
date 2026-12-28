---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-10-06 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 68)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2026/10/06/production-engineering/nts-authenticated-time-at-meta/"
tags: "NTS, NTP, RFC 8915, TLS 1.3, AEAD, Stateless cookie, HKDF, chrony, Certificate lifetime, Time sync"
concepts: ["bao-mat-ha-tang-va-secret", "xac-thuc-va-phan-quyen", "dong-ho-va-thoi-gian"]
fulltext: true
---
# NTS: Authenticated Time at Meta (2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/10/06/production-engineering/nts-authenticated-time-at-meta/) · mã nguồn: [facebook/time](https://github.com/facebook/time)

> Số liệu là theo Meta, năm 2026.

## Bối cảnh
- [[meta-2020-ntp-time-service]] làm time service của Meta chính xác hơn (chrony, từ 10 ms xuống 100 µs) và mở time.meta.com. Nhưng NTP không xác thực: client gửi 48 byte, nhận 48 byte và tin luôn.
- Đồng hồ là đầu vào cho certificate (notBefore/notAfter), hạn token, replay window và thứ tự log. Hai cách lách đều kém: bỏ kiểm certificate tới khi có giờ, hoặc lùi notBefore và nới cửa sổ kiểm.
- Theo ballot SC-081v3 của CA/Browser Forum, hạn certificate TLS công khai giảm còn 200 ngày từ 3/2026, 100 ngày từ 3/2027 và 47 ngày từ 3/2029, nên renew gần như hằng tháng và tự động qua ACME; một host lệch giờ sẽ renew sai mà không ai thấy.

## Thay đổi chính
Meta bật NTS (RFC 8915) ở nts.meta.com:
1. **Client** mở TLS 1.3 tới server NTS-KE (TCP/4460), thoả thuận thuật toán AEAD và rút hai session key (client sang server, server sang client) từ phiên TLS.
2. **Server NTS-KE** trả tám cookie, chỉ định NTP server cần dùng (time.meta.com) rồi đóng kết nối; bước này chạy một lần, không phải mỗi packet.
3. **Client** gửi NTPv4 trên UDP/123 kèm unique identifier, một cookie và authenticator.
4. **NTP server** mở cookie để lấy lại session key, kiểm authenticator, rồi trả lời kèm identifier cũ và cookie mới mã hoá bên trong authenticator của nó.
- **Cookie không cần state**: mỗi server tự tính khoá niêm phong cookie bằng HKDF-SHA256 từ một master secret chung và số ngày tính từ Unix epoch (chu kỳ 24 giờ, không theo múi giờ), chấp nhận hai ngày trước và một ngày sau. Không key ring, không replicate, không session table.
- Packet giả bị bỏ im lặng (không NAK, nên không ép được client làm lại key exchange); response replay mang sai identifier. Client NTP thường đi đường cũ.
- Phía client, một dòng chrony `pool nts.meta.com nts iburst maxsources 5` tạo năm nguồn độc lập, mỗi nguồn một phiên TLS và session key riêng.

## Vì sao
- Cách hiển nhiên là replicate key ring tới mọi server, biến time service thành bài toán distributed state. Rút khoá theo ngày cho phép server KE và NTP server ở hai nơi khác nhau không cần trao đổi gì, và thêm server chỉ là thêm server.
- Cookie mới nằm trong phần mã hoá nên mỗi lần nhìn thấy một blob khác, kẻ quan sát không theo dấu được client giữa các network; client dùng mỗi cookie một lần.
- Dùng `pool` thay `server` vì một nguồn là single point of failure; NTP cần nhiều nguồn để loại nguồn sai.
- MITM với NTP rất rẻ: chỉ cần trả lời trước server thật. Lùi đồng hồ làm certificate hết hạn hợp lệ lại; đẩy qua năm 2036 (field 32 bit của NTP quay vòng) có thể làm thiết bị không mở được TLS để nhận bản vá, phải factory reset.
- Cái giá và giới hạn theo bài: NTS không chống delay attack (lệch tới một nửa latency thêm vào), không giải bootstrapping vì TLS cần giờ gần đúng, không cứu server trả giờ sai, và wall clock vẫn có thể lùi. Client gốc của Android (SNTP) và Apple chưa có NTS.

## Bài học cho SWE
- Khi hệ thống dựa vào hạn của certificate hay token, coi nguồn giờ là một phần của security boundary, vì kẻ sửa được đồng hồ thì vô hiệu được mọi kiểm tra hết hạn.
- Khi nhiều server cần cùng một khoá xoay vòng, rút khoá từ master secret và chỉ số thời gian thay vì replicate key ring, vì không còn state để lệch nhau và thêm server không cần phối hợp.
- Khi đo khoảng thời gian trong code, dùng monotonic clock, vì giờ đã xác thực vẫn có thể nhảy lùi khi có leap second hoặc khi được chỉnh.

## Liên quan
- [[dong-ho-va-thoi-gian]]
- [[bao-mat-ha-tang-va-secret]] · [[xac-thuc-va-phan-quyen]]
- [[meta-2020-ntp-time-service]] · [[meta-2022-ptp-deployment]] · [[meta-2018-fizz-tls13]]
