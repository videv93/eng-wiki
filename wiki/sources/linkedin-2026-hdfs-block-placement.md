---
type: "source"
company: "LinkedIn"
year: 2026
year_note: "Ngày đăng 2026-01-22 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.linkedin.com/blog/engineering/infrastructure/rethinking-hfds-block-placement-for-exabyte-scale-clusters"
tags: "HDFS, Block placement, Upgrade domain, Maintenance, Rolling upgrade"
concepts: ["data-placement-va-locality", "quan-ly-fleet-va-migrate-code", "object-storage-va-file-system"]
fulltext: true
---
# LinkedIn dời 3 exabyte để không phải copy dữ liệu mỗi lần bảo trì (LinkedIn, 2026)

**[[linkedin]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/infrastructure/rethinking-hfds-block-placement-for-exabyte-scale-clusters)

> Theo LinkedIn, 2026.

## Bối cảnh
LinkedIn giữ khoảng 5 exabyte trên HDFS, cluster lớn nhất hơn 10.000 node. Mọi node phải được vá OS trong **60 ngày**, nên ngày nào cũng có node phải tắt.

Mặc định HDFS đặt ba replica của một block trên **hai rack**: một bản ở rack này, hai bản ở rack kia. Tắt cả một rack có thể chỉ còn một bản sống, trong khi LinkedIn đòi ít nhất hai. Vì vậy trước mỗi đợt bảo trì, NameNode phải copy thêm block sang chỗ khác, mất khoảng 30 phút và làm nghẽn network. Đợt càng lớn thì copy càng nhiều.

## Thay đổi chính
Mỗi node được gắn một nhãn **upgrade domain**, cả cluster có 20 nhãn, mọi node trong một rack cùng nhãn. Ba replica phải nằm ở ba domain khác nhau. Khi đó tắt trọn một domain vẫn còn hai bản, không phải copy gì.

## Dời dữ liệu cũ
Bật luật mới một lần sẽ khiến hàng triệu block cùng di chuyển và làm hỏng job đang chạy. LinkedIn dùng một chi tiết của HDFS: node chưa có nhãn được coi là một domain riêng, nên không vi phạm luật.
1. Hệ vá OS chọn một nhóm node.
2. Nó gắn nhãn cho riêng nhóm đó rồi đưa vào chế độ bảo trì.
3. HDFS tự sửa các block đặt sai trong nhóm.
4. Node được vá, rồi tới nhóm sau.

Việc dời đi kèm việc vá vốn đã phải làm, nên không cộng thêm tải.

## Ghi bị chậm giữa chừng
Khi phần lớn node đã có nhãn, write latency tăng. Code gốc giả định một rack có nhiều domain, nên thử từng node trong rack của replica thứ hai để tìm chỗ cho replica thứ ba. Ở LinkedIn tất cả đều sai domain, tạo hơn 40 lần thử hỏng mỗi block. Họ viết lại để loại cả domain đã dùng ngay từ đầu.

## Kết quả
Mỗi ngày vá được khoảng 4,5% node của một cluster mà không copy dữ liệu.

## Cái giá
Luật đặt dữ liệu giờ là bản riêng, khác open source. Bài không nêu tổng thời gian dời 3 exabyte.

## Bài học cho SWE
- Khi bảo trì theo nhóm máy thì đặt replica theo chính nhóm đó (vì tắt một nhóm sẽ không đụng tới ngưỡng an toàn).
- Khi phải dời dữ liệu cũ sang luật mới thì gắn vào một quy trình đang chạy qua mọi máy (vì khỏi tạo thêm một nguồn tải).

## Liên quan
- [[object-storage-va-file-system]]
- [[data-placement-va-locality]] · [[quan-ly-fleet-va-migrate-code]]
- [[linkedin-2021-hdfs-exabyte]] (cùng hệ, phần NameNode) · [[meta-2020-workload-placement-fault-tolerance]] (rải replica theo fault domain)
