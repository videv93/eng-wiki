---
type: "source"
company: "Netflix"
year: 2013
year_note: "Đăng 5/11/2013 theo dòng 'Originally published' cuối bài; tải bản Wayback 2026. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://netflixtechblog.com/scryer-netflixs-predictive-auto-scaling-engine-a3f8fc922270"
tags: "predictive autoscaling, reactive autoscaling, Amazon Auto Scaling, retry storm, scheduled scaling, instance startup time, hybrid"
concepts: ["load-test-va-capacity", "hot-partition-va-thundering-herd", "chi-phi-ha-tang"]
fulltext: true
---
# Scryer: Netflix's Predictive Auto Scaling Engine

**[[netflix]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://netflixtechblog.com/scryer-netflixs-predictive-auto-scaling-engine-a3f8fc922270)

> Bài giới thiệu ngắn (phần đầu của series hẹn trước); không có chi tiết thuật toán.

## Bối cảnh
- Netflix dùng **Amazon Auto Scaling (AAS)**: tăng giảm số instance theo metric hiện tại (thường là load average). Theo Netflix, AAS hiệu quả cho availability và chi phí, nhưng phản ứng sau khi tải đã đổi.
- Ba trường hợp AAS không xử lý tốt (2013):
  - **Tải tăng nhanh:** instance mất **10 đến 45 phút** mới khởi động xong; trong lúc đó máy đang chạy bị quá tải.
  - **Sau incident:** traffic tụt đột ngột kích hoạt scale-down, rồi khi incident hết thì **retry storm** ập vào một cluster đã bị thu nhỏ.
  - **Mẫu tải thay đổi trong ngày:** có lúc tải tăng nhanh khi cluster chỉ ở 20% kích thước tối đa, có lúc tăng chậm ở 80%, khó chỉnh một policy cho cả hai.
- Scale-up hung hãn thì dao động lên xuống; chạy dư máy thường trực thì tốn tiền.

## Thay đổi chính
- **Scryer dự đoán nhu cầu trước khi cần** dựa trên mẫu traffic lặp lại theo giờ trong ngày và theo ngày trong tuần, rồi gọi API AWS để đặt lịch thay đổi số instance theo bậc khớp đường dự đoán.
- **Hybrid dự đoán + phản ứng:** Scryer lo phần đoán được, AAS giữ vai lưới an toàn cho đột biến ngoài dự đoán.
- Theo Netflix, sau vài tháng production: hiệu năng cluster tốt hơn, availability tốt hơn, chi phí EC2 giảm.

## Vì sao
- Traffic streaming có chu kỳ rõ; latency khởi động instance dài làm mô hình phản ứng luôn chậm một nhịp.

## Bài học cho SWE
- Autoscale theo metric hiện tại chỉ đúng khi thời gian thêm capacity ngắn hơn thời gian tải tăng. Khi khởi động mất hàng chục phút, phải dự đoán hoặc giữ đệm.
- Scale-down theo traffic tụt trong incident là cái bẫy: cluster nhỏ đi đúng lúc sắp hứng retry dồn lại.
- Dự đoán không thay phản ứng; hai cơ chế bổ sung cho nhau.

## Liên quan
- [[load-test-va-capacity]] · [[hot-partition-va-thundering-herd]] · [[chi-phi-ha-tang]]
- Autoscale theo việc đang chờ cho LLM, cùng lý do cold start dài: [[ha-tang-llm-inference]]
