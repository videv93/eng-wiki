---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-06-06 (trong URL), trình bày ở Systems @Scale. Bài ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2019/06/06/data-center-engineering/delos/"
tags: "Delos, VirtualLog, SimpleLog, Shared log, Control plane, Low-dependency, Hot-swap ordering, ZooKeeper, Tupperware Resource Broker"
concepts: ["failover-va-replica", "migration-khong-downtime", "consensus-va-consistency"]
fulltext: true
---
# Delos: simple, flexible storage for the Facebook control plane (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/06/06/data-center-engineering/delos/)

> Số liệu và nhận định ghi "theo Facebook".

## Bối cảnh
- Các control plane service nằm ở đáy stack của Facebook cần storage **ít phụ thuộc** (dựa vào service khác dễ gây cascading failure và vòng khởi động lẫn nhau), đồng thời mỗi service cần một API khác nhau (SQL, key-value, namespace phân cấp, queue) và một mức performance/reliability khác nhau. Hệ storage replicated thường là khối liền: ordering, materialize state và reconfiguration trộn trong một thiết kế, nên mỗi use case mới gần như phải viết lại.

## Thay đổi chính
- **Tách thành ba tầng quanh một shared log ảo:** *VirtualLog* nối các *SimpleLog* và đổi qua lại giữa chúng; phía trên là lớp materialize (API riêng, mỏng, chỉ append và đọc log). Ghi là append vào log, đọc strong consistency là sync bản local với log trước.
- **SimpleLog cố ý đơn giản:** cấu hình cố định, không cần consensus chịu lỗi cho append, chỉ cần thao tác `seal` luôn sẵn sàng. Khi một SimpleLog lỗi, VirtualLog seal nó rồi chuyển sang cái khác, nên leader election và reconfiguration là một lớp dùng lại được. Hai chiều cắm thay: **API** (viết lớp materialize mới) và **ordering** (hot-swap SimpleLog, kể cả đổi hẳn giao thức, code và mô hình triển khai).
- **Tiến độ thực tế:** bản đầu (DelosTable với transaction, secondary index, range query) lên production trong **tám tháng**, cho Tupperware Resource Broker (sổ cái mọi máy trong data center), ban đầu dùng ZooKeeper làm ordering. Bốn tháng sau họ thay bằng SimpleLog riêng, không downtime, latency thấp hơn **10 lần** và bỏ phụ thuộc critical path vào ZooKeeper.
- **Thử nghiệm thêm:** lớp namespace giống ZooKeeper, lớp queue, và một SimpleLog tách rời dựa trên LogDevice; hệ có thể chuyển giữa converged (tiết kiệm tài nguyên) và disaggregated tuỳ SLA latency có đạt hay không.

## Vì sao
- Thay vì viết nhiều hệ chuyên biệt, tách các chức năng thường bị trộn lẫn để thay từng phần mà không viết lại; quyết định ngắn hạn (dùng ZooKeeper, một API) không khoá lựa chọn dài hạn.

## Bài học cho SWE
- Với hệ replicated, tách ordering, materialize và reconfiguration giúp đổi giao thức mà không đổi API.
- Bắt đầu bằng thành phần có sẵn sau interface hẹp, rồi thay bằng bản native khi cần latency và ít phụ thuộc.

## Liên quan
- [[consensus-va-consistency]]
- [[failover-va-replica]] · [[migration-khong-downtime]]
- [[meta-2019-twine]] · [[meta-2021-zippydb]]
