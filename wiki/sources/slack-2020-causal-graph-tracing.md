---
type: "source"
company: "Slack"
year: 2020
year_note: "Năm 2020 theo danh sách nguồn; bài nói hệ đã chạy production hơn một năm."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://slack.engineering/tracing-at-slack-thinking-in-causal-graphs/"
tags: "SpanEvent, Causal graph, Kafka, Presto, Honeycomb"
concepts: ["tracing-phan-tan", "observability-va-monitoring"]
fulltext: true
---
# Slack bỏ mô hình span chuẩn: mỗi span là một dòng phẳng, hỏi bằng SQL (Slack, 2020)

**[[slack]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://slack.engineering/tracing-at-slack-thinking-in-causal-graphs/)

> Số liệu là theo Slack, 2020.

## Bối cảnh
Một kênh hơn trăm nghìn người mở chậm có thể do máy khách, network hay backend. Slack muốn tracing phủ cả client và script, và muốn chạy SQL trên dữ liệu thô chứ không chỉ xem biểu đồ của từng trace.

## Vì sao không dùng nguyên Zipkin hay Jaeger
- API của chúng xoay quanh một **request** có đầu và cuối rõ ràng. App mobile, job CI hay consumer Kafka không có hình dạng đó.
- Span thô là format nội bộ, lồng nhiều tầng. Muốn hỏi một câu phân tích phải viết chương trình Java mất nhiều ngày.

## SpanEvent
Mỗi span là một bản ghi phẳng gồm ID, ID cha, ID trace, thời điểm, thời lượng, tên và tag. Annotation cũng là một span con. Nó không ràng buộc gì thêm, nên một lệnh `curl` trong shell script cũng tạo được span. Service Go và Java vẫn dùng thư viện có sẵn, có adapter dịch sang.

## Pipeline
1. **Wallace** nhận span qua HTTP và kiểm tra. Nó chạy tách khỏi hạ tầng còn lại, để vẫn ghi được lỗi khi Slack sập.
2. **Kafka** nhận từ Wallace qua event bus nội bộ.
3. **Consumer** ghi ra hai nơi: Honeycomb, chậm dưới 5 giây, để xử lý incident; và data warehouse, chậm 2 giờ, để phân tích bằng Presto.

Slack trace 1% request của client, và 100% ở vài service ít traffic. Mỗi ngày có khoảng 310 triệu trace, 8,5 tỉ span, 2 TB. Khi cần soi một khách, một slash command bật trace toàn bộ client đó trong hai phút.

## Cái giá
- Annotation thành span con thì tốn network hơn. Slack chấp nhận để dễ ghi và dễ query.
- API thấp đẩy việc truyền context sang người viết ứng dụng.
- Trace, log và event vẫn là các hệ rời, còn trùng nhau nhiều.

## Bài học cho SWE
- Khi chọn format cho telemetry thì nghĩ tới người query trước (vì mỗi span một dòng thì ai biết SQL cũng tự trả lời được).
- Khi sampling thấp thì chừa một công tắc bật đủ cho từng khách (vì khiếu nại cụ thể hiếm khi rơi vào mẫu 1%).

## Liên quan
- [[tracing-phan-tan]] · [[observability-va-monitoring]]
- [[slack-2023-trace-thong-bao]] (dùng format này cho luồng thông báo) · [[stripe-2019-canonical-log-lines]] (cũng là dòng phẳng dễ query, nhưng không có quan hệ cha con)
