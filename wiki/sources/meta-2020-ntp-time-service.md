---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-03-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2020/03/18/production-engineering/ntp-service/"
tags: "NTP, chrony, ntpd, Time synchronization, Stratum, GNSS, Atomic clock, Leap second, Smearing, 1PPS, Hardware timestamp, PTP, time.facebook.com"
concepts: ["observability-va-monitoring", "do-tin-cay-va-multi-region", "dong-ho-va-thoi-gian"]
fulltext: true
---
# Building a more accurate time service at Facebook scale (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2020/03/18/production-engineering/ntp-service/)

> Số liệu là "theo Facebook", năm 2020, đo trong lab timing và network data center của Facebook.

## Bối cảnh
- Facebook cần biết chính xác clock skew giữa hai server bất kỳ để datastore không đảo thứ tự transaction, và cần sync mọi server ở nhiều data center với độ chính xác dưới mili giây. Bài nêu thêm lý do: database multi-master đổi micro giây độ chính xác thành throughput lý thuyết, còn ghép log giữa các node cần độ chính xác cỡ mili giây.
- Fleet đang chạy ntpd, và đo thật cho thấy sai số thường tới khoảng 10 ms.
- Con số offset mà daemon tự báo không đáng tin: nó dựa trên giả định network path đối xứng, OS gửi packet ngay khi gọi `send()`, nhiệt độ và điện áp của oscillator không đổi. Ntpd báo lệch 0,185 ms nghĩa là thật ra có thể lệch ±2 ms.

## Thay đổi chính
1. **Dịch vụ NTP** chia bốn stratum: stratum 0 là vệ tinh GNSS, stratum 1 là atomic clock của Facebook sync với GNSS, stratum 2 là pool NTP server làm leap-second smearing, stratum 3 là tầng server phục vụ quy mô lớn, nhận giờ đã smear và không biết gì về leap second.
2. **Facebook thay ntpd bằng chrony** trên toàn infrastructure. Khi chrony nói chuyện với chrony, nó dùng extended NTP protocol (interleaved mode), làm sai số ước lượng giảm khoảng 100 lần.
3. **Phần đo** không tin số của daemon: ban đầu dùng oscilloscope so tín hiệu 1PPS (một xung mỗi giây) giữa atomic clock và server, rồi nối 1PPS của server ngược về stratum 1 để đo liên tục, sau cùng dùng một thiết bị test có GNSS và atomic clock, đóng timestamp cho packet NTP bằng giờ của chính nó và mang được giữa các data center.
4. **Chrony bật hardware timestamp** trên network card để bỏ phần delay không đo được giữa lúc gọi `write()` và lúc packet thật sự rời máy (scheduler của Linux, ARP).
5. **Dịch vụ public** time.facebook.com chạy ở PoP với năm endpoint ở năm vị trí địa lý; không fingerprint thiết bị theo IP. Leap second được smear sau sự kiện, trong khoảng 18 giờ, theo đường sin.

## Vì sao
- Kết quả đo bằng thiết bị lab trên cùng phần cứng: ntpd lệch từ −10 ms tới 3 ms, chrony trong ±200 µs, chrony có hardware timestamp phần lớn trong ±100 µs. Ntpd còn rơi 10 ms sau mỗi lần restart rồi mới chỉnh dần.
- Smearing chạy cùng lúc trên rất nhiều server stratum 2, nên các bước chỉnh phải gần như giống nhau giữa các server; đường sin mượt an toàn hơn cho ứng dụng. Facebook theo cách của chrony: chờ cờ leap second mà GNSS phát trước vài giờ, smear từ 00:00 UTC, thay vì dựa vào file leap-seconds.list như ntpd.
- Bài không nêu cái giá vận hành của việc chuyển cả fleet sang chrony; cách đo bằng 1PPS thì có cái giá rõ: cần cáp đồng trục, network card và server riêng, nên chỉ dùng để kiểm chứng.

## Bài học cho SWE
- Khi chọn hoặc tune giải pháp sync thời gian, kiểm chứng bằng nguồn đo độc lập (1PPS, thiết bị có GNSS và atomic clock) thay vì đọc offset của daemon, vì con số đó dựa trên giả định đối xứng và gửi tức thì mà network thật không thoả.
- Khi nhiều server cùng smear leap second, dùng cùng thuật toán và bước chỉnh nhỏ, vì client NTP so các nguồn với nhau và nguồn lệch sẽ bị coi là hỏng.

## Liên quan
- [[dong-ho-va-thoi-gian]]
- [[observability-va-monitoring]] · [[do-tin-cay-va-multi-region]]
- [[meta-2018-backbone-zero-touch-provisioning]]
