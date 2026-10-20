---
type: "source"
company: "Spotify"
year: 2022
year_note: "Ngày 16/6/2022 (trang hiện 'Jun 16', năm và tháng theo URL /2022/06/). Hệ được nâng cấp từ Q1 đến Q4 2020."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.atspotify.com/2022/06/how-we-built-infrastructure-to-run-user-forecasts-at-spotify/"
tags: "Forecasting, time series, hyperparameter tuning, cross-validation, Dataflow, Apache Beam, BigQuery, Kubernetes, cold start, proxy market, quality control, core logic vs peripheral logic"
concepts: ["nen-tang-ml", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Infrastructure to Run User Forecasts

**[[spotify]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.atspotify.com/2022/06/how-we-built-infrastructure-to-run-user-forecasts-at-spotify/)

## Bối cảnh
- Dự báo số người dùng theo thị trường là một chỉ số sức khoẻ kinh doanh được dùng nhiều nhất ở Spotify; khi mở rộng ra hơn 180 nước, hạ tầng dự báo phải theo kịp. Từ Q1 2020 họ làm lại để có dự báo cấp thị trường tự động hằng tuần và theo yêu cầu.

## Thay đổi chính
- **Sau bước QA dữ liệu đầu vào, ba nhánh:**
  - *Thị trường trưởng thành:* đủ lịch sử để chạy model chuỗi thời gian; trước đó loại các biến động một lần để model không kéo chúng vào tương lai.
  - *Thị trường mới:* ít dữ liệu (cold start); model tự làm tìm thị trường "tương tự" bằng clustering trên dữ liệu ngoài (kinh tế vĩ mô, âm nhạc) rồi học đường tăng trưởng của chúng.
  - *Model tuỳ chỉnh:* thị trường cần người can thiệp, ví dụ phụ thuộc mạnh vào chiến dịch.
- **Nhánh trưởng thành là phần nặng về kỹ thuật**, gồm các bước: tạo không gian siêu tham số (lưu BigQuery) → gán nhãn train/test/validation → tune song song theo thị trường × lát cắt cross-validation × tổ hợp tham số → chọn top model theo sai số có trọng số rồi kiểm trên holdout → chạy model tốt nhất → QC và công cụ cho người kinh doanh nhập thông tin tương lai (chiến dịch sắp chạy) → xuất biểu đồ và tóm tắt tự động cho toàn công ty.
- **Công cụ:** Dataflow (Beam) cho việc cần song song lớn; việc nhỏ là job Python đóng container chạy trên Kubernetes. Grid search sau đó được gói thành thư viện nội bộ. Tune nặng chạy cuối tuần; đến Q4 2020 phần tune vốn mất vài tháng trên một máy còn vài giờ.

## Vì sao
- Theo Spotify, kiểm soát chất lượng chặt làm chậm phát triển, nên họ chia: **logic lõi** (cài đặt model) đóng gói thành thư viện có unit test, review chặt, tài liệu theo từng bản; **logic ngoại vi** (biểu đồ, email, thử model) được làm thoải mái hơn. Song song hoá có chi phí riêng, nên ưu tiên chọn model hợp và thu hẹp không gian tham số trước khi scale.

## Bài học cho SWE
- Tách lõi phải đúng khỏi phần mở rộng hay đổi, và đặt mức kiểm soát khác nhau cho hai phần.
- Hệ dự báo dùng cho quyết định kinh doanh cần cửa cho người đưa thông tin mà dữ liệu quá khứ không có.

## Liên quan
- [[spotify-2022-doi-data-orchestration]] · [[spotify-2022-experimentation-search]]
- [[nen-tang-ml]] · [[pipeline-du-lieu-va-analytics]]
