---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-11-21 (trong URL); bài có đoạn cập nhật 2/2024 về client SPTP. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/11/21/production-engineering/precision-time-protocol-at-meta/"
tags: "PTP, Time Appliance, Time Card, GNSS, Atomic clock, ptp4u, ptp4l, fbclock, Window of Uncertainty, Transparent clock, Hardware timestamp, Linearizability, Go"
concepts: ["do-tin-cay-va-multi-region", "observability-va-monitoring", "giao-dich-phan-tan", "dong-ho-va-thoi-gian"]
fulltext: true
---
# How Precision Time Protocol is being deployed at Meta (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/11/21/production-engineering/precision-time-protocol-at-meta/)

> Số liệu là theo Meta, năm 2022. Bài giới thiệu cùng ngày: [[meta-2022-ptp-future-computing]].

## Bối cảnh
- Ví dụ của bài: client ghi rồi đọc ngay, read rơi vào replica chưa có bản ghi mới, user không thấy write của chính mình. Cách thường làm là đọc nhiều replica rồi chờ quorum, tốn tài nguyên và thêm round trip.
- Nếu mọi node có timestamp chính xác, replica chỉ cần chờ tới khi bắt kịp read timestamp cộng **Window of Uncertainty (WOU)**. Thí nghiệm của Meta cho thấy bản PTP đầu tiên tốt hơn khoảng 100 lần so với NTP tốt nhất họ có.

## Thay đổi chính
Kiến trúc chia ba phần: PTP rack, network, client.
1. **Antenna GNSS** đặt nơi trời thoáng; tín hiệu đi bằng GNSS-over-fiber (khoảng 4,9 ns mỗi mét cáp, khoảng 45 ns mỗi hộp chia), nên latency đầu cuối cố định và bù được ở Time Appliance.
2. **Time Appliance** gồm Time Card (FPGA, atomic clock; nhiều vendor làm theo spec OCP để tránh một bug chung) và NIC. Daemon oscillatord cấu hình và theo dõi GNSS và atomic clock; dữ liệu đó quyết định appliance được nhận traffic hay bị drain. ts2phc căn đồng hồ NIC theo xung PPS từ Time Card, offset giữ trong ±50 ns.
3. **ptp4u**, PTP server unicast viết bằng Go, phục vụ hơn một triệu client mỗi máy. Service **c4u** tính ClockClass và ClockAccuracy từ nhiều nguồn; mất GNSS thì chuyển sang HOLDOVER và client tự rời đi.
4. **Network** chỉ dùng transparent clock: mỗi switch ghi thời gian gói nằm trong switch vào Correction Field, client tính path delay từ bốn timestamp và hai giá trị CF.
5. **Client** dùng ptp4l để căn đồng hồ của NIC (không căn system clock), truyền TAI như một counter tăng đều. API **fbclock** không trả `time.Now()` mà trả khoảng `earliest`–`latest`; ứng dụng chờ hết khoảng đó để bảo đảm thứ tự transaction.
6. **Giám sát**: thiết bị Calnex Sentinel đo độc lập từng appliance, tool ptpcheck, counter ngay trong fbclock, và linearizability check: fbclock hỏi song song các time server khác, nếu đa số lệch nhiều thì server đang theo mới là thứ sai.

## Vì sao
- Server PTP có sẵn, kể cả loại tăng tốc bằng FPGA, chỉ được khoảng 50.000 client mỗi máy. Precision nằm ở hardware timestamp nên server không cần code C tối ưu; Go với channel chuyển subscription giữa các worker là đủ.
- Boundary clock phải là thiết bị đặc biệt, cần holdover tốt và phải hỗ trợ truyền tiếp. Bỏ transparent clock trên một switch thì offset nhảy từ khoảng ±100 ns lên -400 µs, mà không có cách đơn giản để phát hiện; switch buffer lớn có thể giữ gói vài millisecond.
- Copy đồng hồ từ Time Card sang NIC qua PCIe mất khoảng 1–2 µs, nên phải dùng dây PPS riêng.
- Software timestamp trên host bận lệch tới hàng trăm µs, nên Meta bỏ ý định giả lập hardware timestamp.
- Một NIC phổ biến chỉ có buffer timestamp 128 gói và không phân biệt gói PTP, driver còn lặng lẽ đặt software timestamp vào chỗ hardware timestamp. Meta thêm bộ lọc offset outlier để servo không đẩy tần số quá mức.
- BMCA chọn server theo MAC khi mọi thuộc tính bằng nhau, nên một server hút hết client. Meta thêm Priority3 để mỗi client ưu tiên server khác nhau.
- WOU tính bằng cộng variance dọc cây đồng hồ: GNSS 12 ns, atomic clock 43 ns, ts2phc 52 ns, ptp4l 61 ns cho khoảng 92 ns, khớp số đo thực; nhân 4,745 cho độ tin cậy 99,9999% ra khoảng 436 ns. Khi mất kết nối, WOU nở dần theo độ ổn định đo được của oscillator.
- Cái giá theo bài: hành trình mất nhiều năm, phải làm lại từ antenna tới API client; NIC multi-host chia một đồng hồ cho nhiều host vẫn là trường hợp khó, mỗi vendor xử lý một kiểu với precision khác nhau.

## Bài học cho SWE
- Khi ứng dụng dựa vào thời gian để xếp thứ tự, trả về một khoảng có độ tin cậy biết trước thay vì một timestamp, vì offset luôn thay đổi theo drift, nhiệt độ và các lần hiệu chỉnh.
- Khi client tin một nguồn duy nhất (PTP không chọn theo quorum như NTP), thêm bước đối chiếu với các nguồn khác, vì server sai vẫn có thể đồng bộ hoàn hảo với client.
- Khi tie-breaker mặc định là cố định (như MAC address), thêm một mức ưu tiên theo client, vì nếu không mọi client sẽ dồn về cùng một server.

## Liên quan
- [[dong-ho-va-thoi-gian]]
- [[do-tin-cay-va-multi-region]] · [[observability-va-monitoring]] · [[giao-dich-phan-tan]]
- [[meta-2022-ptp-future-computing]] · [[meta-2020-ntp-time-service]] · [[meta-2018-katran-l4-load-balancer]]
