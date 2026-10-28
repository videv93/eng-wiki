---
type: "source"
company: "Walmart"
year: 2019
year_note: "datePublished 2019-10-31 trong metadata Medium của bản Wayback 2019-11-02; Medium chặn crawler nên toàn văn lấy từ Wayback. Sheet không ghi năm."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://medium.com/walmartlabs/business-continuity-disaster-recovery-in-the-microservices-world-ef2adca363df"
tags: "Disaster recovery, Async replication, Microservices, Reconciliation, Idempotency, GSLB, RPO, RTO"
concepts: ["do-tin-cay-va-multi-region", "failover-va-replica", "giao-dich-phan-tan"]
fulltext: true
---
# Business Continuity & Disaster Recovery in the Microservices world

**[[walmart]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/walmartlabs/business-continuity-disaster-recovery-in-the-microservices-world-ef2adca363df)

## Bối cảnh
- Hệ **Integrated Fulfilment** (app và backend cho nhân viên cửa hàng soạn đơn pickup/giao hàng) tăng trưởng mạnh và được viết lại. Yêu cầu chính: **liên tục kinh doanh**; một incident ảnh hưởng khách hàng nhiều nước.
- Kiến trúc: nhiều microservice event-driven, mỗi service sở hữu database riêng; một bộ triển khai đầy đủ gọi là **Ring**.

## Bài toán
- Synchronous write sang datacenter xa thì latency phụ thuộc WAN và độ sẵn sàng tổng giảm (thêm DB xa, thêm đường network). Nên dùng **replication bất đồng bộ** (ví dụ Distributed Availability Groups của SQL Server). Messaging không replicate, vì khâu trạng thái broker với trạng thái DB rất khó; dùng DB để phát lại message.
- Với microservice, **mỗi DB replicate độc lập**, nên ở bên dự phòng, ảnh chụp chung của nhiều DB tại một thời điểm **có thể không nhất quán**. Ba kiểu lỗi: tham chiếu gãy (service A trỏ tới thực thể service B chưa có), split brain giữa view tổng hợp và source of truth ("thấy trên trang tìm kiếm, mở chi tiết thì 404"), tham chiếu treo (con có, cha không).
- Bài dẫn **định lý BAC** (Pardon, Pautasso, Zimmermann): khi backup cả một kiến trúc microservice, không thể có cùng lúc availability và consistency. Theo tác giả, mất bớt dữ liệu mà về **trạng thái nhất quán gần nhất** còn tốt hơn trạng thái không nhất quán.

## Thay đổi chính
- **Reconciliation:** mỗi service ghi **Entity Mutation Log** (thay đổi gì, lúc nào). Khi failover, một service "bully" được chỉ định **phát lại thay đổi của n phút gần nhất** (n chỉnh được, phủ replication lag tối đa) dưới dạng message; service phía dưới tự dựng lại trạng thái. Yêu cầu bắt buộc: **mọi consumer idempotent** (vốn cần vì broker chỉ at-least-once).
- **Monitor** hai tầng: worker trong mỗi Ring gom health check chuẩn hoá (app, DB, broker), master có góc nhìn toàn cầu và ra lệnh failover. Mọi API đi qua **GSLB**: failover là đổi VIP mà FQDN trỏ tới.
- Quy trình failover: chặn traffic vào Ring hỏng (trả 503 tạm), failover DB, chạy reconciliation, trỏ GSLB sang Ring dự phòng. Không phải lỗi nào cũng đáng failover vì failover có giá.
- **App chịu được gián đoạn backend:** tải trước tài nguyên, lưu cục bộ bền qua restart, sync nền với ID cho từng giao dịch UI để backend ghép lại đúng thứ tự.
- Kết quả theo Walmart: quy trình failover mất vài phút nhưng **RPO và RTO cảm nhận gần như tức thì** vì app vẫn chạy. Tối ưu chi phí: thay active-passive bằng **ghép cặp Ring**, mỗi Ring vừa chạy thật vừa là dự phòng của cặp mình.

## Bài học cho SWE
- Replication bất đồng bộ của từng database **không cho bạn một điểm phục hồi chung** cho cả hệ microservice; cần cơ chế ở application layer (log thay đổi + phát lại + idempotent) ([[giao-dich-phan-tan]]).
- DR không chỉ là DB và DNS; client chịu được gián đoạn thì RTO người dùng thấy nhỏ hơn RTO thật ([[do-tin-cay-va-multi-region]]).
- Cửa sổ phát lại phải phủ replication lag tối đa; đây là cách biến RPO thành một tham số ([[failover-va-replica]]).

## Liên quan
- [[walmart-2017-scale-cassandra]]
- [[do-tin-cay-va-multi-region]] · [[failover-va-replica]] · [[giao-dich-phan-tan]]
