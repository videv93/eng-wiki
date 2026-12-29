---
type: "source"
company: "LinkedIn"
year: 2022
year_note: "Ngày trên trang: 2022-04-22."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/optimization/addressing-the-last-mile-problem-with-mysql-high-availability"
tags: "MySQL, Orchestrator, Replication lag, Heartbeat, Multi-tenant"
concepts: ["failover-va-replica"]
fulltext: true
---
# Bốn chỗ orchestrator quyết định sai khi MySQL dùng chung (LinkedIn, 2022)

**[[linkedin]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/optimization/addressing-the-last-mile-problem-with-mysql-high-availability)

> Theo LinkedIn, 2022. Bài không nêu số cluster, số lần failover nhầm hay MTTR trước và sau.

## Bối cảnh
LinkedIn cam kết uptime 99,99% cho MySQL nội bộ, và nhiều ứng dụng dùng chung một server. Họ chọn Orchestrator thay cho MHA và vài công cụ khác, vì nó chịu được network partition và chạy cả với máy không có GTID. Khi đưa vào dùng thì gặp bốn vấn đề.

## 1. Transaction khổng lồ bị hiểu là máy chết
Một query chưa tối ưu sửa hàng triệu dòng làm nghẽn I/O. Orchestrator không nhận được trả lời nên failover. Ứng dụng retry đúng transaction đó, và database lại nghẽn.

Cách sửa: agent trên máy cộng số dòng mà các transaction đang sửa. Vượt ngưỡng thì tạm báo Orchestrator **đừng failover** máy này, rồi làm việc với chủ query sau.

## 2. Lag báo bằng 0 khi thật ra đang trễ
`Seconds_Behind_Master` phụ thuộc thread nhận log còn nối với primary; thread trễ thì số vẫn có thể là 0. Orchestrator dựa vào đó có thể chọn nhầm replica. Họ thay bằng heartbeat: agent ghi timestamp vào primary, replica so với giờ hiện tại. Lag quá ngưỡng thì không promote.

## 3. Promote nhầm vào replica đang bận
Replica đang phục vụ đọc mà thành primary thì gánh cả hai loại connection. Mỗi cluster có một replica dành sẵn, đăng ký là ứng viên với mức `prefer` chứ không phải `must`, để vẫn còn đường khi ứng viên cũng hỏng.

## 4. Một switch chập chờn làm failover hàng loạt
Hook chạy trước failover đếm số primary bị báo chết trong hai phút. Quá ngưỡng thì chặn.

## Cái giá
Hook làm mỗi failover chậm thêm vài giây, nên bảo trì bằng tay thì bỏ qua. Ngưỡng số dòng và ngưỡng lag đều phải chỉnh theo dữ liệu quá khứ.

## Bài học cho SWE
- Khi automation coi "không trả lời" là "đã chết" thì thêm tín hiệu phân biệt máy bận với máy hỏng (vì ứng dụng sẽ retry và làm nghẽn tiếp).
- Khi nhiều máy cùng báo chết một lúc thì dừng automation lại (vì có thể chỉ là một switch hay một rack mất kết nối).

## Liên quan
- [[failover-va-replica]]
- [[github-2018-mysql-ha]] (nơi orchestrator chạy với cluster riêng cho từng việc)
