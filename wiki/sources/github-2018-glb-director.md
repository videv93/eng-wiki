---
type: "source"
company: "GitHub"
year: 2018
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://github.blog/engineering/infrastructure/glb-director-open-source-load-balancer/"
tags: "L4 load balancer, ECMP, Rendezvous hashing, DPDK, Connection draining"
concepts: ["service-mesh-va-load-balancing", "failover-va-replica"]
fulltext: true
---
# GLB Director: load balancer không giữ state, packet được thử lần hai (GitHub, 2018)

**[[github]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://github.blog/engineering/infrastructure/glb-director-open-source-load-balancer/)

> Theo GitHub, 2018.

## Bối cảnh
GitHub muốn nhiều server cùng phục vụ một địa chỉ IP, trên hardware bình thường. Router làm được bằng ECMP: hash từng packet để chọn server. Nhưng router không biết packet thuộc kết nối nào. Thêm server thứ ba thì khoảng 1/3 kết nối đang chạy bị chuyển sang máy không biết chúng, và đứt.

Cách quen thuộc là thêm một layer "director" dùng LVS để nhớ kết nối nào thuộc proxy nào. Khi đó state phải lưu hai lần, và phải sync giữa các director. Director mới vào mà chưa kịp nhận state thì vẫn chọn sai.

## Ý tưởng
Proxy vốn đã biết kết nối nào là của mình, vì kernel Linux giữ trạng thái TCP. Vậy director không cần nhớ gì. Nó chỉ cần gửi kèm **địa chỉ của proxy thứ hai**.

1. Director hash packet vào một bảng 65.000 dòng. Mỗi dòng có một proxy chính và một proxy phụ.
2. Director bọc packet trong UDP (GUE), ghi địa chỉ proxy phụ vào header, gửi tới proxy chính.
3. Proxy chính nhận nếu đó là kết nối mới hoặc kết nối của mình.
4. Nếu không, module iptables chuyển packet sang proxy phụ.
5. Proxy trả lời thẳng cho client, không qua director.

Mọi director tự tính ra **cùng một bảng** bằng rendezvous hashing: với mỗi dòng, hash từng server rồi lấy hai server đứng đầu. Thêm hay bớt server không đổi thứ tự của các server còn lại.

## Rút một proxy ra
Đổi chỗ chính và phụ ở mọi dòng có proxy đó. Kết nối mới vào máy kia, kết nối cũ được chuyển về máy đang rút cho tới khi xong. Health check hỏng cũng làm đúng như vậy, nên báo nhầm cũng không làm đứt kết nối nào.

## Vì sao là UDP
Họ thử nhét dữ liệu vào IP Options. Router đẩy loại packet đó sang xử lý bằng phần mềm, tốc độ rơi từ hàng triệu xuống hàng nghìn packet mỗi giây. UDP thì router coi là traffic thường, và NIC chia được ra nhiều queue.

## Cái giá
Mỗi lúc chỉ được có **một** proxy đang rút hoặc đang vào, vì mỗi dòng chỉ có hai chỗ. Rút xong mất bao lâu tuỳ vào kết nối dài nhất cần giữ.

## Bài học cho SWE
- Khi định sao chép state sang layer khác thì hỏi ai đã có sẵn nó (vì chuyển tiếp tới người biết rẻ hơn giữ hai bản khớp nhau).
- Khi health check hỏng thì hạ ưu tiên thay vì cắt hẳn (vì báo nhầm sẽ không gây hại).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[failover-va-replica]]
- [[alibaba-2018-slb-dpdk]] · [[meta-2018-katran-l4-load-balancer]] · [[booking-2017-troubleshooting-dlb]]
