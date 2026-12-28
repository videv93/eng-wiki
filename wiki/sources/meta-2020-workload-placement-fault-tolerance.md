---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-09-08 (trong URL); incident Forest City xảy ra năm 2017. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2020/09/08/data-center-engineering/fault-tolerance-through-optimal-workload-placement/"
tags: "Fault domain, Workload placement, Buffer capacity, Data center, Integer linear programming, Rack placement, Rebalancing, Shard Manager, Maintenance, Infrastructure as a service"
concepts: ["do-tin-cay-va-multi-region", "chi-phi-ha-tang", "data-placement-va-locality"]
fulltext: true
---
# Fault tolerance through optimal workload placement (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2020/09/08/data-center-engineering/fault-tolerance-through-optimal-workload-placement/)

> Số liệu là "theo Facebook", năm 2020. Bài không nêu kích thước thật của fault domain hay lượng buffer đã tiết kiệm.

## Bối cảnh
- Năm 2017, một con rắn bò vào hạ tầng điện ở data center Forest City (North Carolina), gây chập một switchboard chính và làm mất 3% capacity. 97% còn lại vẫn chạy, nhưng user vẫn thấy lỗi và Facebook phải chuyển traffic ra khỏi cả data center.
- Nguyên nhân là placement: 3% server đó tình cờ chạy phần lớn capacity của vài hệ thống quan trọng. Lỗi trên một phần nhỏ data center thành mất cả data center.
- Mô hình disaster recovery khi đó giữ một data center dự phòng để chịu mất trọn một data center. Khi số data center tăng, cách này scale kém.

## Thay đổi chính
Facebook chia mỗi data center thành vài chục **fault domain** (chọn theo thiết kế vật lý, logic và loại lỗi hay gặp), giữ buffer bằng đúng một fault domain, rồi rải đều workload ở ba tầng:
1. **Hệ thống đặt rack** quyết định vị trí từng rack mới tới data hall, hàng và vị trí trong hàng bằng integer linear programming, cân giữa không gian, điện, network, nhiệt và độ rải qua fault domain. Rack cũ đặt lệch thì hệ thống tính các lần dời rack vật lý.
2. **Hệ thống cấp capacity cho service** ưu tiên rải đều qua fault domain khi cấp mới, và liên tục rebalance capacity cũ (hàng trăm nghìn lần move và swap) mỗi khi có data hall mới, máy hỏng hay máy bị gỡ.
3. **Shard Manager** biết fault domain khi gán shard cho instance, để không có shard nào mà mọi replica (hoặc mọi primary) dồn vào một fault domain.
4. **Khi một fault domain hỏng**, workload chuyển sang buffer đã cấp sẵn cho từng service và cũng rải qua các fault domain khác, nên không phải xin capacity lúc incident.
5. **Bảo trì** (firmware switch, kernel, sửa điện) được coi là một lần "hỏng" có chủ đích: làm hết mọi thứ trong một fault domain rồi sang domain kế tiếp, thay vì báo từng service owner dời đi.

## Vì sao
- Lượng buffer phụ thuộc vào độ rải. Trong ví dụ của bài, ba loại phần cứng đặt lệch qua ba fault domain cần 150 máy buffer, đặt đều chỉ cần 100 máy, vì mất domain nào cũng chỉ mất một phần đều của mỗi loại.
- Service stateful còn phải rải cả dữ liệu: loại "fail in place" coi buffer là capacity thường và chỉ sống được nếu replica không cùng domain; loại phải migrate dữ liệu thì mỗi shard phải chuyển tốn I/O và bandwidth, nên cần ít shard bị ảnh hưởng nhất.
- Độ rải không bao giờ hoàn hảo: nhu cầu mua rack đổi theo quý (quý này compute, quý sau storage), các data hall xây ở thời điểm khác nhau có thiết kế điện, network, làm mát khác nhau; service cần một thế hệ CPU chỉ có ở vài hall, hoặc cần đặt gần service khác để latency thấp.
- Cái giá theo bài: dời rack vật lý cần phối hợp nhiều team (team tại chỗ, service owner drain rack, team automation), và các ràng buộc riêng của service có thể cần thêm buffer.

## Bài học cho SWE
- Khi thiết kế chịu lỗi dưới mức data center, rải đều phần cứng, service và replica qua các fault domain trước khi tính buffer, vì đặt lệch làm buffer cần thiết tăng và biến lỗi nhỏ thành drain cả data center.
- Khi hệ thống đã chịu được mất bất kỳ một fault domain, gom bảo trì theo fault domain, vì khi đó bảo trì chỉ là một lần lỗi có kế hoạch và không cần báo từng service owner.

## Liên quan
- [[data-placement-va-locality]]
- [[do-tin-cay-va-multi-region]] · [[chi-phi-ha-tang]]
- [[meta-2020-shard-manager]] · [[meta-2020-twine-shared-infrastructure]] · [[meta-2020-hardware-remediation]]
