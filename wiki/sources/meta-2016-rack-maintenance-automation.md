---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-07-11 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2016/07/11/production-engineering/making-facebook-self-healing-automating-proactive-rack-maintenance/"
tags: "FBAR, Aggregate Maintenance Handlers, Dapper, Rack maintenance, Preflight check, Capacity, Race condition, Auto remediation"
concepts: ["tu-dong-hoa-van-hanh", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Making Facebook self-healing: Automating proactive rack maintenance (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/07/11/production-engineering/making-facebook-self-healing-automating-proactive-rack-maintenance/)

> Theo Facebook, 2016. Nền tảng bên dưới là FBAR (2011): [[meta-2011-fbar-tu-sua-loi]].

## Bối cảnh
- FBAR tự rút từng server lỗi khỏi production. Nhưng maintenance còn ở mức rack hoặc failure domain khác (network switch, nguồn điện dự phòng); nhiều service chung một rack, nên làm hằng ngày sẽ làm gián đoạn hàng chục team, có team nhiều lần trong năm. Gọi logic disable từng host của FBAR nối tiếp hay song song đều không đủ an toàn cho nhiều host.

## Thay đổi chính
1. **Người lên lịch mô tả impact:** Aggregate Maintenance Handler nhận scope (danh sách server), loại (mất network, mất điện), giờ bắt đầu và thời lượng. Mỗi service dựng ma trận quyết định theo loại và độ dài: web server stateless chỉ cần rời load balancer pool; MySQL replica chịu được mất điện ngắn, nhưng mất network nhiều giờ thì tụt replication quá xa, nên thay replica trước.
2. **Preflight check** kiểm các server không bị ảnh hưởng có đủ capacity không, trả true/false để chạy hoặc dừng; team gọi được nó lúc lên lịch.
3. **Pre-disable** giữ cho host spare không bị đưa nhầm vào production khi thay nhiều host cùng lúc.
4. **Host-level disable** chạy song song logic từng host kế thừa từ FBAR; **post-disable** kiểm kết quả, cho bỏ qua một số lỗi dưới ngưỡng. Enable đi ba bước tương ứng.
5. **Dapper** cho team data center, TPM, infrastructure và production engineer lên lịch bằng cùng mô tả impact, điều phối automation với phần làm tay. Automation lỗi thì chủ service được báo và phải xác nhận tay trước khi maintenance chạy tiếp.

Cái giá: automation cố ý bảo thủ, chọn can thiệp thủ công thay vì thao tác quy mô lớn có thể rủi ro; preflight fail hay service degraded thì maintenance chờ người.

## Vì sao
- Nối tiếp thì chậm và có thể hết capacity giữa chừng; nếu swap logic ưu tiên host cùng rack thì còn đưa nhầm host lại production hoặc rơi vào infinite loop. Song song gây race condition: từng thao tác tìm được host thay thế, nhưng gộp lại làm service hết capacity. Handler thấy cả scope nên kiểm capacity một lần cho cả đợt.
- Framework sau đó mở rộng sang release phần mềm và nâng kernel, BIOS, OS.

## Bài học cho SWE
- Khi một thao tác chạm nhiều host cùng lúc thì kiểm capacity trên toàn scope trước khi chạy (vì lặp logic một host nối tiếp có thể hết capacity giữa chừng, còn song song gây race condition).
- Khi lên lịch maintenance thì mô tả impact và để từng service tự chọn cách xử lý (vì cùng một lần mất network, web server stateless chỉ cần rời pool còn MySQL replica có thể tụt replication quá xa).

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2011-fbar-tu-sua-loi]] · [[meta-2014-configuration-management-chef]]
