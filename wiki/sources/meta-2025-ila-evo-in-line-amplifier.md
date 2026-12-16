---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-01-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/01/10/production-engineering/ila-evo-in-line-amplifier-sites-meta/"
tags: "ILA, Fiber optic, PUE, FRP, Backbone network, AECOM, Passive cooling"
concepts: ["chi-phi-ha-tang"]
fulltext: true
---
# ILA Evo: thiết kế lại site in-line amplifier cho fiber optic (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2025/01/10/production-engineering/ila-evo-in-line-amplifier-sites-meta/)

> Số liệu là theo Meta, năm 2025 (số lịch sử của ngành lấy từ bài).

## Bối cảnh
- In-line amplifier (ILA) khuếch đại tín hiệu quang ở các site xa nhau giữa các data center, cách nhau 80–100 km (mức này giữ từ khi sợi quang và optronics cải thiện, trước đó 30–40 km). Một ILA hỏng thì cả tuyến liên tỉnh hỏng; một ILA không mở rộng được thì cả tuyến bị chặn.
- Thiết kế site gần như không đổi từ thập niên 1990: vỏ bê tông hoặc khung thép mô phỏng central office của Bell thu nhỏ, HVAC treo tường, nguồn -48V, ắc quy chì-axit, máy phát diesel, bê tông móng, vận chuyển bằng xe chuyên dụng và cần cẩu nặng.

## Thay đổi chính
Với tư vấn AECOM, Meta chia bài toán thành các nhóm thiết kế và đặt yêu cầu mới:
1. **Tốc độ**: building và inside plant (ISP) phải triển khai trong ba đến bốn ngày; giảm thiết bị nặng và bê tông.
2. **Building**: panel FRP/GRP nhẹ (hai người khiêng được), flat-pack, dỡ bằng lift gate.
3. **Foundation**: ít hoặc không bê tông (dầm thép/FRP trên footing hoặc cọc vít) khi địa chất cho phép.
4. **ISP**: lắp sẵn sáu rack module trong nhà máy, vận chuyển bằng xe thường và lăn vào building rồi bắt bu-lông.
5. **Cooling**: mục tiêu PUE dưới 1,5 (ILA Bắc Mỹ thường 2,5–3,0; data center vận hành của Meta trung bình 1,09 năm 2023), bằng cooling passive/liquid, nâng set point từ khoảng 22°C lên trên 35°C vì site không có người, chuyển rectifier và ắc quy ra tủ ngoài trời.
6. **Ballistics** cân nhắc linh hoạt (hàng rào thay vì tường).

## Vì sao
- Theo bài, cooling hiệu quả hơn kết hợp set point cao là cơ hội lớn nhất cho PUE, vì PUE chưa từng là metric của site viễn thông nhỏ; phần lớn thiết bị quang tuân thủ NEBS-3 chạy liên tục ở 40°C.
- Dùng vật liệu nhẹ và panel đóng gói phẳng cho phép giao bằng xe thường, tránh chi phí và thời gian vận chuyển cần cẩu nặng đến địa điểm xa.
- Cái giá và trạng thái: bài mô tả hướng nghiên cứu và yêu cầu thiết kế; không nêu kết quả đo, chi phí hay site đã triển khai.

## Bài học cho SWE
- Khi một phần hạ tầng đứng yên hàng chục năm trong lúc phần xung quanh tiến nhanh, viết lại ràng buộc lịch sử thành yêu cầu mới có số đo (ba đến bốn ngày, PUE dưới 1,5) (vì có tiêu chí thì mới so sánh được các phương án).
- Khi site không có người, đừng thiết kế theo điều kiện thoải mái cho người (vì nâng nhiệt độ vận hành là đòn bẩy lớn nhất về điện năng).

## Liên quan
- [[chi-phi-ha-tang]]
- [[meta-2017-100g-optical-connections]] · [[meta-2010-data-center-cooling]] · [[meta-2011-data-center-prineville]]
