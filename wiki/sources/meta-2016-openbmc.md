---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-03-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2016/03/09/data-center-engineering/openbmc-one-board-management-software-for-all-hardware-at-facebook/"
tags: "OpenBMC, BMC, Lightning, NVMe, Open Compute, Wedge, 6-pack, IPMB, I2C, Ethernet over USB, Hardware management"
concepts: ["nen-tang-noi-bo-cho-service", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# OpenBMC: One board management software for all hardware at Facebook (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/03/09/data-center-engineering/openbmc-one-board-management-software-for-all-hardware-at-facebook/)

> Theo Facebook, 2016.

## Bối cảnh
- OpenBMC ra mắt năm 2015, chạy trước trên switch Wedge, rồi 6-pack, rồi server multi-node 1S. Bài 2016 thêm storage Lightning (NVMe, tối đa 60 SSD), phủ nốt mọi loại hardware. NVMe chưa có chuẩn enclosure management như SES, nên Lightning cần controller lo cả chassis lẫn enclosure.

## Thay đổi chính
1. **BMC của mỗi tray không có NIC sideband:** host vào qua Ethernet over USB (kênh chính); host BMC vào qua I2C làm kênh IPMB, dùng được cả khi CPU host tắt; PCIe x1 sẽ dùng cho MCTP.
2. **Code chung được dùng lại:** `fruid-util`, `sensor-util`, `gpio-util` lấy từ `meta-openbmc/common/`; viết thêm `fscd` (điều khiển quạt), `log-util` (gom log lỗi của SSD, sensor, PCIe switch), `flash-util` (đọc trạng thái SSD qua NVMe-MI, cập nhật firmware PCIe switch). Tất cả còn đang phát triển.

## Vì sao
- Tool độc quyền của từng nhà sản xuất làm provisioning khó và hạn chế cấu hình hardware linh hoạt. Một BMC software chung làm tool và log lỗi đồng nhất, mở đường cải thiện hardware management và fault analysis.
- Cái giá bài nêu ở phương án bị bỏ: thêm NIC thì Lightning phải quản lý như hệ riêng, mọi tool bảo mật và provisioning chạy trên CPU yếu của BMC.

## Bài học cho SWE
- Khi mỗi loại hardware mang tool quản lý riêng thì chuẩn hoá một BMC software cho cả fleet (vì tool độc quyền làm provisioning khó, cấu hình kém linh hoạt).
- Khi đưa software sang platform mới thì gom utility vào thư mục chung (vì nhờ đó thêm platform dễ).

## Liên quan
- [[nen-tang-noi-bo-cho-service]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2015-fboss-wedge]] · [[meta-2011-open-compute-server]] · [[meta-2020-hardware-remediation]]
