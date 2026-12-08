---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-03-14 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2019/03/14/data-center-engineering/accelerator-modules/"
tags: "OAM, OCP Accelerator Module, Form factor, PCIe CEM, Interconnect topology, Hybrid cube mesh, TDP, Universal baseboard"
concepts: ["chi-phi-ha-tang", "nen-tang-ml"]
fulltext: true
---
# OAM: form factor chung cho accelerator module (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/03/14/data-center-engineering/accelerator-modules/)

> Theo Facebook, 2019. Bài đi kèm: [[meta-2019-application-specific-hardware]].

## Bối cảnh
- Accelerator là add-in card hình dạng và thermal khác nhau, nên mỗi hệ thống thiết kế riêng cho vài loại.
- Dùng PCIe CEM cho AI cần nhiều card nối nhau bằng link bandwidth cao thì phải thêm connector và cáp: giảm độ bền và khả năng bảo trì, hạn chế topology, cản airflow nên khó cooling.

## Thay đổi chính
Facebook cùng cộng đồng OCP phát triển OCP Accelerator Module (OAM), module mezzanine:
1. Nguồn vào 12 V hoặc 48 V; TDP tới 350 W (12 V) và 700 W (48 V).
2. Tới tám link x16 mỗi module tới tám module trên một baseboard.
3. Spec có nhiều topology interconnect (hybrid cube mesh, fully connected) vì mỗi neural network hợp một topology.

Spec được đóng góp cho OCP.

## Vì sao
- Form factor chung hạ rào cản cho vendor silicon (theo bài). Bài không nêu hiệu năng hay chi phí.

## Bài học cho SWE
- Khi nhiều loại accelerator phải nối nhau thì chuẩn hoá form factor và interconnect trên baseboard (vì cáp nối card giảm độ bền, cản airflow và hạn chế topology).

## Liên quan
- [[chi-phi-ha-tang]] · [[nen-tang-ml]]
- [[meta-2019-application-specific-hardware]]
