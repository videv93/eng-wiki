---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-09-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2016/09/12/security/scalable-and-secure-access-with-ssh/"
tags: "SSH, OpenSSH, Certificate authority, Signed certificate, Principals, Bastion host, Security domain, Two-factor authentication, Syslog, Hive, Accounting"
concepts: ["xac-thuc-va-phan-quyen", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Scalable and secure access with SSH (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/09/12/security/scalable-and-secure-access-with-ssh/)

> Theo Facebook, 2016. Bài kèm hướng dẫn dựng CA mẫu bằng `ssh-keygen`; trang này chỉ giữ thiết kế.

## Bối cảnh
- Facebook có hàng nghìn server và hàng nghìn kỹ sư, cần vừa kiểm soát bảo mật nhất quán vừa reliability cao. Central authentication (LDAP, Kerberos) là single point of failure: nó sập thì mất quyền vào mọi thứ, kể cả khi chính incident làm sập nó. Public key trong `authorized_keys` thì phải quản lý trên mọi server, dễ lọt key lạ, và trust theo từng cặp key không scale.

## Thay đổi chính
1. **sshd tin một CA nội bộ** (`TrustedUserCAKeys`) và mọi thứ CA ký: một điểm trust, không phụ thuộc hạ tầng bên thứ ba, mượn từ cách HTTPS dùng CA.
2. **Production chỉ có local account** trong `/etc/passwd`, phổ biến nhất là `root`; sshd chỉ nhận login `root` khi certificate có đúng capability do CA cấp, và CA quyết định ai được SSH vào đâu.
3. **Kỹ sư không SSH thẳng vào production** (network firewall chặn) mà qua bastion host, chỉ vào được từ trusted network, dùng LDAP/Kerberos và two-factor authentication. Sau khi xác thực và phân quyền, một background process xin internal CA cấp certificate chứa mọi principal kỹ sư đó được phép.
4. **Server khai principal theo security domain** (`AuthorizedPrincipalsFile` cho từng local user); login được khi principal trong certificate giao với danh sách server nhận. Zone `root-everywhere` dành cho người cần vào mọi nơi, thay vì nhét mọi principal vào certificate.
5. **CA tự động:** nhận public key, chạy security check, ký bằng `ssh-keygen`, trả certificate. Private key không rời máy sinh ra nó; certificate không đặt trên laptop vì khó kiểm soát thứ nhân viên chạy và laptop dễ dính lỗ hổng hơn bastion.
6. **Accounting:** OpenSSH log certificate ID và serial của lần login; syslog tập trung đưa log qua parser trên aggregator vào Hive, cho biết ai login vào đâu dù account là `root`.

Cái giá: dùng local account làm `utmp`, `wtmp` và `last` vô dụng, nên Facebook phải dựng accounting riêng từ log OpenSSH. CA thành thứ phải giữ kỹ: lộ certificate mà không biết cách revoke thì cách cuối là rotate cả CA.

## Vì sao
- Authentication chỉ xác minh client là ai; authorization quyết định được làm gì; accounting ghi lại để điều tra. Certificate do CA ký là một điểm trust không phụ thuộc hạ tầng bên thứ ba, còn production chỉ dùng local account để tránh single point of failure.
- Theo Facebook, login `root` kèm accounting tin cậy lại tăng security và reliability, vì vẫn quy được trách nhiệm theo người. Principal trên certificate cũng giúp không kỹ sư nào có nhiều quyền hơn mức cần.
- Lời khuyên cuối bài: theo dõi mọi certificate đã cấp, dùng serial duy nhất (bắt buộc nếu dùng revocation list), với CA lập trình được thì dùng certificate ngắn hạn như 24 giờ để thu hẹp cửa sổ tấn công, và rotate CA private key định kỳ.

## Bài học cho SWE
- Khi central auth là đường duy nhất để vào server thì chuyển sang certificate do CA ký mà server tự kiểm (vì nếu incident làm sập auth thì không ai login vào sửa được).
- Khi phân quyền SSH cho nhiều nhóm server thì gán principal theo security domain trên server và cấp principal trong certificate, thay vì trust từng public key (vì trust theo cặp key trong `authorized_keys` không scale và dễ lọt key lạ).
- Khi CA được lập trình hoá thì cấp certificate ngắn hạn và ghi lại mọi certificate (vì không revoke được thì phải rotate cả CA, còn hạn ngắn thu hẹp cửa sổ tấn công).

## Liên quan
- [[xac-thuc-va-phan-quyen]] · [[bao-mat-ha-tang-va-secret]]
- [[slack-2026-emr-ssh-sang-rest]] · [[twitter-2021-security-keys]]
