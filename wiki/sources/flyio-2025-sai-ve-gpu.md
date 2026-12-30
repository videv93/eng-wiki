---
type: "source"
company: "Fly.io"
year: 2025
year_note: "Ngày trong metadata: 14/2/2025."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://fly.io/blog/wrong-about-gpu/"
tags: "GPU, Micro-VM, PCI passthrough, Product-market fit"
concepts: ["ha-tang-llm-inference", "multi-tenancy-va-co-lap-tenant", "chi-phi-ha-tang"]
fulltext: true
---
# Fly.io thừa nhận đặt cược sai vào GPU cho developer (Fly.io, 2025)

**[[flyio]] · 2025 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://fly.io/blog/wrong-about-gpu/)

> Nhận định là theo Fly.io, 2025.

## Bối cảnh
Năm 2022, Fly.io cược rằng developer sẽ muốn tự chạy nhiều loại model cạnh app của họ. GPU Machine là một micro-VM được gắn thẳng một GPU Nvidia. Tới 2025 họ giữ dịch vụ cho khách đang dùng, nhưng giảm tham vọng và khó có bản v2.

## Cái giá kỹ thuật
- **Bảo mật:** GPU truyền dữ liệu thẳng với memory và chạy phép tính do khách điều khiển. Fly.io đặt GPU trên server riêng, nên các server này có tỉ lệ dùng thấp hơn hẳn, và trả tiền cho hai đợt đánh giá bảo mật lớn.
- **Đi ngoài đường Nvidia hỗ trợ:** cách nhanh là cluster K8s chung kernel, hoặc VMware hay QEMU. Fly.io từ chối vì Machine phải khởi động trong vài mili giây.
- **Không chia nhỏ được GPU:** nhiều tháng cố đưa vGPU vào Cloud Hypervisor, có lúc sửa hex driver đóng, rồi vẫn thất bại. MIG cũng không hợp với VM ảo hoá hoàn toàn. Vì vậy không có gói GPU nhỏ, rẻ.

## Vì sao thị trường không tới
- Phần lớn developer muốn **LLM qua API**, không muốn GPU hay model. Với họ, chênh vài mili giây do đặt GPU gần app chưa đáng kể.
- Người làm AI nghiêm túc thì cần cả cluster H100, một A100 là chưa đủ.
- Nhóm ở giữa, dùng L40S, có thật nhưng không kéo được mảng kinh doanh chính.

## Điều họ thấy làm đúng
Fly.io không hạ chuẩn isolation hay trải nghiệm của phần còn lại để chiều GPU, nên rút lui không để lại hậu quả ở đó. Phần cứng cũng là tài sản bán lại được.

Bài không nêu số GPU đã mua, tỉ lệ dùng hay số tiền.

## Bài học cho SWE
- Khi thêm tính năng cho một platform thì hỏi 10.000 khách tiếp theo có cần không (vì tính năng chỉ hợp một nhóm hẹp vẫn tốn công toàn hệ).
- Khi thử một hướng rủi ro thì giữ nó tách khỏi lời hứa cốt lõi (vì nhờ thế có thể thu hẹp mà không phải sửa phần còn lại).

## Liên quan
- [[ha-tang-llm-inference]] · [[multi-tenancy-va-co-lap-tenant]] · [[chi-phi-ha-tang]]
- [[flyio-2024-tigris-object-storage]] · [[replicate-2023-streaming-llm-sse]] (bán API thay vì bán GPU)
