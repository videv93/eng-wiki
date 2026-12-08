---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-10-18 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2016/10/18/data-center-engineering/wedge-100-more-open-and-versatile-than-ever/"
tags: "Wedge 100, Wedge 40, FBOSS, OpenBMC, Open Compute, Top-of-rack switch, 100G, CWDM4, Optics, Provisioning, Open Rack, Serviceability"
concepts: ["quan-ly-fleet-va-migrate-code", "deploy-va-release-an-toan"]
fulltext: true
---
# Wedge 100: More open and versatile than ever (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/10/18/data-center-engineering/wedge-100-more-open-and-versatile-than-ever/)

> Theo Facebook, 2016. Thế hệ trước (Wedge 40 và FBOSS): [[meta-2015-fboss-wedge]], [[meta-2015-wedge-fboss-operations]]; test Wedge 100 trước khi lên production: [[meta-2016-wedge-100-6-pack-testing]]; BMC: [[meta-2016-openbmc]]; thế hệ sau: [[meta-2019-f16-minipack]].

## Bối cảnh
- Facebook xây data center 100G bằng phần cứng mở, disaggregated, open source qua OCP. Wedge 100 là top-of-rack switch thế hệ hai, vẫn tương thích ngược với thiết bị 40G; bài báo spec được OCP nhận và kể kinh nghiệm chạy trong production.
- Lúc bắt đầu test Wedge 100, Facebook đã vận hành Wedge 40 trong production gần hai năm, có sẵn infrastructure và tool quản lý.

## Thay đổi chính
1. **Dùng lại phần lớn linh kiện Wedge 40, chỉ sửa chỗ đau:** microserver là module COM-Express Type 6 cỡ compact (95 x 95 mm), vẫn nhận cỡ 95 x 125 mm khi cần CPU mạnh hơn.
2. **Thiết kế cho technician sửa nhanh, không cần dụng cụ:** Facebook có hàng nghìn Wedge switch mà chỉ vài data center technician. Nắp trên tháo tay, fan tray hot-plug rút bằng clip thay vì vít, mỗi fan tray có LED trạng thái.
3. **Chịu nhiệt cho optics uplink:** optics Facebook dùng có giới hạn nhiệt vỏ 55 C (chuẩn thương mại là 70 C), nên thêm một fan tray, vách ngăn gió giữa PSU và main board, và thiết kế lại mặt trước cho gió vào nhiều nhất.
4. **Cùng software stack với Wedge 40:** cùng daemon FBOSS và tool quản lý, chỉ mở rộng cho ASIC và optics 100G. FBOSS chỉ xây tập feature tối thiểu cho môi trường của Facebook (NDP, DHCP, ARP, LLDP, ECMP, ICMP, warm boot), nên code gọn, chuyển sang platform mới mà không phải viết lại hay giữ code base song song.

## Vì sao
- Có sẵn infrastructure từ Wedge 40 nên team test Wedge 100 trong production gần như ngay; theo bài, traffic production cho tín hiệu tốt nhất về việc cần sửa. Team FBOSS viết cả phần forwarding lẫn tool vận hành, nên bài học từ production quay lại quyết định software, có khi cả hardware.
- Tự sở hữu cả stack nên sửa nhanh: optics 100G nóng hơn thì đổi logic quạt trong OpenBMC; kernel panic trên microserver thì team kernel nội bộ debug.
- Cái giá: thách thức lớn nhất là vận hành Wedge 40 và Wedge 100 song song (config, provisioning, quản lý). Facebook muốn đặt Wedge 100 vào mọi chỗ đang có Wedge 40, nhưng tốc độ downlink, loại cáp, tốc độ uplink giữa cluster cũ và mới đều khác nhau, và link 100G có biên công suất quang nhỏ hơn nên cần config cẩn thận hơn 40G. Việc này buộc sửa từ physical layer tới monitoring stack, chỉnh động tham số optics CWDM4 (power class, CDR, FEC...) và làm lại nhiều workflow config, provisioning.

## Bài học cho SWE
- Khi ra platform phần cứng thế hệ mới thì mở rộng software stack hiện có với tập feature tối thiểu thay vì viết lại (vì theo Facebook, stack gọn dễ chuyển platform mà không phải giữ code base song song).
- Khi một team viết cả software lẫn tool vận hành thì đưa thiết bị mới vào traffic production sớm (vì production cho tín hiệu tốt nhất, và bài học vận hành quay lại quyết định software lẫn hardware).

## Liên quan
- [[quan-ly-fleet-va-migrate-code]] · [[deploy-va-release-an-toan]]
- [[meta-2015-fboss-wedge]] · [[meta-2016-wedge-100-6-pack-testing]] · [[meta-2016-openbmc]] · [[meta-2014-data-center-fabric]]
