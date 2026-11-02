---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-07-22 (trong URL); bài đi kèm talk @Scale, tóm hành trình SDC từ 2016. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "4. Điều chỉnh"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/"
tags: "Silent data corruption, AI training reliability, Fleetscanner, Ripple, Hardware Sentinel, NaN propagation, Reductive triage, Hyper-checkpointing, Gradient clipping, MTIA"
concepts: ["kiem-thu-do-tin-cay", "nen-tang-ml", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# How Meta keeps its AI hardware reliable (2025)

**[[meta]] · 2025 · 4. Điều chỉnh · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/)

> Tiếp nối [[meta-2021-silent-data-corruption]] và [[meta-2022-silent-errors]], mở rộng sang cluster AI. Số liệu là "theo Meta", năm 2025.

## Bối cảnh
- Training lớn chạy synchronous trên hàng nghìn accelerator, một linh kiện hỏng có thể dừng cả job. Khi train Llama 3, hơn 66% lần gián đoạn do phần cứng (SRAM, HBM, processing grid, switch). Accelerator phức tạp, ít telemetry; network phức tạp dễ quy lỗi sai chỗ.
- Meta chia lỗi phần cứng làm ba loại: **static** (thiết bị bật hay không, health check đơn giản là thấy); **transient** (phụ thuộc tải, nhiệt; gài "bẫy" theo điều kiện xuất hiện, giữ trạng thái lỗi dạng "sticky" trong telemetry); **silent data corruption (SDC)**: tính sai mà không để lại dấu vết. Theo Meta, với mật độ silicon của accelerator, SDC xảy ra khoảng 1 trên 1.000 thiết bị, so với khoảng 1 trên một triệu của soft error trước đây.
- SDC phụ thuộc dữ liệu, điện áp, tần số, nhiệt độ và tuổi thiết bị (có máy chỉ lỗi sau vài tháng), nên không thể test hết; phải test định kỳ, ngẫu nhiên suốt vòng đời.

## Thay đổi chính
- **Ba cơ chế phát hiện chạy trên cả fleet:** Fleetscanner chạy micro-benchmark khi bảo trì (firmware, sửa máy), phủ fleet mỗi 45–60 ngày; Ripple chạy cạnh workload trong ms tới giây, phủ fleet trong vài ngày; Hardware Sentinel không cần test, phân tích exception của ứng dụng trong kernel để tìm core bất thường, theo Meta tốt hơn cách test 41%.
- **SDC trong training:** NaN sinh ra từ một accelerator lan qua host rồi cả cluster và dừng job; gradient bị lệch mà vẫn trong khoảng hợp lệ thì tạo "ảo giác tiến bộ" nhiều tuần. Trong inference, kết quả sai tới hàng nghìn consumer và có thể vượt qua policy privacy/integrity.
- **Chiến lược ở hạ tầng:** reductive triage (binary search bằng các lần train nhỏ trên cluster ngày càng nhỏ để tìm node lỗi, cách ly rồi chạy tiếp từ checkpoint); deterministic training (chạy model đã biết vài vòng để loại lỗi không phụ thuộc dữ liệu); hyper-checkpointing (checkpoint dày dần để khoanh node lỗi nhanh).
- **Chiến lược ở stack:** gradient clipping chặn NaN lan; algorithmic fault tolerance; shadow node chạy lặp bước train ngẫu nhiên để đối chiếu; parameter vulnerability factor (layer dễ tổn thương đặt lên phần cứng có bảo vệ); theo dõi phân phối output từng neuron cho inference, lấy mẫu vì tốn kém.
- **Factory to fleet** cho dòng chip MTIA: telemetry, debug hook và chẩn đoán từ khâu thiết kế, sản xuất tới khi chạy trong fleet.

## Vì sao
- Lỗi nhìn thấy thì dừng cluster; SDC thì để job chạy tiếp vô ích, tốn compute lâu hơn. Mỗi kỹ thuật có chi phí và mức bảo vệ khác nhau, nên phải phối hợp theo quy mô workload. Theo Meta, khả năng chống lỗi ở software và phân tích không cần test scale tốt hơn test theo từng lệnh.

## Bài học cho SWE
- Ở quy mô lớn, phần cứng tính sai là chuyện thường; cần phát hiện liên tục, không chỉ lúc nghiệm thu.
- Checkpoint dày và khả năng thu hẹp vùng lỗi bằng binary search quan trọng như chính cơ chế phát hiện.
- Đặt reliability là yêu cầu thiết kế từ chip tới ứng dụng.

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[nen-tang-ml]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2021-silent-data-corruption]] · [[meta-2022-silent-errors]]
