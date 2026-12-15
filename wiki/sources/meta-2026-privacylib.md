---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-10-27 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2026/10/27/security/privacylib/"
tags: "PrivacyLib, Policy Zones, Privacy Probes, Purpose limitation, AgentLib, Safe rollout, Logger"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# PrivacyLib: privacy control tại ranh giới truy cập dữ liệu (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/10/27/security/privacylib/)

> Theo Meta, 2026. Quy mô (hàng trăm hệ thống, hàng tỉ check mỗi giây) là của Meta.

## Bối cảnh
Trước PrivacyLib, mỗi yêu cầu privacy mới phải được tích hợp riêng vào client của từng data system, và triển khai qua nhiều hệ thống mất hàng tháng. Yêu cầu mới (purpose limitation, data flow discovery) cần cùng một bộ năng lực: phủ nhiều hệ thống, deploy trong vài tuần, chạy trên mỗi lần truy cập mà không thành bottleneck. Quy mô: hơn một trăm library truy cập dữ liệu, hàng nghìn production service, hàng triệu asset mỗi ngày, hàng tỉ check mỗi giây (2026).

## Thay đổi chính
PrivacyLib là một library chạy trong client của hàng trăm data và processing system, tách "tích hợp hệ thống" khỏi "cài yêu cầu": mỗi hệ thống tích hợp một lần, yêu cầu mới cắm vào dưới dạng module. Enforcing module có thể chặn truy cập (Policy Zones cho purpose limitation); observing module chỉ ghi lại (Privacy Probes thu tín hiệu runtime cho data flow discovery). Mỗi tích hợp ánh xạ điểm truy cập của hệ thống sang năm operation chung: read, write, RPC, request entry, inline execution; nên bật thêm module trên hệ đã tích hợp chỉ mất vài ngày.
Ba thách thức và cách xử lý:
1. Coverage: tích hợp ở typed client library (đủ request context) và ở ranh giới network thấp hơn cho các đường RPC còn lại.
2. Scale: compile yêu cầu thành dạng đơn giản nhất lúc build, trả lời phần lớn check từ cache trong process để không gọi network.
3. Reliability: enforcement deploy theo pipeline của chính service sở hữu, nên không dùng đến rollback toàn fleet.

Ví dụ messaging metadata: Logger gọi PrivacyLib trước khi ghi record; Policy Zones từ chối write nếu context không phải mục đích được phép hoặc destination thiếu annotation `MESSAGING_TRAFFIC_METADATA`. Annotation khai báo một lần ở `LoggerConfig` của destination, rồi code generation đẩy sang artifact PrivacyLib. Module mới đi theo `rollingOut()` với runtime control tăng từ 0 đến 100%, theo dõi denial, error, latency, rồi mới sang `enabled()`.

## Vì sao
Mỗi thay đổi annotation hay module có cách kiểm riêng: thay đổi annotation được mô phỏng trước khi release (nếu luồng đổi bất ngờ thì giữ artifact lại), module lỗi thì hạ phần trăm rollout mà không rebuild.

## Cho AI agent
Agent truy cập dữ liệu động, nên Meta dựng AgentLib: gắn mỗi tool call với agent session và truyền context xuống downstream. Agent Observability module ghi session, tool call, destination; Policy Zones dùng lại không sửa vì cùng input, và khi chặn thì kết quả đi ngược về môi trường agent.

## Cái giá
Bài kể incident: một config không hợp lệ làm crash process trên cả fleet, vi phạm nguyên tắc rollout an toàn; annotation compile được vẫn đổi quyết định truy cập và gây lỗi sản phẩm. Service cũ phải deploy bản có năng lực mới, nên cần inventory và tracking.

## Bài học cho SWE
- Khi cùng yêu cầu phải enforce ở nhiều hệ thống thì tích hợp một lần và đưa yêu cầu vào dạng module (vì mỗi yêu cầu mới khỏi cần làm lại từng hệ thống).
- Khi logic chặn nằm trên hot path của hệ thống quan trọng thì cho thay đổi có simulation và rollout theo phần trăm (vì service owner chỉ tin khi thấy tác động trên traffic của mình).

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[nen-tang-noi-bo-cho-service]]
- [[meta-2024-privacy-aware-infrastructure]] · [[meta-2025-scaling-privacy-infrastructure-for-genai-product-innovation]]
