---
type: "source"
company: "Meta"
year: 2013
year_note: "Ngày đăng 2013-10-22 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2013/10/22/core-infra/under-the-hood-mysql-pool-scanner-mps/"
tags: "MySQL Pool Scanner, MPS, MySQL, Replica set, Promotion, Xtrabackup, State machine, Decision matrix, Spare pool, Windex"
concepts: ["tu-dong-hoa-van-hanh", "failover-va-replica", "sharding-va-tach-database"]
fulltext: true
---
# Under the hood: MySQL Pool Scanner (MPS) (2013)

**[[meta]] · 2013 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2013/10/22/core-infra/under-the-hood-mysql-pool-scanner-mps/)

> Số liệu là "theo Facebook", năm 2013. Host lỗi được chuyển cho [[meta-2013-windex-provisioning]] để cài lại.

## Bối cảnh
- Cluster MySQL của Facebook có nhiều nghìn server ở nhiều data center trên hai châu lục, do một team nhỏ vận hành. Mỗi server chứa vài MySQL instance (process riêng, port riêng); dữ liệu chia thành hàng nghìn shard, mỗi instance giữ một nhóm shard, mỗi profile user gắn vào một shard lúc tạo.
- Mỗi instance thuộc một replica set: một primary nhận ghi, nhiều secondary replay replication stream, thường ở data center khác, để HA và để đọc tại chỗ.

## Thay đổi chính
- **Hai thao tác nền được tự động hoá hoàn toàn**, MPS chạy hàng trăm tới hàng nghìn lần mỗi ngày:
  - Copy: cấp một spare instance, copy dữ liệu từ primary hoặc một secondary bằng Xtrabackup đã sửa; xoá instance cũ sau đó thì thành replace.
  - Promote: chọn đích, dừng ghi vào replica set, cho secondary replicate từ primary mới, mở lại ghi.
- **MPS không state, state nằm trong repository do chính database server quản lý**, nên nó scale cùng cluster. Vòng đời host:
1. Agent trên mỗi server chạy vài phút một lần, thu thập phần cứng, phiên bản phần mềm.
2. Agent tự triage: có nằm trong cluster đang chạy không, disk và flash có ổn không.
3. Agent đăng ký và cập nhật metadata vào repository; server mới thì đặt instance ở state `reimage`.
4. MPS xử lý từng state song song: `production`, `spare`, `spare allocated`, `spare deallocated`, `drained` (cần operator gỡ), `reimage` (giao cho Windex).
- **"Problem" như tag và một decision matrix (state, problem) → (action, state)** thay cho code cứng mọi nhánh. Ví dụ: (production, low-space) → (replace, spare deallocated); (spare deallocated, old-kernel) → (move, reimage).

## Vì sao
- Hard code mọi lý do đổi state sẽ thành phần mềm khó bảo trì; tách problem khỏi state cho phép thêm quy tắc bằng một dòng trong matrix.
- Data center lớn có hàng chục tới hàng trăm server hỏng mỗi ngày. MPS tự disable secondary hỏng, demote primary hỏng rồi replace nền, dời instance sắp hết chỗ. Một lệnh operator có thể drain rack (thường dưới 24 giờ), reimage hàng nghìn máy theo mức concurrency chọn trước, cấp 200 spare để test, hay copy toàn bộ dữ liệu sang data center Luleå mới.
- Bài không nêu MPS chặn các thao tác hàng loạt chạy sai bằng cách nào.

## Bài học cho SWE
- Khi automation phải phản ứng với nhiều loại lỗi thì tách "problem" khỏi state và tra một decision matrix, vì thêm nhánh vào code cứng nhanh chóng thành khó bảo trì.
- Khi controller cần scale theo fleet thì để nó không state và lưu state ở một repository chung, vì nhiều worker có thể xử lý từng state song song.

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[failover-va-replica]] · [[sharding-va-tach-database]]
- [[meta-2011-mysql-backup-xtrabackup]] · [[meta-2011-fbar-tu-sua-loi]]
