---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-03-14 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2019/03/14/data-center-engineering/accelerating-infrastructure/"
tags: "Zion, Kings Canyon, Mount Shasta, AI training, AI inference, Video transcoding, ASIC, OCP, OAM, Glow, Disaggregation"
concepts: ["chi-phi-ha-tang", "nen-tang-ml", "tach-compute-va-storage"]
fulltext: true
---
# Phần cứng chuyên dụng cho AI training, inference và video transcoding (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/03/14/data-center-engineering/accelerating-infrastructure/)

> Theo Facebook, 2019. Số liệu là theo bài. Bài đi kèm: [[meta-2019-accelerator-modules]].

## Bối cảnh
- Facebook phục vụ hơn 2,7 tỉ người mỗi tháng (2019). Theo bài, transistor scaling đã chậm lại nên CPU đa dụng không đủ cho các workload tăng nhanh: AI training, AI inference và video transcoding. Facebook làm hardware co-design với đối tác.
- AI: hơn 200 nghìn tỉ prediction và 6 tỉ lượt dịch mỗi ngày; pipeline quản lý bằng FBLearner. Video: số broadcast Live trung bình tăng gấp đôi mỗi năm từ 2016; Facebook Watch có hơn 400 triệu người xem mỗi tháng.

## Thay đổi chính
1. **Zion (training):** nền tảng cho CNN, LSTM, SparseNN, gồm server 8 socket, nền tảng 8 accelerator và module OAM. Zion tách thành phần nặng memory, compute và network để scale độc lập: CPU với DDR lớn giữ embedding table của SparseNN, accelerator gắn từng socket cho phần nặng bandwidth và compute. Hai fabric riêng nối CPU với nhau và accelerator với nhau; model được chia sao cho dữ liệu truy cập nhiều nằm trên accelerator.
2. **Kings Canyon (inference):** ASIC trên module M.2 (INT8 cho performance, FP16 cho độ chính xác cao), kết hợp Glacier Point v2 carrier card, server Twin Lakes và chassis Yosemite v2; dùng lại block đã công bố ở OCP để giảm thời gian và rủi ro. Model quá lớn thì partition qua hai node bằng multi-host NIC, sắp embedding table theo mức truy cập. Compiler Glow nhận graph từ PyTorch 1.0 và sinh code cho accelerator, để hạ tầng không phụ thuộc vendor.
3. **Mount Shasta (transcoding):** ASIC làm decode, scale, encode và đo chất lượng bằng silicon riêng cho từng bước; Facebook mong ASIC encode ít nhất 2 luồng 4K 60 fps song song trong 10 W, hỗ trợ từ H.264 đến AV1. Cũng dùng M.2 và Glacier Point v2 để gắn nhiều chip trên một server.

## Vì sao
- Với transcoding, codec chuẩn hoá và ít đổi nên tính thiếu linh hoạt của silicon không phải điểm yếu lớn (theo bài).
- Thiết kế vendor-agnostic với OAM và Glow cho nhiều nhà cung cấp (AMD, Habana, Intel, NVIDIA cho training; Esperanto, Marvell, Qualcomm cho inference; Broadcom, Verisilicon cho transcoding) cạnh tranh trên cùng thông số.
- Bài không nêu throughput, chi phí hay số node dùng; Facebook nói mới ở giai đoạn hoàn tất tích hợp phần mềm và sẽ công bố thiết kế qua OCP.

## Bài học cho SWE
- Khi workload tăng nhanh và đã ổn định về thuật toán (như codec video) thì cân nhắc ASIC (vì CPU đa dụng không còn đủ hiệu quả về điện năng).
- Khi dùng nhiều nhà cung cấp accelerator thì chuẩn hoá form factor và compiler trung gian (vì phần mềm phía trên không bị khoá vào một vendor).

## Liên quan
- [[chi-phi-ha-tang]] · [[nen-tang-ml]] · [[tach-compute-va-storage]]
- [[meta-2019-accelerator-modules]] · [[meta-2016-fblearner-flow]]
