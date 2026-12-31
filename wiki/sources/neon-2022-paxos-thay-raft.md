---
type: "source"
company: "Neon"
year: 2022
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "2. Tăng trưởng"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://neon.com/blog/paxos"
tags: "Paxos, Raft, WAL, Safekeeper, TLA+"
concepts: ["consensus-va-consistency", "tach-compute-va-storage", "failover-va-replica"]
fulltext: true
---
# Compute không có đĩa thì không vừa khuôn của Raft (Neon, 2022)

**[[neon]] · 2022 · 2. Tăng trưởng · Độ khó: Nâng cao** — [bài gốc](https://neon.com/blog/paxos)

> Bài của nhà cung cấp, giải thích thiết kế của chính họ; không có số đo.

## Bối cảnh
Postgres có replication nhưng không tự chọn primary mới, cũng không chặn split-brain. Cách thường dùng là thêm Patroni hoặc Stolon cùng etcd hay ZooKeeper. Theo Neon, cách này chạy được nhưng khó cấu hình, và mỗi lần chuyển primary người dùng thấy 10–30 giây gián đoạn.

Neon tách hai loại node:
- **Compute** chạy Postgres, không có đĩa bền.
- **Safekeeper** nhận WAL và ghi xuống đĩa, trước khi dữ liệu lên S3.

## Vì sao không phải Raft
Raft giả định mọi node như nhau, ai cũng có thể là leader hoặc follower. Ở đây compute chỉ có thể dẫn, safekeeper chỉ có thể nhận. Số safekeeper cố định, còn số compute thì không: control plane lỗi có thể dựng lên hàng trăm cái. Paxos vốn tách vai proposer và acceptor, nên khớp.

Neon mượn từ cả hai: tách vai và phục hồi theo Paxos, bầu cử theo Raft.

## Khi một compute khởi động
1. Nó hỏi các safekeeper số term cuối cùng.
2. Nó tăng term và xin phiếu.
3. Được đa số thì bắt đầu gửi WAL.
4. Safekeeper từ chối mọi WAL thuộc term cũ hơn.

Hai compute cùng tưởng mình là primary thì sẽ liên tục đẩy nhau ra, không ai tiến được, nhưng **dữ liệu không hỏng**. Neon cố ý chỉ bảo đảm an toàn ở đây; dẹp compute thừa là việc của control plane.

## Giữ nguyên WAL
Raft đóng số term vào từng bản ghi, mà định dạng WAL của Postgres không có chỗ. Giữ một log riêng cho term thì nhân đôi số `fsync`. Họ xét vài cách lưu lịch sử term gọn hơn, và kiểm bằng TLA⁺ vì thiết kế đã lệch khỏi khuôn quen thuộc.

## Cái giá
Lúc viết, thay hẳn một safekeeper hỏng vẫn cần người xác nhận máy cũ đã chết.

## Bài học cho SWE
- Khi các node có vai khác nhau thì chọn protocol tách vai (vì ép vào Raft là phải cho node không đĩa giữ log).
- Khi sửa một protocol đã chứng minh thì kiểm lại bằng model (vì chứng minh cũ không còn áp dụng).

## Liên quan
- [[consensus-va-consistency]] · [[tach-compute-va-storage]] · [[failover-va-replica]]
- [[meta-2023-mysql-raft]] (đưa Raft vào MySQL) · [[planetscale-2020-semi-sync-split-brain]]
