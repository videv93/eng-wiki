---
type: "source"
company: "Uber"
year: 2024
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/balancing-hdfs-datanodes-in-the-uber-datalake/"
tags: "HDFS, Balancer, DataNode, Data skew, Percentile"
concepts: ["object-storage-va-file-system", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# HDFS Balancer thiếu chỗ để chuyển tới, nên đổi định nghĩa trung bình (Uber, 2024)

**[[uber]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.uber.com/us/en/blog/balancing-hdfs-datanodes-in-the-uber-datalake/)

> Số liệu là theo Uber.

## Bối cảnh
Cluster HDFS lớn nhất của Uber có hàng nghìn DataNode, và hàng nghìn node trong đó đầy gần 95%. Ghi dồn dập, tháo node để vá bảo mật và chuyển sang erasure coding làm dữ liệu lệch nhanh hơn Balancer dọn được. Node quá đầy thì chậm, dễ hỏng, và bớt đi một chỗ nhận ghi.

## Chỉnh cấu hình trước
Nâng số lượt chuyển song song, bandwidth và số thread giúp nhanh gấp 3, vẫn chưa đủ. Ép thêm trên từng node thì chính node đó chậm với request của người dùng. Muốn nhanh hơn phải có **nhiều cặp** node nguồn và đích hơn.

## Vì sao ít cặp
Balancer gốc chia node theo mức đầy trung bình: trên trung bình thì cho, dưới trung bình thì nhận. Khi cluster lệch nặng, phần lớn node ở trên trung bình và rất ít node ở dưới. Ví dụ của bài có 8 node cho và 4 node nhận, tức nhiều nhất 4 cặp.

## Thay đổi chính
1. **Mốc theo percentile.** Lấy P60 thay cho trung bình thì mốc cao lên, trong ví dụ thành 5 node cho và 7 node nhận. Percentile chỉnh được bằng cấu hình.
2. **Xếp thứ tự.** Node đầy nhất cho trước, node rỗng nhất nhận trước. Trước đây dữ liệu hay rơi vào node lưng chừng, thêm chút ghi mới là lại phải chuyển tiếp.
3. **Dồn sức khi gấp.** Có node vượt 90% thì tập trung thread vào 20% node đầy nhất.
4. **Đo số cặp.** Hơn 10 metric mới, vì trước đó không ai thấy được cặp nào hình thành ở đâu.

## Kết quả
Throughput cân bằng tăng hơn 5 lần, không còn node nào trên 90%. Nhờ vậy cluster chạy được ở mức đầy khoảng 85% thay vì 65–66%, và bỏ được Balancer chạy tay theo danh sách node cố định.

## Cái giá
Bài không nêu ảnh hưởng của việc chuyển nhanh hơn lên request đọc ghi trong lúc cân bằng.

## Bài học cho SWE
- Khi tăng song song trên từng máy đã tới giới hạn thì tìm cách để nhiều máy tham gia hơn (vì tổng throughput bằng số cặp nhân tốc độ mỗi cặp).
- Khi phân bố lệch mạnh thì đừng lấy trung bình làm mốc (vì nó để quá ít máy ở một phía).

## Liên quan
- [[object-storage-va-file-system]] · [[tu-dong-hoa-van-hanh]]
- [[linkedin-2026-hdfs-block-placement]] (tránh phải chép khi bảo trì) · [[uber-2023-hdfs-datanode-cache]]
