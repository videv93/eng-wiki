---
type: "source"
company: "LY Corporation"
year: 2026
year_note: "Bài chính thức của hội nghị Tech-Verse 2026 (29/6/2026)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://techblog.lycorp.co.jp/en/techverse2026-184"
tags: "HDFS, NameNode, Router-based Federation, DistCP, Kerberos"
concepts: ["object-storage-va-file-system", "pipeline-du-lieu-va-analytics", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Nối hai HDFS tổng hơn một exabyte sau sáp nhập, mà chưa gộp (LY Corporation, 2026)

**[[line]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://techblog.lycorp.co.jp/en/techverse2026-184)

> Số liệu là theo LY Corporation; bài không nêu số đo trước và sau cho các lần sửa.

## Bối cảnh
LINE và Yahoo Japan về chung một công ty, mỗi bên mang theo một HDFS lớn và một lịch sử khác nhau. Cả hai đều phải chia namespace vì NameNode giữ mọi metadata trong RAM, nhưng chia theo hai kiểu.

| | LINE cũ | Yahoo Japan cũ |
|---|---|---|
| Tìm namespace | Bảng mount ở client (ViewFS) | Qua Router phía server |
| Quyền | Theo role, mức DB và table | Theo đường dẫn HDFS |
| Chỗ dễ hỏng | Client cầm cấu hình sai | Router quá tải |

## LINE: file nhỏ và Balancer
Số block tăng nhanh làm heap của NameNode phình. Đội vận hành đổ FSImage định kỳ vào Hive để biết ai giữ nhiều file nhỏ, rồi cùng họ gộp file. Cách này không đụng schema nên làm được nhanh, và giảm luôn số request.

Thêm DataNode lại gây nghẽn kiểu khác: Balancer giữ read lock lâu trên NameNode, còn Spark liên tục tạo và xoá file tạm cần write lock. Họ hạ mức song song của Balancer.

## Yahoo Japan: thêm Router mà không nhanh
1. Queue ở Router đầy, nên đội thêm Router. Đỡ một ít.
2. Đào tiếp thì thấy client đọc qua Observer NameNode phải gọi `msync` để hỏi Active NameNode trước.
3. User càng đông, `msync` càng dày, và Active mới là bottleneck.
4. Giảm tần suất `msync` trong mức vẫn đọc đúng thì latency toàn hệ giảm.

## Nối hai bên
Gộp hẳn là việc trung và dài hạn, nên họ nối trước. Trước đó dữ liệu đi vòng qua S3; nay chép thẳng bằng DistCP:
- Kerberos hai bên tin nhau, tên tài khoản ánh xạ một đổi một.
- Job chép chỉ chạy trong một queue riêng, trên nhóm node riêng. ACL của network chặn mọi node khác, nên job gửi sai queue sẽ tự hỏng.
- Bandwidth có trần và tăng dần, vì hai bên khác data center.

Về quyền, họ không ép dữ liệu cũ đổi mô hình mà mở một vùng mới bên Yahoo Japan, quản theo table, rồi chuyển dần.

## Cái giá
Người dùng phải tự dời dữ liệu sang vùng mới. Lúc nối còn gặp trùng dải IP, phải dựng lại KDC.

## Bài học cho SWE
- Khi queue ở proxy đầy thì tìm thứ nó đang chờ trước khi thêm proxy (vì bottleneck có thể nằm phía sau).
- Khi nối hai platform khác lịch sử thì chốt đơn vị phân quyền trước đường truyền (vì chép được chưa có nghĩa là quản được).

## Liên quan
- [[object-storage-va-file-system]] · [[pipeline-du-lieu-va-analytics]] · [[bao-mat-ha-tang-va-secret]]
- [[line-2026-flava-dbaas]] (cùng cuộc sáp nhập, phía cloud) · [[linkedin-2021-hdfs-exabyte]] (Observer và `msync`)
