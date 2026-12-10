---
type: "source"
company: "Meta"
year: 2022
year_note: "Bài đăng 2022-06-14 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 78)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2022/06/14/production-engineering/federated-learning-differential-privacy/"
tags: "Federated learning, Differential privacy, On-device ML, Trusted execution environment, Privacy-enhancing technologies"
concepts: ["nen-tang-ml", "ma-hoa-dau-cuoi-va-quyen-rieng-tu"]
fulltext: true
---
# Applying federated learning to protect data on mobile devices (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/06/14/production-engineering/federated-learning-differential-privacy/)

> Số liệu là theo Meta, năm 2022. Bài ngắn, ở dạng tóm tắt nghiên cứu, không nêu số đo cụ thể.

## Bối cảnh
- Meta đang đánh giá federated learning kèm differential privacy (FL-DP) như một privacy-enhancing technology: giữ dữ liệu user trên thiết bị và thêm noise để model khó ghi nhớ dữ liệu train.
- Bài nêu bốn khó khăn khác với ML tập trung: không thấy dữ liệu nên khó cân bằng label, chuẩn hoá feature và tính metric; release trên mobile chậm hơn back end; train chậm hơn vì federate xuống thiết bị; log hệ thống phải ẩn danh.

## Thay đổi chính
1. **Thiết bị** học cục bộ; dữ liệu chỉ có trên thiết bị (device-side-only) không rời máy.
2. **Cập nhật cục bộ** chỉ được áp vào global model sau khi thêm noise theo differential privacy; bài gọi đây là chiến lược tốt nhất đã biết để model không ghi nhớ training data, kể cả trước reconstruction attack.
3. **Kiến trúc** kết hợp thiết bị mobile, trusted execution environment và back-end server thông thường, cho phép train bằng cả dữ liệu server-side lẫn device-side-only để ra inference.
4. Kiểm chứng bằng thư viện FL nội bộ tương thích các app của Meta (Facebook, Instagram), có tiềm năng scale train tới hàng triệu thiết bị và inference tới hàng tỉ thiết bị. So với model train trên server, chất lượng giảm tối thiểu và vẫn trong giới hạn compute, storage, pin của thiết bị.

## Vì sao
- Bài chọn tập trung vào kiến trúc tổng thể và tích hợp, vì nghiên cứu đã nhiều về train hiệu quả nhưng ít chú ý các thành phần hạ tầng phụ cho tuning nhanh và deploy inference ở scale; mục tiêu là tăng developer efficiency.
- Cái giá nêu thẳng: tốc độ phát triển model còn chậm hơn môi trường tập trung vài bậc độ lớn, là rào cản lớn nhất để scale federated ML cấp production.
- Bài không nêu chi tiết thành phần trusted execution environment hay mức noise.

## Bài học cho SWE
- Khi cần train trên dữ liệu không được rời thiết bị, đầu tư vào hạ tầng tuning và deploy chứ không chỉ thuật toán train (vì theo bài, chính phần này quyết định tốc độ iterate).
- Khi release mobile chậm hơn back end, thiết kế để dữ liệu server-side và device-side-only cùng tham gia một model (vì thay đổi phía thiết bị tốn chu kỳ release dài).

## Liên quan
- [[nen-tang-ml]] · [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[meta-2022-ml-data-ingestion]] · [[meta-2024-ml-prediction-robustness]]
