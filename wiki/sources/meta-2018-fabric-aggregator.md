---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-03-20 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2018/03/20/data-center-engineering/fabric-aggregator-a-flexible-solution-to-our-traffic-demand/"
tags: "Fabric Aggregator, Data center network, Wedge 100, FBOSS, BGP, East/west traffic, North/south traffic, Disaggregation, Backplane cabling"
concepts: ["do-tin-cay-va-multi-region", "chi-phi-ha-tang"]
fulltext: true
---
# Fabric Aggregator: A flexible solution to our traffic demand (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/03/20/data-center-engineering/fabric-aggregator-a-flexible-solution-to-our-traffic-demand/)

> Theo Facebook, năm 2018.

## Bối cảnh
- Mọi traffic ra vào data center đi qua tầng fabric aggregation: east/west giữa các toà nhà trong một region, north/south ra vào region. Cả hai tăng, với tốc độ khác nhau, và đòi port density lẫn capacity mỗi node.
- Cách cũ là chassis network đa dụng cỡ lớn; theo bài, nó không còn đáp ứng về quy mô, hiệu suất điện và độ linh hoạt.

## Thay đổi chính
- **Ghép từ switch Wedge 100 chạy FBOSS**, thay backplane điện của chassis bằng một bộ cáp nối các subswitch.
- **Mỗi node có hai lớp subswitch:** downstream chuyển traffic east/west trong region, upstream chuyển north/south và gom kết nối ra backbone. Thêm subswitch vào lớp nào thì capacity chiều đó tăng.
- **Không có controller trung tâm:** các subswitch chạy BGP với nhau, hoạt động độc lập, và giống hệt nhau về hardware lẫn software nên thay cho nhau được.
- Node đặt gọn một rack hoặc trải nhiều rack, tuỳ ràng buộc về chỗ, điện và failure domain; các phương án cáp đã gửi lên OCP.

## Vì sao
- Tách hai chiều traffic thành hai lớp cho phép scale east/west và north/south độc lập khi tỉ lệ giữa chúng đổi.
- Subswitch không phụ thuộc nhau nên lỗi bị cô lập; vận hành có thể rút một subswitch để debug, hoặc rút nhiều node cùng lúc nhờ dư thừa ở mức node.

## Bài học cho SWE
- Khi một thiết bị lớn trở thành giới hạn về capacity, thay nó bằng nhiều khối nhỏ giống nhau, độc lập, vì khi đó scale là thêm khối và lỗi chỉ mất một khối.
- Bài không nêu số liệu capacity, điện tiết kiệm được hay cái giá của việc vận hành nhiều thiết bị hơn.

## Liên quan
- [[do-tin-cay-va-multi-region]] · [[chi-phi-ha-tang]]
- [[meta-2014-data-center-fabric]] · [[meta-2019-f16-minipack]] · [[meta-2016-open-r]]
