---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-05-20 (trong URL). Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/05/20/networking-traffic/peering-automation/"
tags: "Peering, BGP, Internet exchange, PeeringDB, OAuth, Workflow, Self-service, Network automation"
concepts: ["tu-dong-hoa-van-hanh", "xac-thuc-va-phan-quyen"]
fulltext: true
---
# Peering automation at Facebook (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2021/05/20/networking-traffic/peering-automation/)

> Số liệu là "theo Facebook", năm 2021.

## Bối cảnh
- Peering (mở BGP session trực tiếp với ISP tại internet exchange) cho đường ngắn hơn, ít latency hơn so với đi qua transit network.
- Trước đây mọi thứ làm tay: peer gửi email, Edge engineer xem dashboard nội bộ, rulebook và bản ghi PeeringDB của peer để kiểm traffic hai bên, chạy tool cấu hình session cho từng peer rồi trả lời. Request đến từ nhiều kênh, không có chỗ xem tập trung; tốn hơn chín giờ mỗi tuần.

## Thay đổi chính
- **Self-service qua trang peering:** người yêu cầu đăng nhập bằng OAuth của PeeringDB thay mặt tổ chức network của họ, không cần tài khoản Facebook; thấy các session hiện có và gửi request mới.
- Một hệ thống lọc mailbox peering@: thư xin peering được tự trả lời, chỉ về trang mới.
- **Workflow tự động:** request vào auditing queue; khi được duyệt, workflow lấy IP và max-prefix từ PeeringDB và bảng nội bộ, cấu hình session trên router của Facebook, email cho peer, kiểm mỗi ngày xem session đã lên chưa, nhắc vào ngày 2, 3, 7, 13 và gửi xác nhận cuối.
- Kết quả từ lúc ra mắt: hơn 170 request, duyệt 149, hơn 1.400 session public được đẩy tự động, tiết kiệm hơn tám giờ mỗi tuần.

## Vì sao
- Ngành chưa có chuẩn quản lý peering tự động; PeeringDB đã là nguồn dữ liệu chung mà các network tự cập nhật, nên dùng OAuth của nó vừa xác thực vừa có sẵn dữ liệu. Bước sau: tự động hoá private interconnect (PNI).

## Bài học cho SWE
- Tự động hoá quy trình vận hành bắt đầu từ một cửa nhận request duy nhất có xác thực, rồi mới tới workflow.
- Dựa vào nguồn dữ liệu mà đối tác đã tự duy trì thay vì bắt họ khai lại.

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[xac-thuc-va-phan-quyen]]
- [[meta-2021-network-hose]] · [[meta-2020-live-streaming]]
