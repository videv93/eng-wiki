---
type: "source"
company: "Monzo"
year: 2017
year_note: "Bài đăng 29/11/2017, theo đường dẫn."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://monzo.com/blog/2017/11/29/very-robust-etcd"
tags: "etcd, Raft, Quorum, Auto Scaling Group, EBS"
concepts: ["consensus-va-consistency", "tu-dong-hoa-van-hanh", "failover-va-replica"]
fulltext: true
---
# etcd chín node: thay máy mà không đổi danh sách thành viên (Monzo, 2017)

**[[monzo]] · 2017 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://monzo.com/blog/2017/11/29/very-robust-etcd)

> Theo Monzo, 2017.

## Bối cảnh
Kubernetes của Monzo giữ mọi trạng thái trong etcd. Yêu cầu họ tự đặt ra:
- chịu mất cùng lúc cả một zone **và** thêm một node đang bảo trì;
- không phụ thuộc dịch vụ ngoài internet;
- node hay cả cluster chết thì tự sống lại.

Vì vậy họ chạy chín node trên ba zone: mất bốn vẫn còn năm, đủ đa số.

## Vì sao cách quen thuộc không đạt
Cách hay gặp là một Auto Scaling Group chung. Node mới không biết mình thay ai, nên phải gọi API của etcd để gỡ node cũ, đăng ký node mới. API đó cũng đi qua Raft: mất đa số thì không đổi được ai, và phải có người cứu bằng `--force-new-cluster`.

## Thay đổi chính
Làm cho etcd không bao giờ thấy thành viên thay đổi. Mỗi vị trí từ 1 tới 9 có group một máy, ổ EBS và tên DNS riêng.

Khi một máy chết:
1. Group của vị trí đó dựng máy mới trong cùng zone.
2. Một Lambda cập nhật bản ghi DNS của vị trí đó sang IP mới.
3. Máy mới gắn lại đúng ổ EBS cũ.
4. etcd chạy với dữ liệu và tên cũ, nên với các node khác nó chỉ vừa restart.

## Kiểm chứng
Tắt bốn node cùng lúc thì đọc ghi không bị ảnh hưởng. Tắt cả chín thì cluster tự hồi phục sau vài phút.

## Cái giá
Phức tạp hơn, phải tự viết phần thay node. Dùng EBS phải trả bằng performance, nên họ chỉnh IOPS cho từng ổ.

## Bài học cho SWE
- Khi tự động hoá việc phục hồi thì kiểm xem nó có cần chính hệ đang hỏng không (vì API thành viên của etcd cũng cần quorum).
- Khi node là stateful thì cho nó danh tính cố định gồm tên và ổ đĩa (vì thay máy khi đó chỉ là một lần restart).

## Liên quan
- [[consensus-va-consistency]] · [[tu-dong-hoa-van-hanh]] · [[failover-va-replica]]
- [[etcd-2017-trien-khai-tren-aws]] (cùng bài toán, cách khác) · [[meta-2020-zookeeper-twine]]
