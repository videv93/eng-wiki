---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-12-09 (trong URL); bài tổng hợp bốn paper nghiên cứu về phần cứng. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2020/12/09/data-center-engineering/how-facebook-keeps-its-large-scale-infrastructure-hardware-up-and-running/"
tags: "Hardware failure, MachineChecker, FBAR, Cyborg, Auto-remediation, SMI, CMCI, Interrupt, Memory error, Machine learning, Root cause analysis, FP-Growth, Scuba"
concepts: ["tu-dong-hoa-van-hanh", "observability-va-monitoring", "hardware-failure-va-data-corruption"]
fulltext: true
---
# How Facebook keeps its large-scale infrastructure hardware up and running (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2020/12/09/data-center-engineering/how-facebook-keeps-its-large-scale-infrastructure-hardware-up-and-running/)

> Bài tóm bốn paper; chi tiết và số liệu nằm trong paper, bài blog gần như không nêu số.

## Bối cảnh
- Phần cứng hỏng vì linh kiện xuống cấp, flash quá endurance, ăn mòn do ẩm hay lỗi sản xuất; ở quy mô Facebook luôn có máy hỏng.

## Thay đổi chính
1. **MachineChecker** chạy định kỳ trên mỗi server, phát hiện lỗi phần cứng và kết nối, đẩy alert về hệ thống trung tâm.
2. **FBAR** (xem [[meta-2011-fbar-tu-sua-loi]]) nhận alert và chạy remediation tuỳ biến, có rate limit số server đang sửa cùng lúc để giữ capacity.
3. **Cyborg** nhận máy FBAR không sửa được: upgrade firmware, kernel, reimage; cần sửa tay thì tạo ticket.
4. **Báo lỗi memory kiểu lai** dùng cả CMCI (dừng một core) và SMI (dừng mọi core), giảm stall mà vẫn đếm đúng lỗi correctable.
5. **Một framework ML** học từ các lần sửa trước để đoán cách sửa cho ticket "undiagnosed" hoặc "misdiagnosed", đặt ngưỡng confidence theo cái giá đoán sai và xếp hành động rẻ (reboot, firmware) lên trước.
6. **Tool root cause analysis** gom trước dữ liệu bằng Scuba rồi chạy FP-Growth trên hàng triệu dòng log để tìm tương quan (reboot bất thường, tỉ lệ hỏng linh kiện), kèm bộ lọc để kết quả dễ đọc.

## Vì sao
- Stall CPU do interrupt chỉ vài trăm ms nhưng làm hỏng service nhạy latency; vài máy bị stall có thể kéo theo cả service.
- Phần cứng và phần mềm mới tới liên tục, rule remediation viết tay luôn đi sau; ML lấp khoảng trống đó. Bài không nêu tỉ lệ đoán đúng hay cái giá của các hệ thống này.

## Bài học cho SWE
- Khi tự động sửa máy hỏng ở quy mô lớn, đặt rate limit số máy đang sửa và chia tầng (tự sửa nhẹ, sửa sâu, rồi mới tới người), vì remediation chạy đồng loạt cũng làm mất capacity như chính lỗi.

## Liên quan
- [[hardware-failure-va-data-corruption]]
- [[tu-dong-hoa-van-hanh]] · [[observability-va-monitoring]]
- [[meta-2011-fbar-tu-sua-loi]] · [[meta-2020-workload-placement-fault-tolerance]] · [[meta-2021-silent-data-corruption]]
