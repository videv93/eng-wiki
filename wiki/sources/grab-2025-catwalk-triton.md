---
type: "source"
company: "Grab"
year: 2025
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.grab.com/modernising-grab-model-serving-platform"
tags: "Triton, ONNX, Model serving, Backward compatibility"
concepts: ["nen-tang-ml", "migration-khong-downtime", "chi-phi-ha-tang"]
fulltext: true
---
# Đổi inference engine cho hơn nửa số deployment trong 10 ngày, phần lớn người dùng không biết (Grab, 2025)

**[[grab]] · 2025 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/modernising-grab-model-serving-platform)

> Số liệu là theo Grab, 2025.

## Bối cảnh
Catwalk lần lượt nhận ONNX, PyTorch, TensorFlow rồi vLLM. Mỗi engine là một thứ phải bảo trì, và server ONNX tự dựng đã cũ: latency tăng, throughput giảm, model lớn chạy không còn đáng tiền.

## Vì sao chọn Triton
Triton chạy được nhiều framework sau một API chung và được upstream cập nhật. Khi benchmark một model transformer, nó chịu ít nhất gấp 5 lần traffic mà latency vẫn tốt. Profiling còn cho một mẹo rẻ: đặt số thread intra-op bằng số core vật lý thường đã nhanh lên rõ.

## Migrate mà không nhờ người dùng
Ở Grab, migration diễn ra quá thường xuyên nên nhanh hơn cũng chưa đủ để team khác tự chuyển. Platform làm thay, với **Triton manager** đóng vai server cũ:
1. **Server manager** tải model, kiểm tra file, sinh cấu hình rồi khởi động Triton và theo dõi health. Nó nhận đúng tham số dòng lệnh của server ONNX cũ.
2. **Proxy** dịch request theo API cũ sang Triton, nên client không sửa code.

Hơn 50% deployment online đã chuyển trong 10 ngày.

## Kết quả
- Vài model transformer lớn: p90 từ 120 ms xuống 20 ms, trung bình vẫn 4 ms.
- 11 service đã chuyển: chi phí trung bình giảm khoảng 20% khi so 14 ngày trước và sau.

## Cái giá
Để tương thích, bản đầu chỉ bật một phần khả năng của Triton. Model lớn vẫn có tail latency cao khi traffic tăng vọt; batching để xử lý việc này còn đang làm.

## Bài học cho SWE
- Khi thay một engine dùng chung thì giữ nguyên API và cả dòng lệnh cũ (vì người dùng không có động lực tự migrate).
- Khi báo cáo tiết kiệm thì so cùng một nhóm service trước và sau (vì các service chuyển vào những ngày khác nhau).

## Liên quan
- [[nen-tang-ml]] · [[migration-khong-downtime]] · [[chi-phi-ha-tang]]
- [[grab-2024-catwalk-tien-hoa]] (các giai đoạn trước)
