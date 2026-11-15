---
type: "source"
company: "Meta"
year: 2009
year_note: "Ngày đăng 2009-04-02 (trong URL), cùng lúc open source XHProf. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 69, priority 3)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2009/04/02/production-engineering/xhproflive-continuous-function-level-performance-stats-from-production/"
tags: "XHProf, XHProfLive, PHP, Profiling, Callgraph profile, Instrumentation, Regression alert, Diff report"
concepts: ["observability-va-monitoring"]
fulltext: true
---
# XHProfLive: Continuous function-level performance stats from production (2009)

**[[meta]] · 2009 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2009/04/02/production-engineering/xhproflive-continuous-function-level-performance-stats-from-production/)

> Theo Facebook, 2009. Profiling liên tục thế hệ sau: [[meta-2025-strobelight]].

## Bối cảnh
- Web tier PHP chạy hàng tỉ request/ngày trên hàng nghìn server, code đổi thường xuyên. Cần dữ liệu performance gần realtime từ production, chỉ ra regression ở vùng code nào.

## Thay đổi chính
- **Cách hiển nhiên không đủ:** sample vài số liệu mỗi request thì phải instrument tay từng thư viện (database, memcache); regression ở code path chưa instrument thì không thấy.
- **XHProf:** profiler instrumentation tự viết cho PHP, đếm call, thời gian, CPU, memory theo function, tách theo caller/callee, có report diff và report gộp.
- **XHProfLive:** cho một phần request production chạy dưới XHProf, gộp theo thời gian, page, data center. Một bot so với lịch sử, phát alert regression kèm link diff report.

## Vì sao
- Biết `queryf()` chiếm 10% wall-time chưa đủ, phải biết ai gọi nó; profiler sampling ít overhead nhưng không cho callgraph chi tiết. Bài không nêu overhead hay tỉ lệ request được profile.

## Bài học cho SWE
- Khi regression có thể ở bất kỳ code path nào, profile mọi function trên một sample request production và tự so với lịch sử.

## Liên quan
- [[observability-va-monitoring]]
- [[meta-2025-strobelight]] · [[meta-2009-real-world-benchmarking]]
