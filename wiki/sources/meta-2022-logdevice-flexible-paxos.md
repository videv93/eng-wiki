---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-03-07 (trong URL). Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2022/03/07/core-infra/augmenting-flexible-paxos-logdevice/"
tags: "LogDevice, Flexible Paxos, Multi-Paxos, Consensus, Quorum, Leader election, Recovery, Write set, ZooKeeper"
concepts: ["failover-va-replica", "tu-dong-hoa-van-hanh", "consensus-va-consistency"]
fulltext: true
---
# Augmenting Flexible Paxos in LogDevice to improve read availability (2022)

**[[meta]] · 2022 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2022/03/07/core-infra/augmenting-flexible-paxos-logdevice/)

> Nhận định là "theo Meta", năm 2022.

## Bối cảnh
- LogDevice dựa trên flexible Multi-Paxos. Ưu tiên là write availability: nhiều dữ liệu chỉ có trong RAM trước khi vào LogDevice, mất khả năng ghi là mất dữ liệu. Read chịu trễ được, và dưới 1% read cần dữ liệu cũ hơn ba giờ.
- **Flexible Paxos** cho phép tăng acceptor set mà không tăng số bản sao (thường là ba), nên rải acceptor được qua nhiều vùng địa lý. Đổi lại, quorum cho read và cho leader election lớn hơn nhiều so với quorum để ghi.

## Thay đổi chính
- **Đọc không cần quorum:** stream append-only nên mỗi slot chỉ có một giá trị, trừ khi leader chết giữa chừng. Quá trình recovery chạy sau mỗi lần leader election dọn phần ghi dở, nên sau đó đọc từ bất kỳ acceptor nào cũng an toàn.
- **Vấn đề cũ:** mất read quorum thì leader election không thực hiện được. Từ sớm LogDevice dùng cơ chế membership riêng trên ZooKeeper để cấu hình lại acceptor set. Cách này giữ được write availability nhưng mất tính linearizable, và recovery không chạy được nên read của cả dữ liệu mới bị chặn. Ở quy mô fleet, "stuck recovery" thành nguyên nhân lớn nhất vi phạm SLA read; mỗi lần phải có người xác nhận các máy mất đã vắng đủ lâu, không giữ dữ liệu liên quan.
- **Flexible leader election quorum:** leader liên tục theo dõi acceptor còn sống và giữ **write set** hiện dùng. Mỗi lần đổi, leader ghi một bản ghi reconfiguration qua phase 2 (leader sau chắc chắn thấy). Nó ngừng dùng acceptor bị loại trước khi ghi, chỉ dùng acceptor mới sau khi ghi. Quorum trên write set là đủ cho leader election. Chỉ còn rủi ro khi mất quorum và mất leader gần như cùng lúc.

## Vì sao
- Con người đã chứng minh được là bỏ qua node vắng không sai, vậy hệ thống tự làm được. Theo Meta, sau rollout không còn lần stuck recovery nào, không phải dùng tới membership change cho leader election, và đã thêm linearizable write.

## Bài học cho SWE
- Việc can thiệp tay lặp lại có lý lẽ an toàn rõ ràng thì mã hoá lý lẽ đó vào protocol.
- Quorum chỉ cần bao các node có thể đang giữ thao tác dở, không nhất thiết toàn bộ tập.

## Liên quan
- [[consensus-va-consistency]]
- [[failover-va-replica]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2017-logdevice]] · [[meta-2019-delos]] · [[meta-2021-power-loss-siren]]
