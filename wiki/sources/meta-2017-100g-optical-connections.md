---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-03-08 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2017/03/08/data-center-engineering/designing-100g-optical-connections/"
tags: "100G, Optical transceiver, Single-mode fiber, Multi-mode fiber, CWDM4, CWDM4-OCP, MSA, Open Compute Project, Data center fabric, Patch panel, Silicon photonics, Supply chain"
concepts: ["chi-phi-ha-tang", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Designing 100G optical connections (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2017/03/08/data-center-engineering/designing-100g-optical-connections/)

> Theo Facebook, 2017. Fabric mà các link này nối: [[meta-2014-data-center-fabric]]; switch 100G cùng thời: [[meta-2016-wedge-100-6-pack-testing]].

## Bối cảnh
- Facebook nâng data center lên 100 Gb/s. Switch trong fabric nối bằng fiber qua patch panel, mỗi đầu link có optical transceiver đổi tín hiệu điện sang quang.
- Ở 10 và 40 Gb/s, multi-mode fiber (OM3) phủ được phần lớn khoảng cách. Tốc độ tăng thì dispersion rút ngắn tầm: muốn 100 m ở 100G với transceiver chuẩn phải đi lại dây OM4, và vẫn không dư cho link dài hơn hay tốc độ trên 100G. Đi lại hàng chục nghìn km fiber rất tốn thời gian và tiền.

## Thay đổi chính
1. **Chọn single-mode fiber theo tổng chi phí link.** Model tính fiber, patch panel và transceiver cho ba phương án (parallel multi-mode, parallel single-mode, duplex single-mode): phần tiết kiệm fiber và patch panel có thể bù dư transceiver single-mode đắt hơn.
2. **Nới spec telecom theo data center.** Từ 100G-CWDM4 MSA (2014, lưới bước sóng 20 nm, nhiều công nghệ không cần cooler), Facebook giảm tầm từ 2 km xuống 500 m (link loss 3,5 dB thay vì 5 dB) và thu hẹp dải nhiệt vỏ từ 0–70 °C còn 15–55 °C, vì nhiệt độ khí vào switch được kiểm soát chặt. Bản CWDM4-OCP vẫn tương thích MSA chuẩn dưới 500 m.
3. **Không đặt cược vào một công nghệ:** xét cả EML lẫn DML kéo lên 25 Gb/s mỗi lane (lưới CWDM cho DML chạy không cần thermoelectric cooler, giảm power); dải nhiệt hẹp giúp silicon photonics cạnh tranh.
4. **Test ở mức module, thiết bị và hệ thống** trong môi trường data center, ép nhiệt để failure mode lộ sớm.

## Vì sao
- Single-mode fiber loại bỏ modal dispersion nên một lần đi dây dùng qua nhiều thế hệ tốc độ. Điểm yếu cũ chỉ là power và giá transceiver; spec nới nhắm vào đúng hai điểm đó.
- Ép nhiệt lọc ra lỗi từ EEPROM ghi sai tới lỗi laser trước khi có live traffic, nên dự án giữ đúng lịch.
- Transceiver thường ramp chậm, còn data center đi từ động thổ tới live traffic khoảng hai năm. Để ramp kịp, Facebook trộn supplier lớn với supplier mới tự động hoá cao, chia sẻ demand forecast, nới spec để yield cao từ đầu.
- Cái giá: transceiver single-mode trước nay tốn power hơn và đắt hơn nhiều; lúc quyết định chưa có transceiver CWDM4 nào trong production. Bài không nêu số tiền tiết kiệm.

## Bài học cho SWE
- Khi so phương án hạ tầng thì tính chi phí cả link và cả vòng đời, không chỉ giá linh kiện đắt nhất (vì tiết kiệm fiber và patch panel bù được transceiver đắt hơn).
- Khi deploy sản phẩm còn sớm trong production thì ép nhiệt ở mức hệ thống trước khi có live traffic (vì cách đó lọc được lỗi mà vẫn đúng lịch).

## Liên quan
- [[chi-phi-ha-tang]] · [[kiem-thu-do-tin-cay]]
- [[meta-2014-data-center-fabric]] · [[meta-2016-wedge-100-6-pack-testing]] · [[meta-2011-open-compute-server]] · [[meta-2018-fabric-aggregator]]
