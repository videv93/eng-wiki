---
type: "source"
company: "Uber"
year: 2023
year_note: "Trang không ghi ngày; năm lấy từ kết quả tìm kiếm về bài này."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/optimizing-hdfs-with-datanode-local-cache/"
tags: "HDFS, DataNode, SSD cache, Alluxio, Cache admission"
concepts: ["object-storage-va-file-system", "cache-va-invalidation", "chi-phi-ha-tang"]
fulltext: true
---
# Đĩa to hơn nhưng không nhanh hơn: một SSD nhỏ gánh 60% lượt đọc (Uber, 2023)

**[[uber]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/optimizing-hdfs-with-datanode-local-cache/)

> Số liệu là theo Uber; họ nói rõ kết quả tuỳ nhiều vào kiểu traffic của cluster.

## Bối cảnh
Uber muốn thay đĩa 4 TB bằng đĩa từ 16 TB trong HDFS, tiết kiệm hàng chục triệu USD mỗi năm. Dung lượng mỗi đĩa tăng 2–4 lần nhưng bandwidth thì không, nên đọc chậm bắt đầu nhiều lên.

Trace 20 giờ từ các cluster bận cho thấy lối ra: gần như toàn đọc, dưới 20% block được đụng tới, và trong một giờ, **10.000 block hot nhất nhận khoảng 90% lượt đọc**. Chừng đó vừa một SSD 4 TB.

## Thay đổi chính
Cache chỉ đọc nằm ngay trong tiến trình DataNode, dùng thư viện Alluxio. NameNode và client không biết nó tồn tại.

Một lần đọc:
1. DataNode xem block có trong cache không.
2. Không có thì hỏi bộ lọc: block này được đọc quá X lần trong Y phút gần đây chưa. Bộ lọc đếm theo từng xô một phút.
3. Chưa đủ thì đọc thẳng từ đĩa. Đủ thì nạp vào SSD, theo trang 1 MB.
4. Cache lỗi ở bất kỳ đâu thì quay về read path thường.

SSD chưa tới 1% dung lượng máy, nên bộ lọc quan trọng hơn cache: cho vào bừa thì vừa đẩy nhau ra liên tục vừa làm mòn SSD. Việc đọc của balancer, quét kiểm tra và phục hồi bị loại hẳn, vì không ai đọc lại.

## Giữ cho đúng
- Block và file checksum của nó luôn cùng lấy từ cache hoặc cùng lấy từ đĩa.
- Cache key gồm ID của block và số phiên bản. Append tạo phiên bản mới, người đang đọc vẫn thấy bản cũ.
- Xoá block thì phải xoá bản cache, vì compliance. DataNode giữ một bảng trong RAM; restart thì xoá sạch cache làm lại.

## Trước khi bật
Uber dò ngưỡng bằng chế độ cache giả lập, chỉ ghi metric mà không ghi đĩa. Họ replay trace đọc thật từ production, và có lệnh tắt cache trên từng node trong vài giây.

## Kết quả
Trên một máy 525 TB, SSD bằng 0,6% dung lượng nhận gần 60% lượt đọc, throughput gần gấp đôi. Block đã vào cache có 99,5% khả năng được đọc lại.

## Cái giá
Restart là mất toàn bộ cache. Thêm một read path nghĩa là thêm failure mode phải thử.

## Bài học cho SWE
- Khi cache nhỏ hơn dữ liệu hàng trăm lần thì thiết kế điều kiện được vào trước (vì hit rate và tuổi thọ SSD đều do nó quyết).
- Khi mua đĩa to hơn thì tính IOPS trên mỗi TB (vì chỗ tăng mà tốc độ đứng yên).

## Liên quan
- [[object-storage-va-file-system]] · [[cache-va-invalidation]] · [[chi-phi-ha-tang]]
- [[dropbox-2018-smr-magic-pocket]] (cũng đổi sang đĩa đặc hơn) · [[uber-2024-can-bang-hdfs-datanode]]
