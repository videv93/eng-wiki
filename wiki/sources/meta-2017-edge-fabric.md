---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-08-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2017/08/21/networking-traffic/steering-oceans-of-content-to-the-world/"
tags: "Edge Fabric, PoP, BGP, Egress traffic, Peering, Transit, BMP, Traffic engineering, Local preference, Cartographer, Microservices"
concepts: ["hot-partition-va-thundering-herd", "load-shedding-va-backpressure", "cdn-va-edge"]
fulltext: true
---
# Steering oceans of content to the world (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2017/08/21/networking-traffic/steering-oceans-of-content-to-the-world/)

> Theo Facebook, 2017 (blog tóm paper Edge Fabric). Backbone giữa data center: [[meta-2017-express-backbone]].

## Bối cảnh
- Cartographer gán user vào một PoP qua DNS; mỗi PoP nối với hàng chục tới hàng trăm network. Từ PoP, Facebook có thể đi tới user qua private peering, public peering hoặc transit, thường ưu tiên theo thứ tự đó, cấu hình tĩnh trong BGP.
- BGP không biết capacity: demand tăng nhanh, spike ngắn (sự kiện, ngày lễ) hay link hỏng làm interface quá tải, nhưng quyết định của BGP không đổi. BGP cũng không biết performance, chỉ dựa vào heuristic như path length.

## Thay đổi chính
Facebook bắt đầu làm Edge Fabric năm 2013, gồm vài microservice loose coupling, chạy production nhiều năm trước bài. Mỗi PoP:
1. BMP collector và traffic collector gom mọi route tới từng đích, route BGP sẽ chọn nếu không can thiệp, traffic theo prefix và capacity của từng interface egress.
2. Allocator mô phỏng BGP path selection để dự báo utilization của từng interface khi không có override.
3. Mỗi 30 giây, với interface dự báo quá tải, allocator chọn từng cặp ⟨prefix, route thay thế⟩ theo một chuỗi quy tắc, chuyển toàn bộ traffic của PoP cho prefix đó sang route mới, rồi cập nhật dự báo.
4. BGP Injector giữ session BGP với mọi router trong PoP, announce override với local preference rất cao và withdraw override không còn hợp lệ.

## Vì sao
- Edge Fabric thêm đo lường và điều khiển bên cạnh BGP, nên route đổi theo capacity thật thay vì chỉ theo policy tĩnh. Theo Facebook, thiết kế đơn giản và scale được nhờ điều khiển tập trung và dùng tính năng sẵn có của phần mềm, phần cứng vendor.
- Bài không nêu cái giá của Edge Fabric, không có số đo kết quả; phần đưa bandwidth và latency của ứng dụng vào quyết định chỉ có trong paper.

## Bài học cho SWE
- Khi giao thức routing không biết capacity của link thì giữ giao thức, thêm controller dự báo utilization và inject route có ưu tiên cao để dời traffic khỏi interface sắp quá tải (vì quyết định của BGP không đổi khi demand tăng hay capacity giảm).

## Liên quan
- [[cdn-va-edge]]
- [[hot-partition-va-thundering-herd]] · [[load-shedding-va-backpressure]]
- [[meta-2017-express-backbone]] · [[meta-2016-open-r]] · [[meta-2021-peering-automation]] · [[meta-2016-dhcplb-load-balancer]]
