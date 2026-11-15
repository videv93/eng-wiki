---
type: "source"
company: "Meta"
year: 2009
year_note: "Ngày đăng 2009-12-16 (trong URL); đo trong mùa hè 2009. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chi phí & hiệu năng"
url: "https://engineering.fb.com/2009/12/16/core-infra/real-world-web-application-benchmarking/"
tags: "Dyno, Capacity test, Production traffic, Contention-induced latency, Run queue, Nehalem, Harpertown, Performance per watt, SPECjbb"
concepts: ["load-test-va-capacity", "chi-phi-ha-tang"]
fulltext: true
---
# Real-World Web Application Benchmarking (2009)

**[[meta]] · 2009 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2009/12/16/core-infra/real-world-web-application-benchmarking/)

> Số liệu là "theo Facebook", đo mùa hè 2009 trên một loại workload production.

## Bối cảnh
- Để dự báo capacity và chi phí, phải đo hardware theo ba thứ: throughput tối đa, giá mua và chi phí vận hành. Facebook cho rằng benchmark chuẩn kiểu SPEC không chắc phản ánh ứng dụng của họ.
- Web node (PHP, C++) làm phần lớn việc gộp dữ liệu và render trang, nên chiếm nhiều server nhất. Một request có thể gọi memcache hàng trăm lần qua UDP, vài call TCP tới database, có thể thêm search.

## Thay đổi chính
- **Dyno** đo request duration theo request rate trên traffic production thật:
  1. Chia hai nhóm server: control giữ stack hiện tại, test chỉ đổi đúng một thành phần (CPU, kernel, thư viện, web server...).
  2. Load balancer đẩy cùng loại traffic production vào hai nhóm, tăng dần từ rate thấp lên cao.
  3. Nếu các service phía sau không quá tải, phần duration tăng thêm là do tranh chấp CPU và memory. Khi phần đó vượt 100 ms thì coi server đã 100% utilization; rate tại điểm đó là throughput tối đa.
  4. Duration trung bình dao động, nên đo thêm thời gian request chờ trong run queue của kernel (qua taskstats). Vài chục server trong vài giờ cho sai số dưới 1%.
- **Kết quả Nehalem so với Harpertown:** RPS tăng 62% (tắt HyperThreading chỉ còn 40%), gần với con số SPECjbb2005 của Intel (64%); các benchmark SPEC khác báo 74–154%. Performance per watt tốt hơn 44%.

## Vì sao
- Giới hạn chính của throughput là tranh chấp memory: mỗi request cấp phát khoảng 25 MB, nên platform có memory latency thấp hơn (DDR2 rồi DDR3, memory controller trong CPU) tăng RPS rõ.
- Data center có lượng điện cố định, nên performance per watt mới quyết định capacity của cluster. Facebook chọn CPU dòng "L" điện áp thấp thay vì dòng "E" xung cao nhất: tiết kiệm 20 W mỗi CPU đáng hơn 270 MHz.
- Bài không nêu Dyno phân biệt thế nào khi chính service phía sau quá tải, ngoài giả định "không quá tải".

## Bài học cho SWE
- Khi chọn hardware cho fleet, đo bằng traffic thật với nhóm control và nhóm chỉ đổi một thành phần, rồi tính theo performance per watt, vì benchmark tổng hợp lệch theo workload và điện mới là giới hạn của data center.

## Liên quan
- [[load-test-va-capacity]] · [[chi-phi-ha-tang]]
- [[meta-2009-xhproflive]] · [[meta-2011-open-compute-server]]
