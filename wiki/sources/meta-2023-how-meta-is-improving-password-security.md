---
type: "source"
company: "Meta"
year: 2023
year_note: "Ngày đăng 2023-08-08 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2023/08/08/security/how-meta-is-improving-password-security-and-preserving-privacy/"
tags: "Private Data Lookup, Private Set Intersection, Password precheck, Blinding, Sharding, Enterprise Center, Data minimization"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Private Password Precheck bằng Private Data Lookup (2023)

**[[meta]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2023/08/08/security/how-meta-is-improving-password-security-and-preserving-privacy/)

> Theo Meta, 2023. Luồng dùng cho Enterprise Center (nền tảng cho đối tác ngoài).

## Bối cảnh
Kiểm tra password mới với danh sách đã lộ qua breach giúp chặn password yếu ngay lúc tạo. Cách truyền thống để server băm và so khớp nên server thấy mọi password user thử; Meta muốn server chỉ biết password mạnh mà user chọn.

## Thay đổi chính
Meta dựng Private Data Lookup (PDL) trên Private Set Intersection, chỉ phía client thấy kết quả. Luồng precheck:
1. Client băm password thành H(p), blind bằng khoá ngẫu nhiên `a` của từng request, gửi H(p)^a.
2. Service blind tiếp bằng khoá dài hạn `b`, trả H(p)^ab cùng danh sách H(pi)^b của các password đã lộ.
3. Client gỡ `a`, được giá trị chỉ còn bị blind bởi `b`, rồi so khớp cục bộ; trùng thì báo user chọn password mạnh hơn.

Bản đầu có hai vấn đề: server blind cả dataset lúc runtime gây latency, và client không thể tải hàng triệu hash. Ba tối ưu: pre-process dataset thành blinded hash sẵn; shard theo index lấy từ vài byte đầu của hash để server chỉ trả một shard; cắt ngắn mỗi blinded hash trong response.

## Vì sao
- Password bị băm một chiều và blind bằng khoá dùng một lần, việc so khớp ở client nên server không biết kết quả.
- Index shard lộ rất ít vì hàng triệu password dùng chung một index; Meta chọn kích thước index để cân privacy với performance.
- Khác nghiên cứu nền (Thomas et al.), PDL kiểm tra password xuất hiện ở bất kỳ đâu trong breach, không chỉ cặp (username, password), vì hợp hơn với tấn công nhắm vào tài khoản nhạy cảm.

## Cái giá
Sharding đổi một phần privacy lấy performance (index lộ vài byte đầu của hash). Bài không nêu kích thước index, latency đo được hay tỉ lệ cảnh báo.

## Bài học cho SWE
- Khi cần kiểm tra input của user với danh sách bí mật mà không muốn server thấy input thì dùng blinding kèm so khớp ở client (vì server không phải lưu hay log password).
- Khi một giao thức privacy quá nặng cho request path thì pre-process dataset và chia shard bằng prefix hash (vì chi phí mật mã dời ra khỏi lúc user chờ).

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2019-partially-blind-signatures]] · [[meta-2019-off-facebook-activity]]
