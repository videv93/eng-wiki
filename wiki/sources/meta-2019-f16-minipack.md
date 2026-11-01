---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-03-14 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2019/03/14/data-center-engineering/f16-minipack/"
tags: "F16, HGRID, Minipack, Data center network, Fabric, 100G optics, FBOSS, Power budget"
concepts: ["chi-phi-ha-tang", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Reinventing Facebook's data center network (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/03/14/data-center-engineering/f16-minipack/)

> Số liệu là "theo Facebook", năm 2019. Bài nối tiếp [[meta-2014-data-center-fabric]].

## Bối cảnh
- Từ fabric 2014 (1,35 tỉ user) lên hơn 2,6 tỉ user và 15 region. Mỗi rack cần khoảng 1,6 Tbps; region thiết kế cho tối đa ba tòa nhà nay cần lên sáu. Hai ràng buộc cứng: điện của region là cố định (nhiều nơi hơn 100 MW), và optics 400G chưa có đủ số lượng, rủi ro cao.

## Thay đổi chính
- **Phương án bị loại:** thêm plane với switch nhiều chip cũ (Backpack: 12 ASIC mỗi switch, 48 ASIC mỗi pod) thì tốn điện quá; lên 400G thì vài năm sau lại phải đuổi theo 800G/1,6T.
- **F16:** cùng ASIC Tomahawk 3 nhưng dùng dạng 128 cổng 100G thay vì 32 cổng 400G: mỗi rack nối 16 plane độc lập thay vì 4. Vẫn đạt gấp 4 capacity, dùng optics 100G CWDM4 đã có và TOR cũ, số chip fabric giảm 3 lần (48 xuống 16 switch mỗi pod).
- **Phẳng hơn:** trước có 9 tầng ASIC, giữa hai rack 6–12 hop (đa số là 12), giữa hai tòa tới 24 hop. Với F16 luôn 6 hop trong fabric và 8 hop giữa tòa.
- **HGRID:** tầng gom giữa các tòa (kế thừa Fabric Aggregator) scale lên sáu tòa; bỏ edge pod, spine nối thẳng HGRID.
- **Minipack:** switch 128×100G một ASIC, nửa điện và nửa chỗ so với Backpack, nhưng có module cổng thay được (40G đến 400G) để dùng cho nhiều vai trò và nâng tốc độ dần. Có nguồn thứ hai do Arista cùng thiết kế.
- **FBOSS một image cho mọi đời phần cứng:** thêm lớp abstraction, test tự động ở mức ASIC và test trên từng diff; Minipack đã chạy traffic production trước khi xong giai đoạn kiểm định thiết kế.

## Vì sao
- Ràng buộc là điện và nguồn cung optics, nên chọn nhiều plane tốc độ vừa với công nghệ chín thay vì đuổi theo link nhanh nhất.

## Bài học cho SWE
- Khi tài nguyên cứng (điện, linh kiện) là trần, kiến trúc phải tối ưu cho trần đó chứ không cho tốc độ đỉnh.
- Nhiều đời phần cứng vẫn giữ được một image phần mềm nếu có lớp abstraction và test tự động cho từng tổ hợp.

## Liên quan
- [[chi-phi-ha-tang]] · [[do-tin-cay-va-multi-region]]
- [[meta-2014-data-center-fabric]] · [[meta-2016-netnorad]]
