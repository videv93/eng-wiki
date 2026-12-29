---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-03-17 (trong URL); opportunistic testing chạy khoảng ba năm trước đó. Bài tóm tắt paper, lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/03/17/production-engineering/silent-errors/"
tags: "Silent data corruption, SDC, Fleetscanner, Ripple testing, Opportunistic testing, In-production testing, Fleet"
concepts: ["kiem-thu-do-tin-cay", "quan-ly-fleet-va-migrate-code", "hardware-failure-va-data-corruption"]
fulltext: true
---
# Detecting silent errors in the wild: Combining two novel approaches to quickly detect silent data corruptions at scale (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/03/17/production-engineering/silent-errors/)

> Số liệu là "theo Meta", năm 2022.

## Bối cảnh
- CPU chỉ được test vài giờ ở vendor và vài ngày ở integrator (có khi chỉ lấy mẫu). Vào fleet rồi thì SDC (do đường dữ liệu, nhiệt độ, tuổi silicon) xuất hiện mà không để lại dấu vết trong log. Mỗi lần test lại lấy thời gian của workload production.

## Thay đổi chính
- **Opportunistic testing (Fleetscanner), ngoài production:** gắn test SDC vào sự kiện bảo trì sẵn có: reboot, nâng kernel/firmware, reimage, provisioning, sửa chữa. Test chạy cỡ phút nên kỹ hơn, nhưng mỗi máy trung bình khoảng 180 ngày mới được test một lần và việc bảo trì dài thêm. Tổng hơn 68 triệu test, khoảng 4 tỉ giây máy.
- **Ripple testing, trong production:** chạy cùng workload, chèn bit pattern có kết quả biết trước theo nhịp riêng của từng service, bật/tắt theo workload. Mỗi test cỡ vài trăm ms (ngắn hơn khoảng 1.000 lần), khoảng 2,5 tỉ seed mỗi tháng; chi phí footprint được coi là không đáng kể.
- **Kết hợp:** ripple tìm được khoảng 70% lỗi chung trong 15 ngày, opportunistic cần khoảng 6 tháng cho cùng mức đó; opportunistic bắt thêm 23% riêng, ripple 7% riêng. Kết quả sớm được chia sẻ với vendor CPU.

## Vì sao
- Mỗi cách để lọt một loại lỗi: test theo đợt bỏ sót lỗi giữa hai lần test, lỗi theo mẫu dữ liệu khác hoặc khi đổi chế độ chạy; test trong production thì ngắn và có thể để lại config ảnh hưởng hiệu năng. Theo Meta, cần cả hai.

## Bài học cho SWE
- Ghép kiểm tra vào việc vận hành đã có (bảo trì, deploy) thay vì xin cửa sổ riêng.
- Đo coverage và thời gian phát hiện của từng cách trước khi chọn bỏ cách nào.

## Liên quan
- [[hardware-failure-va-data-corruption]]
- [[kiem-thu-do-tin-cay]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2021-silent-data-corruption]] · [[meta-2021-pcie-faults]]
