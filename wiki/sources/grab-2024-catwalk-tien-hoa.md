---
type: "source"
company: "Grab"
year: 2024
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày. Các phase trong bài cũng không ghi năm."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://engineering.grab.com/catwalk-evolution"
tags: "Model serving, Kubernetes, CRD, Helm, Self-service"
concepts: ["nen-tang-ml", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Catwalk qua năm giai đoạn: từ 8 model một năm tới khoảng 1.400 (Grab, 2024)

**[[grab]] · 2024 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/catwalk-evolution)

> Số liệu là theo Grab, 2024.

## Bối cảnh
Trước Catwalk, mỗi team ML ở Grab tự đưa model lên: tự dựng service, nhờ team backend, hoặc nhúng logic vào service Go. Hậu quả là outage do thiếu kinh nghiệm vận hành, có service chỉ dùng 1% tài nguyên, và tranh cãi ai sở hữu phần nào.

## Các giai đoạn
1. **Quản lý hộ:** data scientist nộp model, admin deploy lên TensorFlow Serving. Admin thành bottleneck, và chỉ hỗ trợ TensorFlow. Sau một năm mới có **8 model**.
2. **Tự phục vụ:** đơn vị deploy đổi từ model thành ứng dụng, đi qua CI/CD. Có proxy điều phối, transformer đổi dữ liệu, Amphawa lấy feature. Trong một năm lên **300 model**.
3. **CRD thay Helm chart:** chart ngày càng khó đọc và dễ sửa sai, còn người dùng đẩy lên model rỗng, model không tương thích hoặc đặt quá ít replica làm service crash. Controller giờ kiểm tra spec và áp ràng buộc trước khi tạo tài nguyên.
4. **Orchestrator viết bằng code:** người dùng tự viết logic ghép nhiều model, thử nghiệm và shadow traffic trên một framework có sẵn. Mỗi thành phần có deployment riêng để scale độc lập. Load test trở thành bắt buộc cho mọi thay đổi.

Sau hai năm có 200 orchestrator phục vụ khoảng 1.400 model.

## Controller deploy ra sao
Controller kiểm tra spec, dọn các lần deploy hỏng trước đó, tạo tài nguyên mới và chờ sẵn sàng, chuyển traffic, rồi mới dọn bản cũ. Bước nào lỗi thì nó retry sau một khoảng ngắn.

## Cái giá
Bỏ Helm để viết CRD tốn nhiều công. Bài không nêu tỉ lệ dùng tài nguyên hay số outage sau khi có platform.

## Bài học cho SWE
- Khi mở tự phục vụ thì chuyển phần kiểm tra của admin thành luật trong controller (vì bỏ người duyệt mà không thay bằng gì thì lỗi quy trình lên thẳng production).
- Khi người dùng cần ghép logic riêng thì cho họ viết code trên khung chuẩn (vì cấu hình không theo kịp mọi nhu cầu).

## Liên quan
- [[nen-tang-ml]] · [[nen-tang-noi-bo-cho-service]]
- [[reddit-2021-ml-model-serving]] · [[grab-2025-catwalk-triton]] (bước tiếp theo)
