---
type: "source"
company: "CapitalOne"
year: 2020
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki   # sheet "Roadmap đọc" không có stage/difficulty
roadmap: "3. Vận hành & độ tin cậy"
url: "https://medium.com/capital-one-tech/active-active-shared-nothing-database-architecture-304957ffb89"
tags: "Active-active, Multi-region, Replication, Conflict resolution"
concepts: ["failover-va-replica", "chon-database-theo-workload"]
fulltext: true
---
# Active-Active Shared-Nothing Database Architecture

**[[capitalone]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://medium.com/capital-one-tech/active-active-shared-nothing-database-architecture-304957ffb89)

> Bài **khái niệm**, kể qua một tình huống giả định (công ty "Acme Widgets"), không phải một hệ thống cụ thể của CapitalOne. Nhận định là "theo tác giả CapitalOne".

## Bối cảnh
Một DB sập kéo theo nhiều service; CTO hỏi "năm 2020 rồi, sao không chạy DB active-active?". Bài giải thích vì sao **active-active shared-nothing (AASN)** ở DB layer, tức là hai bản DB ở hai vùng, cùng nhận ghi, nhân bản hai chiều, không chia sẻ gì, hiếm khi chỉ là bật một tuỳ chọn.

## Nội dung chính
- **AASN khác high availability:** HA có thể đạt bằng hot standby ở vùng khác (active/passive). Theo tác giả, AASN thường bị nhầm với HA.
- **Active/passive và brown-out:** khi failover phải chờ standby bắt kịp; khoảng đó gọi là **brown-out**. Muốn hết brown-out thì phải synchronous replication, vốn đắt (network xuyên vùng low latency) và làm chậm mọi commit. Nên thực tế nhân bản là bất đồng bộ và brown-out là không tránh được.
- **Ba ràng buộc của AASN:** chỉ eventual consistency; **xung đột** khi cùng một bản ghi được sửa ở cả hai nơi; **hỏng dữ liệu âm thầm** khi một bản cập nhật đến muộn đè lên bản mới hơn.
- **Cách giải xung đột** (từ đơn giản tới phức tạp): ai đến sau thắng; theo timestamp (cần đồng hồ sync); theo trọng số vùng; theo trọng số ứng dụng. Theo tác giả, mọi cách đều là **vứt bỏ một thay đổi**, nên không cách nào trong suốt với nghiệp vụ.
- **Hợp với AASN hay không tuỳ loại kho**, từ kém phù hợp nhất tới phù hợp nhất: System of Record (đơn hàng, số dư; kém phù hợp nhất) → System of Reference (phân tích) → read-only → nội dung tĩnh → cache → session state (không cần cả bản sao).
- **Năm mẫu thiết kế:**
  1. nhiều master nhưng **chỉ một active** (rút ngắn brown-out, không hết hẳn);
  2. một master nhiều reader;
  3. một "feeder" master cùng các reader active;
  4. **nhiều master do ứng dụng tự ghi vào từng DB**, không nhân bản giữa DB, nên không có xung đột (theo tác giả là thực tế nhất);
  5. như mẫu 4 nhưng ghi qua bộ đệm. Mẫu này không bảo đảm thứ tự, chỉ hợp với cache hoặc dữ liệu tham chiếu, **không bao giờ** dùng cho System of Record.

## Bài học cho SWE
- **Active-active ở DB layer là quyết định của ứng dụng**, không phải của DB: phải biết bản ghi nào có thể bị sửa ở hai nơi và chấp nhận mất thay đổi nào ([[do-tin-cay-va-multi-region]]).
- Phân loại kho dữ liệu (system of record hay cache, session) trước khi chọn mô hình nhân bản ([[chon-database-theo-workload]]).
- So với thực tế trong wiki: Goldman Sachs chọn active/passive cho DB quan hệ ([[goldmansachs-2021-multi-region-rds-aurora]]); WarpStream "active-active nhưng một leader" ([[warpstream-2025-chiu-su-co-region]]). Cả hai đều né xung đột ghi.

## Liên quan
- [[failover-va-replica]]
- [[chon-database-theo-workload]]
