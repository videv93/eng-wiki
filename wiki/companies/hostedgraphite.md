---
type: "company"
name: "Hosted Graphite"
years: "2020–2020"
sources: 1
---
# Hosted Graphite

## Mạch tiến hoá
Dịch vụ monitoring dựa trên Graphite. Nguồn duy nhất trong wiki (2020) kể một lỗi gRPC khiến deadline không có tác dụng khi mất network [[hostedgraphite-2020-grpc-deadline]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2020 | 2. Tăng trưởng | Keepalive và `TCP_USER_TIMEOUT` để gRPC không treo khi mất network. | [[hostedgraphite-2020-grpc-deadline]] |

## Concept liên quan
- [[rpc-va-schema-evolution]]
- [[su-co-va-postmortem]]
- [[timeout-va-tail-latency]]
- [[transport-protocol]]
