---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-05-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2018/05/21/networking-traffic/scaling-the-facebook-backbone-through-zero-touch-provisioning/"
tags: "Vending Machine, Zero Touch Provisioning, ZTP, DHCP, Backbone network, MOP, Workflow, Network automation, Python agent"
concepts: ["tu-dong-hoa-van-hanh"]
fulltext: true
---
# Scaling the Facebook backbone through Zero Touch Provisioning (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2018/05/21/networking-traffic/scaling-the-facebook-backbone-through-zero-touch-provisioning/)

> Theo Facebook, năm 2018. Bài không có số liệu về tốc độ build hay tỉ lệ lỗi.

## Bối cảnh
- Backbone của Facebook gồm network quang metro và long-haul, hai IP backbone song song và các POP trên nhiều châu lục. Thiết bị khác nhau theo vùng, nên cách tự động hoá của data center (vốn đồng nhất) không áp thẳng được.
- Nhiều năm, việc build thiết bị đi theo tài liệu MOP (method of procedure) ngày càng dài, và tuyển thêm người để làm theo; tool chỉ là vài dòng trong MOP. Đẩy tốc độ build lên thì lỗi và ảnh hưởng tới service tăng theo.
- Lần thử đầu dùng lại hệ provisioning qua console/serial từ thời build server và top-of-rack switch. Console chậm và khó đoán, càng mong manh với backbone trải khắp thế giới; mọi role và platform lại dồn vào một code path toàn if/else, khó debug và khó mở rộng.

## Thay đổi chính
Facebook viết **Vending Machine**: đầu vào là role, location và platform, đầu ra là thiết bị đã sẵn sàng nhận traffic production.
1. **DHCP/ZTP** khởi động thiết bị qua Ethernet management, dùng lại hạ tầng DHCP auto-provisioning của server, thay cho console.
2. **ZTP** tải về một Python agent của Facebook thay vì chỉ nạp config.
3. **Agent** lấy gói lệnh theo platform, role, location (hoặc từng thiết bị), tải config, firmware, patch hay package như Open/R, rồi load config, nâng cấp, reboot.
4. **Agent** gửi log qua REST về server, báo hoàn thành rồi tự dừng.
5. **Các bước còn lại** của MOP (cấp địa chỉ, sinh config, đẩy iBGP/MPLS mesh, health check, drain/undrain, cập nhật inventory) thành *step* độc lập, ghép thành *workflow* có bước chạy song song.

## Vì sao
- Agent là code của chính Facebook nên mở rộng được và tự xử lý được lỗi trong software của vendor lẫn workflow của mình.
- Step là chương trình nhỏ viết bằng ngôn ngữ bất kỳ, theo một hợp đồng: đọc JSON từ STDIN, ghi log ra STDERR, trả exit code (0 là thành công). Engineer viết và deploy một step mà không cần hiểu cả hệ, không redeploy hệ, không ảnh hưởng step khác. Step lỗi được tự xếp lại vào queue để retry, che lỗi tạm thời.
- Kết quả: MOP rút còn một dòng `vm configure <device-name>`, dùng chung cho mọi role và platform.

## Bài học cho SWE
- Khi quy trình vận hành nằm trong runbook dài, tách từng bước thành chương trình nhỏ có input/output và exit code chuẩn, vì nhiều người tự động hoá song song được mà không phải đụng vào framework.
- Khi một hệ provisioning gom mọi loại thiết bị vào một code path if/else, viết lại thành step và workflow, vì độ phức tạp sẽ làm nó khó sửa đúng lúc cần nhất.

## Liên quan
- [[tu-dong-hoa-van-hanh]]
- [[meta-2016-open-r]] · [[meta-2013-windex-provisioning]] · [[meta-2021-peering-automation]]
