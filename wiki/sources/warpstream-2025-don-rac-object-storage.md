---
type: "source"
company: "WarpStream"
year: 2025
year_note: "Ngày trên trang: 9/4/2025."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.warpstream.com/blog/taking-out-the-trash-garbage-collection-of-object-storage-at-massive-scale"
tags: "Garbage collection, Object storage, Compaction, Reconciliation, Orphan file"
concepts: ["object-storage-va-file-system", "tach-compute-va-storage"]
fulltext: true
---
# Xoá file trên object storage: queue để nhanh, reconcile để chắc (WarpStream, 2025)

**[[warpstream]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.warpstream.com/blog/taking-out-the-trash-garbage-collection-of-object-storage-at-massive-scale)

> Bài của nhà cung cấp, kể cách làm trong sản phẩm của họ; không có số đo chi phí trước và sau.

## Bối cảnh
WarpStream đặt giao thức Kafka lên object storage: node stateless, metadata nằm trong một kho strongly consistent. Khi topic hết hạn, topic bị xoá hoặc file được compaction, file mới chỉ bị xoá **trong metadata**. Ai đó còn phải xoá nó thật.

## Hai cách hiển nhiên mà hỏng
**TTL của bucket.** Một file chứa dữ liệu nhiều topic, có topic giữ 1 giờ, có topic 90 ngày; phải đặt theo mức dài nhất. Topic kiểu compacted thì không xoá theo tuổi.

**Xoá ngay cùng lúc với metadata.** Node chết giữa hai bước thì file thành **orphan**: không ai biết tới, vẫn tính tiền. Và kể cả khi cả hai bước thành công, query vừa lấy tên file xong sẽ không tìm thấy file.

## Hai cách chạy được
**Delayed queue** nằm ngay trong kho metadata, ghi cùng transaction với lệnh xoá, chờ một lúc rồi mới xoá thật. Rẻ, nhưng một bug là đủ để lại orphan mãi mãi.

**Reconcile:** liệt kê cả bucket, file nào metadata không biết và đủ già thì xoá. Khó sai hơn nhiều, nhưng LIST và HEAD vừa chậm vừa tốn tiền, dễ chạm rate limit.

## WarpStream ghép cả hai
Họ làm reconcile trước, vì kinh nghiệm cho thấy sớm muộn cũng phải có, và bucket là của khách hàng. Request được trải đều qua các prefix để tránh rate limit. Khi khách lớn lên, vòng quét phải chạy nhanh hơn và đắt dần, nên họ thêm một queue:
1. Agent làm xong compaction thì bỏ tên file cũ vào queue **trong RAM**.
2. Một goroutine chờ đủ thời gian, hỏi lại metadata, rồi xoá.
3. Agent chết thì mất queue; vài giờ sau reconcile dọn nốt.

Queue được phép mất vì đã có lưới đỡ, nên không cần nằm trong kho metadata, thành phần đắt nhất tính theo byte. Phần lớn file nay được xoá trước khi vòng quét thấy.

## Cái giá
Khoảng chờ trước khi xoá cũng là giới hạn của disaster recovery: bản backup metadata cũ hơn khoảng đó sẽ trỏ tới file không còn.

## Bài học cho SWE
- Khi xoá ở hai hệ thì cho một vòng quét đối chiếu làm chốt cuối (vì fast path nào cũng có lúc bỏ sót).
- Khi đặt khoảng chờ trước khi xoá thì lấy theo tuổi backup muốn restore được (vì metadata cũ cần file cũ).

## Liên quan
- [[object-storage-va-file-system]] · [[tach-compute-va-storage]]
- [[warpstream-2025-chiu-su-co-region]] · [[dropbox-2026-compaction-magic-pocket]]
