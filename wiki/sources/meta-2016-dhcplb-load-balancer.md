---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-09-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2016/09/13/data-infrastructure/dhcplb-an-open-source-load-balancer/"
tags: "DHCP, DHCPLB, ISC Kea, Anycast, ECMP, BGP, ExaBGP, Go, A/B test, Load balancer, DHCPv6, Scuba, Configerator, Tupperware"
concepts: ["hot-partition-va-thundering-herd", "deploy-va-release-an-toan", "service-mesh-va-load-balancing"]
fulltext: true
---
# DHCPLB: An open source load balancer (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/09/13/data-infrastructure/dhcplb-an-open-source-load-balancer/)

> Theo Facebook, 2016. Bài tiếp theo (2019, dhcplb thành server): [[meta-2019-dhcplb-server]].

## Bối cảnh
- Theo bài năm 2015 của Facebook, KEA DHCP stateless chạy trên toàn fleet, sau anycast VIP chia bằng hash ECMP của BGP. Dashboard cho thấy trong một data center, một server nhận phần lớn request.
- Nguyên nhân là anycast cộng topology. BGP/ECMP chỉ nhìn topology và số hop, không nhìn số request mỗi path, nên chỉ cân khi receiver cách đều sender. KEA không được đặt đối xứng trong fabric vì container infrastructure không thấy topology tới mức fabric pod.
- Đầu năm 2016 (trước bài), một incident: rack bị ngập DHCP request, chỉ KEA gần nhất nhận, các server khác gần như rảnh. Response latency tăng, rồi máy không lấy được IP.

## Thay đổi chính
1. **Hackathon Dublin (4/2016), hai ngày:** prototype load balancer đứng sau anycast VIP, đọc danh sách DHCP server từ file; chỉ có DHCPv4.
2. **Một intern cùng hai production engineer (hè 2016) đưa lên production:** DHCPv6 relay theo RFC3315 cho cluster v6-only; log mọi request, exception, số liệu hiệu năng vào Scuba; hot-reload config bằng fsnotify; quảng bá VIP qua ExaBGP.
3. **Balancer chọn server bằng ModuloN:** hash Transaction ID (theo bài; đoạn code trong bài hash `ClientID`) rồi mod số server; có thêm RoundRobin.
4. **Cấu hình chia hai pool RC và STABLE** theo tỉ lệ, quyết định bằng hash Transaction ID. KEA build hai lần mỗi tuần, lên RC trước với tỉ lệ thấp (thường khoảng 5%), dashboard không thấy regression thì promote. File override theo MAC chuyển request của một máy tới server chỉ định để tái hiện lỗi trên máy dev.
5. **ToR relay broadcast DHCP tới hai anycast VIP** (v4, v6); dhcplb chạy trên Tupperware ở mọi region nhận VIP đó và chia cho KEA trong các cluster cùng region.

## Vì sao
- Chọn server bằng hash mod N không phụ thuộc vị trí trong network, nên tải không còn dồn về server gần nhất. Sau rollout, graph cho thấy request chia đều hơn ngay.
- VIP duy nhất làm config ToR đơn giản, không cần template. Trước dhcplb không có cách tiện để chuyển một nhóm máy sang bản KEA đang test; giờ có A/B và override, còn black-hole hoặc throttle được client xấu.
- Bài không nêu số liệu cân tải sau rollout (chỉ có graph) và không nêu cái giá của dhcplb.

## Bài học cho SWE
- Khi chia tải bằng anycast/ECMP mà không đặt được receiver cách đều sender thì thêm load balancer sau VIP chọn server bằng hash (vì ECMP chỉ nhìn topology và số hop, không nhìn số request).
- Khi server được build thường xuyên thì cho load balancer gửi một tỉ lệ nhỏ traffic sang pool RC và chỉ promote khi dashboard không thấy regression (vì trước đó không có cách tiện để đưa một nhóm máy sang bản test).

## Liên quan
- [[service-mesh-va-load-balancing]]
- [[hot-partition-va-thundering-herd]] · [[deploy-va-release-an-toan]]
- [[meta-2019-dhcplb-server]] · [[meta-2018-katran-l4-load-balancer]] · [[meta-2014-data-center-fabric]]
