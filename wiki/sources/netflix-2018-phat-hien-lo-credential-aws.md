---
type: "source"
company: "Netflix"
year: 2018
year_note: "Năm theo URL và publication Netflix TechBlog; trang không cho đọc ngày đăng bằng máy."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://netflixtechblog.com/netflix-cloud-security-detecting-credential-compromise-in-aws-9493d6fd373a"
tags: "CloudTrail, AssumeRole, STS credential, Detection, AWS"
concepts: ["audit-log-va-compliance", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Dùng audit log của AWS để phát hiện credential bị lấy cắp (Netflix, 2018)

**[[netflix]] · 2018 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://netflixtechblog.com/netflix-cloud-security-detecting-credential-compromise-in-aws-9493d6fd373a)

> Theo Netflix, 2018. Bài mô tả phương pháp, không nêu đã bắt được bao nhiêu vụ hay tỉ lệ báo nhầm.

## Bối cảnh
Mỗi EC2 instance nhận credential tạm thời qua metadata service. Kẻ tấn công lấy được sẽ dùng nó **từ tài khoản AWS của chúng**, và bắt đầu bằng những API vô hại để không gây chú ý. Gọi từ ngoài AWS thì dễ thấy, vì dải IP của AWS là công khai. Gọi từ một IP AWS khác thì trông gần như bình thường.

Cách hiển nhiên là giữ danh sách mọi IP của công ty. Với nhiều tài khoản thì danh sách đó khó giữ đúng.

## Phương pháp: khoá theo IP đầu tiên
1. EC2 assume role cho một instance. CloudTrail ghi event `AssumeRole`, trong đó tên session chính là ID của instance.
2. Bộ phát hiện tạo một dòng trong bảng: instance, role, IP (còn trống), TTL 6 giờ. AWS đổi credential mỗi 1–6 giờ, nên máy còn chạy thì dòng được gia hạn.
3. Lần gọi API đầu tiên bằng credential này điền IP vào dòng.
4. Lần gọi sau đến từ IP khác thì coi là credential đã lộ.

Lúc mới bật, bảng còn thiếu nên phải bỏ qua event không khớp dòng nào. Sau tối đa **6 giờ** thì bảng đủ. Cách này chạy được cả trên CloudTrail cũ.

## Vì sao
Credential của instance chỉ nên được dùng trên đúng máy đó. Bảng tự học IP từ log, nên không cần biết trước công ty có những IP nào.

## Các trường hợp báo nhầm
- AWS gọi thay khách: nguồn là tên service, không phải IP.
- Gọi qua VPC endpoint: nguồn là private IP, nên mỗi dòng cần giữ cả public IP và private IP.
- Máy gắn thêm network interface hay Elastic IP: đối chiếu với event gắn IP trước khi báo.

## Cái giá
Nếu kẻ tấn công gọi trước cả máy thật thì IP bị khoá là IP của chúng. Lúc đó alert chỉ nổ khi máy thật gọi lần đầu. Netflix gợi ý cho máy gọi một API ngay lúc boot. Họ cũng coi đây chỉ là một layer trong nhiều layer bảo vệ.

## Bài học cho SWE
- Khi credential gắn với một máy thì kiểm nơi nó được dùng, không chỉ kiểm nó được dùng để làm gì (vì kẻ tấn công tránh các API nhạy cảm).
- Khi danh sách hợp lệ khó giữ đúng thì để hệ tự học từ lần dùng đầu (vì danh sách cũ sinh báo nhầm).

## Liên quan
- [[audit-log-va-compliance]] · [[bao-mat-ha-tang-va-secret]]
- [[slack-2023-migrate-imdsv2]] (chặn đường lấy credential từ metadata service)
