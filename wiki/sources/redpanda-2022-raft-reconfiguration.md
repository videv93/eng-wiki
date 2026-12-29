---
type: "source"
company: "Redpanda"
year: 2022
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.redpanda.com/blog/raft-protocol-reconfiguration-solution"
tags: "Raft, Joint consensus, Learner, Reconfiguration, Replication factor"
concepts: ["consensus-va-consistency", "failover-va-replica"]
fulltext: true
---
# Đổi một thành viên Raft mà có lúc không chịu nổi lỗi nào (Redpanda, 2022)

**[[redpanda]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.redpanda.com/blog/raft-protocol-reconfiguration-solution)

> Bài của nhà cung cấp về lỗi trong sản phẩm của họ; không có số đo.

## Bối cảnh
Trong Redpanda, mỗi partition là một nhóm Raft riêng. Thêm máy, bớt máy hay cân bằng dữ liệu đều phải đổi thành viên của nhóm. Khi việc cân bằng trở thành tự động và liên tục, việc đổi này xảy ra suốt, nên nó phải an toàn như lúc bình thường.

Không thể chỉ báo cho leader danh sách mới: nhóm mới có thể tự chạy leader election mà không biết nhóm cũ, và mất dữ liệu. Raft giải bằng **joint consensus**: trong lúc chuyển, cả nhóm cũ lẫn nhóm mới đều phải đạt đa số.

Redpanda thêm khái niệm **learner**: node mới nhận log nhưng chưa có phiếu, đuổi kịp rồi mới thành voter. Nhờ vậy nhóm không phải ngừng ghi để chờ node mới.

## Lỗ hổng
Đổi nhóm {1, 2, 3} thành {2, 3, 4}:
1. Vào joint consensus, node 4 là learner. Nhóm mới lúc này chỉ có hai voter: 2 và 3.
2. Đa số của hai là hai.
3. Node 2 hoặc 3 chết thì cả partition ngừng, dù vẫn còn ba máy giữ dữ liệu.

Chuyện tương tự lặp lại ở cuối, khi node 1 bị hạ xuống learner và nhóm cũ còn hai voter.

## Thay đổi chính
Quy tắc mới: danh sách voter không bao giờ nhỏ hơn replication factor.
1. Thêm node 4 làm learner ngay trong cấu hình hiện tại, chưa cần joint consensus.
2. Nó đuổi kịp thì lên voter. Nhóm có bốn voter.
3. Giờ mới vào joint consensus để bỏ node 1.
4. Node 1 xuống learner rồi rời nhóm.

Thêm trước, bớt sau, nên lúc nào cũng chịu được một lỗi.

## Cái giá
Nhiều bước hơn, và có lúc phải giữ bốn bản dữ liệu.

## Bài học cho SWE
- Khi thay thành viên của một nhóm quorum thì thêm trước rồi mới bớt (vì bớt trước tạo một khoảng không chịu nổi lỗi nào).
- Khi tự động hoá một thao tác hiếm thì xét lại các khoảng yếu của nó (vì chạy liên tục thì khoảng đó sẽ gặp lỗi thật).

## Liên quan
- [[consensus-va-consistency]] · [[failover-va-replica]]
- [[redpanda-2026-kafka-compaction-lech-replica]] · [[jepsen-2022-redpanda-21-10-1]]
