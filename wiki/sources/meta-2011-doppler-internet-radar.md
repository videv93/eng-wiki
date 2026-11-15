---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-07-20 (trong URL); dữ liệu Doppler gom trong khoảng một năm trước đó. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 70, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2011/07/20/web/doppler-internet-radar/"
tags: "Doppler, RUM, DNS latency, RTT, Autonomous system, Netlab, Global server load balancing, Resolver"
concepts: ["observability-va-monitoring", "he-thong-do-tre-thap"]
fulltext: true
---
# Doppler: Internet Radar (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2011/07/20/web/doppler-internet-radar/)

> Số liệu là theo Facebook, 2011.

## Bối cảnh
- Đa số user ở cách data center hàng nghìn dặm, và Facebook chỉ kiểm soát một đầu kết nối. Cần biết DNS provider nào kém ở đâu, nhóm user nào bandwidth thấp hay latency cao, để quyết định tối ưu network byte hay server CPU.
- Nguyên tắc của Doppler: experiment nhẹ, chạy liên tục, càng nhiều mẫu càng tốt, chấp nhận kém chi tiết. Doppler đo internet tổng thể, không đo từng user.

## Thay đổi chính
1. **Probe:** một JavaScript khoảng 100 dòng gắn vào một mẫu nhỏ ngẫu nhiên page hit, 5–50 triệu experiment mỗi ngày.
2. **Experiment A:** tải ảnh tí hon từ hostname ngẫu nhiên dưới wildcard `*.dns.facebook.com`, nên không cache nào có sẵn: gồm DNS lookup đầy đủ, TCP handshake và một HTTP request.
3. **Experiment B:** tải ảnh thứ hai cùng hostname, DNS đã cache, chỉ còn TCP connect và HTTP. A − B là DNS latency worst case; B/2 xấp xỉ RTT vì B tương đương hai round trip.
4. **Server:** probe gửi kết quả về bằng AJAX; server ghi thêm server name, IP user, data center, timestamp. Geolocate IP rồi rollup theo quốc gia × data center; thêm autonomous system number để khoanh vùng vấn đề network tới từng ISP.
- **Dùng dữ liệu:** biểu đồ cho thấy đứt cáp biển; Netlab là "pessimizing proxy" thêm delay và packet loss theo số thật của từng nước để engineer ở Palo Alto thấy trải nghiệm user ở xa; đánh giá TCP tuning và phần cứng mới bằng cách áp vào một cluster rồi so với control; thêm experiment ảnh kích thước cố định để đo bandwidth.
- **Đang làm (2011):** global server load balancing dựa trên DNS. DNS server chỉ thấy resolver, không thấy user, nên chọn data center gần resolver. Doppler join log đo (ID, IP user, latency) với log DNS server (ID, IP resolver) theo hostname ngẫu nhiên, ra bản đồ latency thật giữa resolver và data center, thay cho khoảng cách địa lý.

## Vì sao
- Hostname duy nhất là ID chung cho hai log, nên có latency theo resolver mà không cần cả thế giới áp dụng extension DNS mang IP user mà Google đề xuất.
- Đo liên tục cho phép nhìn lại: một thay đổi cấu hình áp vào VIP hai tuần trước khi tác giả biết vẫn thấy được hiệu quả trên biểu đồ.
- Cái giá theo bài: kém chính xác hơn phần mềm đo chạy cả hai đầu, bù bằng hàng nghìn mẫu được lấy trung bình.

## Bài học cho SWE
- Khi chỉ kiểm soát được phía server, đo từ client bằng probe nhẹ trên mẫu nhỏ và chạy liên tục, vì số mẫu lớn bù cho độ chính xác thấp và dữ liệu cũ dùng được để xem lại thay đổi.
- Khi cần nối hai log ở hai hệ thống, nhúng một ID duy nhất vào chính request (ở đây là hostname), vì không cần đổi protocol mà vẫn join được.

## Liên quan
- [[observability-va-monitoring]] · [[he-thong-do-tre-thap]]
- [[meta-2018-location-aware-distribution]]
