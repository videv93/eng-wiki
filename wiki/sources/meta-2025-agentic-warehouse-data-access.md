---
type: "source"
company: "Meta"
year: 2025
year_note: "Bài đăng 2025-08-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 80)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/"
tags: "AI agents, Data access, Data warehouse, RBAC, Multi-agent, Human-in-the-loop, Data-user agent, Data-owner agent"
concepts: ["xac-thuc-va-phan-quyen", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# AI agent cho data access và security trong data warehouse (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/)

> Số liệu là theo Meta, năm 2025 (bài không nêu số đo).

## Bối cảnh
- Meta tổ chức data warehouse theo cấu trúc phân cấp: table ở lá, pipeline tạo ra và dashboard dùng, rồi on-call, team và tổ chức quản lý các asset; dùng role-based access control (RBAC) mô hình hoá nhu cầu nghiệp vụ theo phân cấp đó.
- Khi analytics theo luật, đồ thị dữ liệu bị chia nhỏ và quyết định truy cập mang tính cục bộ. AI làm người và agent làm việc xuyên nhiều vùng của đồ thị, khiến việc xin và cấp quyền phức tạp và chậm hơn.

## Thay đổi chính
Meta mô hình hoá giải pháp thành **hệ thống đa agent**, tách có chủ ý hai phía:
1. **Data-user agent** gồm ba sub-agent do một triage agent điều phối: gợi ý phương án thay thế (table ít hạn chế hơn, viết lại query chỉ dùng cột không bị hạn chế), hỗ trợ khám phá dữ liệu rủi ro thấp theo ngữ cảnh task, và soạn yêu cầu quyền rồi thương lượng với agent phía chủ dữ liệu.
2. **Data-owner agent** gồm nhiều sub-agent, trong đó có sub-agent cho security operations, giúp chủ dữ liệu quản lý quyền.
3. Hai agent hợp tác khi cả hai bên cùng tham gia. Hiện vẫn có **human-in-the-loop** để giám sát.

## Vì sao
- Tách agent theo vai trò để phân rã bài toán, mỗi agent có trọng tâm riêng.
- LLM tổng hợp được tri thức bộ lạc (tribal knowledge) về table thay thế và cách query, vốn bị giấu và không thể truyền ở quy mô lớn.
- Theo Meta, hệ thống ban đầu thiết kế cho con người, nên cần phát triển cho cả agent.
- Cái giá: bài không nêu số đo hiệu quả; human-in-the-loop còn bắt buộc và bài mong đợi các sub-agent tự chủ hơn theo thời gian.

## Bài học cho SWE
- Khi quyền truy cập dữ liệu phức tạp hơn khả năng người xử lý, tách agent theo vai trò (người dùng, chủ dữ liệu) và để chúng thương lượng (vì mỗi bên có mục tiêu khác nhau).
- Khi giao quyết định phân quyền cho agent, giữ người trong vòng lặp đến khi có đủ bằng chứng (vì cấp quyền sai gây rủi ro về bảo mật).

## Liên quan
- [[xac-thuc-va-phan-quyen]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2025-data-understanding-pai]] · [[meta-2025-drp-root-cause]]
