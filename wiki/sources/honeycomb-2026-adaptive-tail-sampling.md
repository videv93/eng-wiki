---
type: "source"
company: "Honeycomb"
year: 2026
year_note: "Năm 2026 theo danh sách nguồn."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.honeycomb.io/blog/how-adaptive-tail-sampling-works"
tags: "OpenTelemetry Collector, Tail sampling, TraceState, Refinery"
concepts: ["tracing-phan-tan", "chi-phi-ha-tang"]
fulltext: true
---
# Tail sampling mà vẫn đếm đúng: mỗi trace giữ lại mang theo xác suất của nó (Honeycomb, 2026)

**[[honeycomb]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.honeycomb.io/blog/how-adaptive-tail-sampling-works)

> Số liệu là theo Honeycomb, nhà cung cấp observability và là tác giả của processor, 2026.

## Bối cảnh
Head sampling 1% giữ mọi thứ ở mức như nhau. Một lỗi thanh toán xảy ra 1 lần mỗi 1.000 request thì trung bình 100.000 request mới còn lại một trace lỗi. Sampler không ưu tiên được, vì lúc quyết định thì lỗi chưa xảy ra.

Processor `tail_sampling` có sẵn trong Collector nhìn được cả trace, nhưng chỉ trả lời giữ hay bỏ. Không có xác suất kèm theo nên số đếm từ dữ liệu còn lại bị sai.

## Cơ chế
1. **Buffer** gom span theo trace trong RAM.
2. **Trigger** là span gốc tới nơi, quá 30 giây, hoặc đủ 10.000 span. Hai trường hợp đầu chờ thêm 2 giây cho span đến muộn.
3. **Rule** xét theo thứ tự, khớp cái đầu tiên thì dừng. Thường là giữ mọi lỗi, còn lại giao cho sampler thích ứng.
4. **Sampler** theo dõi traffic từng nhóm, ví dụ theo service và route. Nhóm hiếm được giữ nhiều, nhóm ồn bị cắt mạnh.
5. **Ngưỡng** được ghi vào TraceState. Công đoạn sau đọc nó để nhân ngược ra số thật.

Khi thử ghép với một sampler khác phía trước, số ước tính lệch không quá 1,5%.

## Khi quá tải
Buffer đầy thì trace cũ nhất bị đẩy ra, nhưng vẫn được chạy qua rule, nên lỗi vẫn được giữ. Với tải gấp 70 lần trên buffer cố tình để nhỏ, process không bị kill vì hết RAM. Một replica xử lý khoảng 100.000 span mỗi giây với 0,3 core.

## Cái giá
- Mọi span của một trace phải tới **cùng một instance**, nên cần thêm một load balancing layer theo trace ID.
- RAM chặn theo số trace và số span, không theo byte. Giới hạn span mỗi trace bớt 36% RAM nhưng thêm 34% CPU.
- Đổi rule phải restart. Mỗi instance chỉ học từ phần traffic của mình.

Honeycomb vẫn khuyên dùng Refinery, sản phẩm riêng của họ, khi quy mô lớn.

## Bài học cho SWE
- Khi lấy mẫu không đều thì lưu xác suất cùng dữ liệu (vì thiếu nó, mọi con số đếm từ trace đều lệch).
- Khi chọn thuộc tính để chia nhóm thì chọn route hay status, đừng chọn ID (vì mỗi request thành một nhóm thì không còn gì để thích ứng).

## Liên quan
- [[tracing-phan-tan]] · [[chi-phi-ha-tang]]
- [[netflix-2020-edgar-tracing]] (tail sampling tự viết) · [[uber-2026-phan-tich-phu-thuoc-service-mesh]] (chọn đếm bằng metric vì tail sampling quá tốn)
