---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-05-10 (trong URL), công bố tại Networking @Scale. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2016/05/10/connectivity/introducing-open-r-a-new-modular-routing-platform/"
tags: "Open/R, Routing, Link-state, OSPF, ISIS, ZeroMQ, Thrift, KV-STORE, SPF, Loop-free alternate, FIB, Terragraph, FBOSS"
concepts: ["nen-tang-noi-bo-cho-service", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Introducing Open/R — a new modular routing platform (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/05/10/connectivity/introducing-open-r-a-new-modular-routing-platform/)

> Số liệu là "theo Facebook", năm 2016. Bài giới thiệu một routing platform tự viết; phần giữ lại là lý do tự viết và cách chia module.

## Bối cảnh
- Terragraph là network không dây nhiều node cho đô thị dày, cần phục hồi nhanh khi link hỏng. Facebook cần routing cho nó.
- Cách hiển nhiên là dùng routing open source có sẵn. Theo bài, các dự án đó khó mở rộng nhanh mà vẫn bảo trì được: hầu hết viết bằng C vì hiệu năng, thiếu abstraction cấp cao và test framework tốt. Quy trình chuẩn của ngành cũng chậm, vì nhiều vendor phải tương thích nhau và gánh feature legacy.

## Thay đổi chính
Open/R tổng quát hoá ý tưởng replicated state database của OSPF/ISIS thành một message bus; routing chỉ là một ứng dụng chạy trên đó. Message mã hoá bằng Thrift, truyền qua ZeroMQ (thường trên TCP) thay vì tự viết transport.
1. **LINK-MONITOR** phát hiện link lên/xuống qua Netlink, chạy giao thức "hello" bằng UDP multicast IPv6 link-local để xác nhận neighbor hai chiều và trao public key, rồi publish danh sách neighbor vào KV-STORE.
2. **KV-STORE** tạo mesh phân phối qua ZeroMQ (in band hoặc out of band), cho publish key-value và subscribe thay đổi; value luôn encode bằng Thrift.
3. **DECISION** đọc link và prefix của mọi node, chạy Dijkstra SPF và tính thêm loop-free alternate cho từng node, xuất routing table đầy đủ.
4. **FibAdapter** tính delta route và gửi theo batch cho **FibAgent**, một Thrift service ghi xuống hardware (ví dụ agent của FBOSS).
5. Khi link chết, **LINK-MONITOR** báo thẳng cho FIB để gỡ next-hop hỏng, không chờ DECISION chạy lại SPF; điều này chỉ được khi đích đã có đường dự phòng tính sẵn.

## Vì sao
- Network nằm hoàn toàn trong tay Facebook, nên không phải tương thích với mọi implementation hay giữ feature legacy, và áp được vòng phát triển nhanh như phần mềm thường.
- ZeroMQ nghe nặng hơn transport riêng của OSPF/ISIS, nhưng theo bài không thành vấn đề trên hardware hiện đại, đổi lại bớt công viết và test tầng thấp.
- Link-state vốn bị cho là không scale vì phải phát tán nhiều state trên kênh hạn chế. Open/R tối ưu flooding của KV-STORE, thêm exponential backoff và event dampening, và chạy ổn với network vài nghìn node.
- Độ tin cậy, theo bài, đến từ thiết kế network chia partition (lỗi không lan), phát hiện lỗi nhanh và khả năng rollout sửa lỗi nhanh. Mọi feature mới được kiểm trên emulation test-bed dựng topology lớn.

## Bài học cho SWE
- Khi giao thức cần được mở rộng liên tục, tách phần phát tán state (KV-STORE) khỏi phần tính toán (DECISION, FIB), vì ứng dụng mới như đo link utilization hay cấp MPLS label chỉ cần thêm một client của state store.
- Khi muốn phục hồi nhanh mà không tốn CPU, tính sẵn đường dự phòng và cho sự kiện cục bộ sửa thẳng bảng forwarding, vì việc tính lại toàn cục có thể chạy sau.
- Bài không nêu cái giá vận hành của việc tự giữ routing stack riêng.

## Liên quan
- [[nen-tang-noi-bo-cho-service]] · [[do-tin-cay-va-multi-region]]
- [[meta-2014-data-center-fabric]] · [[meta-2019-f16-minipack]] · [[meta-2016-netnorad]]
