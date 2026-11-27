---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-03-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2016/03/09/data-center-engineering/opening-designs-for-6-pack-and-wedge-100/"
tags: "6-pack, Wedge 100, FBOSS, Open Compute, BGP, ECMP, TCAM, Trident 2, Hash polarization, Data center fabric, Network testing, 100G"
concepts: ["kiem-thu-do-tin-cay", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Opening designs for 6-pack and Wedge 100 (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/03/09/data-center-engineering/opening-designs-for-6-pack-and-wedge-100/)

> Theo Facebook, 2016. Số liệu là theo Facebook. Trước đó: [[meta-2015-fboss-wedge]], [[meta-2015-wedge-fboss-operations]]; fabric: [[meta-2014-data-center-fabric]].

## Bối cảnh
- Ở OCP Summit 2016, Facebook mở thiết kế 6-pack (switch modular 128x40G, thực chất là 12 switch Wedge 40 trong một vỏ) và Wedge 100 (ToR thế hệ hai, 32x100G, ASIC Tomahawk), kèm BOM, schematic và test plan. Lúc đó đã có hàng nghìn Wedge chạy FBOSS trong production.
- Wedge 100 phải chạy optic 55C ở môi trường 35C (khay năm quạt, không cho khí nóng quay vòng, nhiều sensor nhiệt). Cổng QSFP28 được test ở năm chế độ, từ 1x100G tới 4x10G.
- Chỗ khó là đưa 6-pack chạy FBOSS vào vai fabric switch (FSW). Một server pod là 48 ToR nối lên 4 FSW. So với ToR, yêu cầu tăng hơn một bậc: 16K route so với 1K trên Wedge; traffic tới 5,12 Tbps so với 640 Gbps, nên outage cỡ millisecond khi update software lộ rõ hơn; failure domain trên 48 rack; tới 112 BGP peering so với 4.

## Thay đổi chính
1. **Test lab fabric thử cả switch bên thứ ba lẫn switch nhà làm:** prefix injection, traffic generation, thu thống kê và dashboard. Lab kiểm BGP peering (trong chassis, xuống 48 ToR, lên spine), route policy và ECMP ở mọi tầng; rồi gây lỗi (BGP peer lên xuống, rút cáp, rút line card và fabric card, kill process FBOSS, tắt cả 6-pack), lúc đầu để kiểm đúng, sau đó lặp nhanh và kéo dài, ví dụ flap cả 16K route mỗi 60 giây. Ở 1 triệu packet/giây, tắt một interface chỉ mất 1.900 packet, tức reroute trong 2 ms. Một phần suite đã tự động; mục tiêu là tự động hết để validate software image mới nhanh hơn.
2. **Không có supervisor làm "bộ não":** mỗi line card và fabric card là một Wedge chạy cùng một bản FBOSS độc lập, nói với nhau bằng BGP; bên trong chassis cố ý giống pod của fabric.
3. **FBOSS hết TCAM:** Trident 2 không chứa nổi 16K route (8K IPv6 + 8K IPv4), lần test đầu không lên gì cả. Team chọn UFT (không chọn ALPM) để chia lại CAM/TCAM: host route vào CAM, TCAM để dành cho prefix cần longest prefix match.
4. **Route programming chậm:** nạp/gỡ 16K route mất 300 giây, CPU cao, BGP keepalive trễ làm session flap rồi bất ổn dây chuyền. Đã quá muộn trong thiết kế để thêm FPGA, nên team profile và làm lại cách lưu và tra route trong software, qua nhiều vòng còn khoảng 5 giây (đúng benchmark), hơn 90% thời gian nằm ở ASIC.
5. **Hash polarization:** 6-pack chỉ dùng nửa uplink trong ECMP group lên spine (tắt switch vendor thì lại dùng đủ). Wedge và 6-pack chạy cùng software nên cùng hàm hash; team viết hàm hash mới để mỗi tầng dùng một hàm khác, cả trong lẫn ngoài chassis.
6. **FBOSS agent tự thu ECMP group khi thấy link down,** không chờ BGP tính lại route; BGP và FIB vẫn cập nhật sau đó.

## Vì sao
- Chờ BGP thì packet mất suốt lúc agent báo BGP và BGP tính route. Nhiều link hỏng sát nhau còn xếp nhiều update trên agent, nên thời gian mất packet tăng theo số lỗi. Thu ECMP group ngay ở agent đưa packet loss xuống vài millisecond. Line card, fabric card hay cả 6-pack hỏng thì hàng xóm chỉ thấy một tập link hỏng, nên được xử lý nhanh như nhau, và Wedge cũng có luôn vì cùng software.
- Coi 6-pack là tập Wedge cho phép test từ ngày đầu bằng software Wedge có sẵn; cải tiến cho bên này tự có ở bên kia; chỉ cần làm đúng một routing protocol cho cả topology trong lẫn ngoài; monitoring nhìn được vào từng thành phần bên trong.
- Cái giá của việc chạy cùng software: hai tầng dùng cùng hàm hash nối nhau thì ECMP dùng link kém, phải viết hàm hash riêng cho từng tầng.

## Bài học cho SWE
- Khi dựng một chassis lớn từ switch nhỏ đã chạy production thì cho mỗi card chạy cùng software và cùng routing protocol với network bên ngoài (vì test được từ ngày đầu, cải tiến dùng chung, chỉ phải làm đúng một protocol).
- Khi nối nhiều tầng ECMP chạy cùng software thì dùng hàm hash khác nhau ở mỗi tầng (vì hai hàm hash giống nhau nối tiếp làm link group dùng kém, ở đây 6-pack chỉ dùng nửa uplink).
- Khi phản ứng với link failure phải chờ control plane tính lại route thì để agent ở data plane tự bỏ link khỏi ECMP group ngay (vì packet mất suốt lúc chờ BGP, và lỗi dồn dập còn xếp hàng update).

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[hot-partition-va-thundering-herd]]
- [[meta-2015-fboss-wedge]] · [[meta-2015-wedge-fboss-operations]] · [[meta-2016-open-r]]
