---
type: "source"
company: "Meta"
year: 2022
year_note: "Bài đăng 2022-09-14 (trong URL); ca nghiên cứu là bão mùa đông Texas tháng 2/2021. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/09/14/data-center-engineering/data-centers-meta-thermal-simulation-optimization/"
tags: "Data center, Thermal simulation, Modelica, HVAC, Model predictive control, Reinforcement learning, CFD"
concepts: ["do-tin-cay-va-multi-region", "chi-phi-ha-tang"]
fulltext: true
---
# How thermal simulation helps optimize Meta's data centers (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/09/14/data-center-engineering/data-centers-meta-thermal-simulation-optimization/)

> Số liệu là theo Meta, năm 2022 (ca bão là 2/2021).

## Bối cảnh
- Tối ưu năng lượng của data center thường là thử và sai, nhưng thử trên một thành phần của data center đang chạy là rủi ro: một tính toán sai có thể gây sự kiện mất điện. Model predictive control cần model hệ thống thật chính xác.
- Model dựa trên data science rất chính xác ở dải nhiệt độ bình thường nhưng không có dữ liệu để train cho tình huống cực đoan; CFD (computational fluid dynamics) mô phỏng được điều kiện chưa thấy nhưng tốn nhiều compute và chạy lâu.

## Thay đổi chính
Meta xây **thermal simulator** (gray box model) kết hợp hai cách tiếp cận.
1. **Dựng model** từ first-principle physics bằng ngôn ngữ mô hình hoá toà nhà như Modelica: hình học, vật liệu xây dựng, HVAC, cấu hình hệ thống, hiệu suất thiết bị của từng data hall.
2. **Tái tạo logic điều khiển** của HVAC và hệ thống nước theo điều kiện trong nhà và ngoài trời, bằng control Description Language.
3. **Chạy** với time series của các biến cần hiểu (nhiệt độ, năng lượng, nước); simulator giải phương trình cân bằng nhiệt cho từng phòng hoặc từng hàng nên ra kết quả nhanh, cần ít input.
4. **Kiểm chứng** trên bão mùa đông Texas 2/2021 (nhiệt độ rớt dưới 0 độ trong 10 ngày, thấp nhất −2 °F): chỉ đưa vào bốn tham số (temperature set point, supply fan airflow, set point và server load) và để simulator chạy 15 ngày. Sai số tuyệt đối trung bình (MAE) của supply air temperature là 0,5 °F, không lệch hệ thống; lệnh economizer dao động 15–100% được dự đoán đúng. Trên 24 ngày ngẫu nhiên của 2021, MAE là 1,3 °F.

## Vì sao
- Simulator dựa vật lý mô phỏng được tình huống cực đoan mà dữ liệu chưa có, và dự đoán tác động của chiến lược ứng phó trước khi áp lên data center thật.
- Meta còn dùng nó để train reinforcement learning trong môi trường ảo và đang huấn luyện để dự đoán, tối ưu năng lượng và nước; kết hợp với ML để chọn operating point theo thời gian thực.
- Bài không nêu hạn chế của model hay chi phí xây một simulator cho mỗi data hall.

## Bài học cho SWE
- Khi cần thử thay đổi điều khiển trên hệ thống mà thử thật là rủi ro, dựng simulator dựa vật lý rồi kiểm chứng bằng một sự kiện cực đoan có thật (vì model chỉ học từ dữ liệu bình thường sẽ không bao phủ trường hợp hiếm).
- Khi ML và model vật lý cùng có điểm yếu, dùng model vật lý làm môi trường train cho ML (vì nó sinh được dữ liệu tình huống chưa từng xảy ra).

## Liên quan
- [[do-tin-cay-va-multi-region]] · [[chi-phi-ha-tang]]
- [[meta-2021-power-loss-siren]] · [[meta-2026-instant-power-loss-storm]]
