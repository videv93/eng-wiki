---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-09-10 (trong URL); pilot bắt đầu 2021 theo bài. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2024/09/10/data-center-engineering/simulator-based-reinforcement-learning-for-data-center-cooling-optimization/"
tags: "Reinforcement learning, Data center cooling, Physics-based simulator, Airflow setpoint, BMS, Energy, Water, Offline RL"
concepts: ["chi-phi-ha-tang", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Reinforcement learning dựa trên simulator để tối ưu cooling data center (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/09/10/data-center-engineering/simulator-based-reinforcement-learning-for-data-center-cooling-optimization/)

> Theo Meta, 2024. Số liệu là trung bình của pilot ở một region từ 2021.

## Bối cảnh
Ngoài IT load, cooling là mức tiêu thụ năng lượng và nước chính của data center. Data center Meta dùng penthouse hai tầng lấy 100% không khí ngoài, qua filter và buồng evaporative cooling/humidification rồi fan wall đẩy xuống sàn server; mục tiêu giữ 65–85°F (18–30°C) và độ ẩm 13–80%. Building management system (BMS) chạy ba control loop (nhiệt độ, độ ẩm, airflow); setpoint airflow tính từ IT load, nhiệt độ cold aisle và chênh áp cold/hot aisle. Công thức đơn giản nhưng khó mô hình chính xác vì các giá trị ở các vị trí ràng buộc lẫn nhau (2024).

## Thay đổi chính
Từ 2021 Meta dùng reinforcement learning (RL) để chọn setpoint airflow, trong đó state là các biến sensor (không khí ngoài, supply, cold/hot aisle, IT load), action là setpoint, reward theo năng lượng và nước. Điểm khác các nghiên cứu trước là RL chạy offline trên simulator:
1. Simulator là mô hình vật lý (phương trình vi phân) của building energy use, đầu vào là weather, IT load, lịch setpoint cùng tham số công trình (hình học, vật liệu, HVAC, cấu hình, hiệu suất, chiến lược điều khiển).
2. Agent bắt đầu từ quan sát lịch sử, thử action, simulator dự đoán state và reward kế tiếp.
3. Ràng buộc giữ điều kiện trong spec: tăng nhiệt cold aisle dưới ngưỡng, hoặc áp suất dương từ cold sang hot aisle để giảm nhiệt thừa do air tuần hoàn.
4. Pilot cho RL điều khiển trực tiếp setpoint airflow ở một region.

## Vì sao
Áp policy RL online có nguy cơ vi phạm yêu cầu dịch vụ và thậm chí không an toàn nhiệt. Simulator vật lý còn cho phép train với mọi kịch bản, không chỉ những gì có trong dữ liệu lịch sử, nên tin cậy hơn khi có sự kiện ngoại lệ và triển khai nhanh ở data center mới.

## Kết quả
Trung bình ở region pilot: năng lượng supply fan giảm 20% và nước giảm 4% qua nhiều điều kiện thời tiết; nhiệt độ không vượt spec. Meta đang mở rộng sang data center hiện có và áp vào thiết kế data center tối ưu cho AI.

## Cái giá
Cần dựng và duy trì simulator vật lý. Bài không nêu chi phí đó hay độ sai lệch simulator so với thực tế.

## Bài học cho SWE
- Khi hành động điều khiển có thể làm hỏng hệ thống thật thì huấn luyện RL offline trên simulator và đặt guardrail cứng (vì không phải thử trực tiếp trên hạ tầng sống).
- Khi dữ liệu lịch sử không phủ hết tình huống thì sinh kịch bản từ mô hình vật lý (vì policy cần xử lý được cả các ngoại lệ chưa từng gặp).

## Liên quan
- [[chi-phi-ha-tang]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2022-thermal-simulation-data-centers]] · [[meta-2010-data-center-cooling]]
