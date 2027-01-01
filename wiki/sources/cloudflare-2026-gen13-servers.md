---
type: "source"
company: "Cloudflare"
year: 2026
year_note: "Ngày đăng 2026-03-23 (`datePublished`)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://blog.cloudflare.com/gen13-launch/"
tags: "CPU, L3 cache, Rust, NGINX, LuaJIT"
concepts: ["cdn-va-edge", "doi-ngon-ngu-va-runtime", "chi-phi-ha-tang"]
fulltext: true
---
# CPU gấp đôi core chỉ có ích khi phần mềm bớt cần cache (Cloudflare, 2026)

**[[cloudflare]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://blog.cloudflare.com/gen13-launch/)

> Số liệu là theo Cloudflare, 2026; bài của vendor. Nhiều số là "tối đa".

## Bối cảnh
Cloudflare chọn CPU cho thế hệ server thứ 13 ở edge. CPU mới có 192 core, gấp đôi bản cũ, nhưng mỗi core chỉ còn **2 MB** L3 cache thay vì 12 MB.

Phần mềm xử lý request lúc đó là FL1, viết bằng NGINX và LuaJIT, lại dựa nhiều vào cache. Lấy dữ liệu từ L3 mất khoảng 50 chu kỳ, từ DRAM mất hơn 350.

## Đo trước khi chọn
| So với thế hệ 12 | FL1 trên CPU mới | FL2 trên CPU mới |
|---|---|---|
| Throughput | +62% | +100% |
| Latency khi CPU cao | tăng hơn 50%, không chấp nhận được | phần tăng thêm giảm 70%, nằm trong SLA |

Với FL1, càng đẩy CPU lên cao thì các core càng tranh cache, latency càng xấu.

## Hai hướng sửa
**Chỉnh phần cứng:** đổi prefetcher gần như không ăn thua. Thêm worker thì tăng throughput nhưng lấy tài nguyên của service khác. Tốt nhất là dành riêng cả một CCD (nhóm core dùng chung L3) cho FL1, nhưng vẫn chỉ được mức khiêm tốn.

**Đổi phần mềm:** FL2 là bản viết lại bằng Rust, vốn đã làm từ trước vì an toàn bộ nhớ và tốc độ phát triển. Nó truy cập bộ nhớ gọn hơn và cấp phát ít hơn, nên không cần L3 lớn. Mỗi phần trăm CPU phục vụ thêm 50% request, và throughput tăng theo số core.

## Kết quả
Thế hệ 13 dùng bản 192 core: throughput tối đa gấp đôi, hiệu suất trên mỗi watt tốt hơn tối đa 50%, mỗi rack làm được hơn 60% với cùng mức điện.

## Cái giá
Lợi ích này đến từ việc thay 15 năm code NGINX và LuaJIT; bài không nêu công sức viết lại. Nếu chưa có FL2, lựa chọn chỉ còn là chịu latency hoặc bỏ phần throughput.

## Bài học cho SWE
- Khi chọn CPU thì chạy workload thật và xem cache miss ở mức tải cao (vì số core không cho biết phần mềm có dùng hết được không).
- Khi thêm core mà latency xấu đi thì xem lại cách dùng bộ nhớ trước khi chỉnh phần cứng (vì ở đây phần mềm cho lợi lớn hơn hẳn).

## Liên quan
- [[cdn-va-edge]]
- [[doi-ngon-ngu-va-runtime]] · [[chi-phi-ha-tang]]
- [[fastly-2026-gini-edge-capacity]] (CPU ở edge phụ thuộc dạng traffic) · [[cloudflare-2025-outage-18-11-feature-file]]
