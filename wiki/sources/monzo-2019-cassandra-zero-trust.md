---
type: "source"
company: "Monzo"
year: 2019
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://monzo.com/blog/we-secured-thousands-of-cassandra-clients-to-keep-monzos-data-safe"
tags: "Cassandra, Vault, Kubernetes ServiceAccount, Credential rotation, bcrypt"
concepts: ["bao-mat-ha-tang-va-secret", "key-value-store"]
fulltext: true
---
# Credential ngắn hạn cho hơn 2.300 client Cassandra (Monzo, 2019)

**[[monzo]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://monzo.com/blog/we-secured-thousands-of-cassandra-clients-to-keep-monzos-data-safe)

> Số liệu là theo Monzo, 2019.

## Bối cảnh
Gần như mọi dữ liệu của Monzo nằm trong Cassandra, đọc tới 300.000 lần mỗi giây. Trước đó Cassandra tin mọi client trong network. Team security muốn một service bị chiếm chỉ chạm được dữ liệu của chính nó. Mỗi service vốn đã có keyspace riêng, nên ranh giới có sẵn; thiếu là cách cấp quyền cho hơn 500 service.

## Thay đổi chính
Password tĩnh sẽ rò theo thời gian. Monzo dùng Vault để cấp credential cho từng pod:
1. Service khai keyspace và cluster bằng annotation trên ServiceAccount của Kubernetes. CI chặn pull request thiếu khai báo.
2. Pod chứng minh danh tính với Vault và xin một role mang tên ServiceAccount của nó.
3. Plugin Vault, bản Monzo sửa riêng, điền keyspace vào mẫu câu lệnh và tạo user tạm trong Cassandra.
4. Credential hết hạn sau một tuần, được gia hạn ở khoảng 80% thời gian.

Họ bỏ cách cho một controller ghi role vào Vault, vì trạng thái sẽ nằm ở hai nơi và controller đó có quyền quá lớn.

## Khi Vault hỏng
- Pod mới chưa có token thì không qua readiness check, nên deploy tự dừng.
- Gia hạn lỗi thì còn ít nhất một ngày để sửa.
- Danh sách ServiceAccount được cache trong RAM và lưu lại, phòng khi Kubernetes API mất.
- Storage của Vault dời khỏi Cassandra sang S3, để hai hệ không chờ nhau.

## Hiệu năng
Password băm bằng bcrypt 10 vòng. Nhiều client nối lại cùng lúc thì CPU cạn, và cluster test đã sập vì vậy. Monzo giảm còn 4 vòng, nhanh hơn 64 lần; an toàn vì password sinh ngẫu nhiên 95 bit. Quyền thì kiểm ở mọi query, nên họ đặt cache đủ lớn để luôn cache hit.

## Rollout
Đầu tiên mọi service gửi một credential chung. Tiếp theo bật kiểm tra dần trên từng node, mất vài tuần. Rồi chuyển service sang Vault từng nhóm 100, cuối cùng mới xoá credential chung. Test và cluster log đi trước production.

## Cái giá
Cache quyền lớn làm credential hết hạn vẫn dùng được thêm vài giờ. Và phải nuôi một bản fork của plugin.

## Bài học cho SWE
- Khi bật xác thực cho hệ đang chạy thì cho client gửi credential trước rồi mới bắt buộc (vì mỗi bước đều quay lại được).
- Khi credential do máy sinh thì giảm số vòng băm (vì hash chậm chỉ cần cho password dễ đoán, còn kết nối dồn dập thì đốt CPU).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[key-value-store]]
- [[monzo-2019-quan-ly-secret]] (Vault dùng lại ở đây)
