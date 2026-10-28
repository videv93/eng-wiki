---
type: "source"
company: "Zillow"
year: 2025
year_note: "datePublished 2025-07-30 trong bản Wayback (2025). Ngoài sheet; tìm qua Wayback CDX của zillow.com/tech/."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://www.zillow.com/tech/designing-ai-driven-user-memory-for-personalization/"
tags: "User memory, preference profiles, recency decay, affordability constraints, embeddings, raw interaction history, daily batch long-term profile, near-real-time short-term state, Online Data Platform, CCPA"
concepts: ["nen-tang-ml", "stream-processing"]
fulltext: true
---
# Designing AI-Driven User Memory for Personalization

**[[zillow]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.zillow.com/tech/designing-ai-driven-user-memory-for-personalization/)

## Bối cảnh
- Người tìm nhà đổi ý theo tuần: xem condo ở Seattle, ba tuần sau lưu townhouse ở bang khác. Hệ cá nhân hoá tĩnh không theo kịp.

## Thay đổi chính
"User memory" gồm nhiều lớp:
- **Preference profile**: xác suất người dùng thích từng giá trị (khoảng giá, số phòng ngủ, ZIP, loại nhà), làm feature cho mô hình gợi ý.
- **Trọng số theo độ gần**: decay theo thời gian, chỉnh được để tạo cả profile ngắn hạn lẫn dài hạn, hiện dùng song song ở các bề mặt khác nhau.
- **Ràng buộc**: khả năng chi trả (mô hình quantile), độ rộng dung sai giá.
- **Embedding** cho sở thích khó mô tả bằng thuộc tính (kiểu tường, loại cây).
- **Lịch sử tương tác thô** có timestamp cho tính năng cần lặp lại chính xác (nhà vừa xem).

Hạ tầng hai lớp:
- **Batch hằng ngày** cho profile dài hạn (sở thích dài hạn đổi chậm, dùng được thuật toán phức tạp hơn).
- **Gần realtime**: ingest xem, lưu, tìm, đổi bộ lọc và cập nhật trạng thái trong **vài giây** qua bảng Online Data Platform, mô hình nhẹ trong phiên, trigger theo sự kiện.
- Hai đường xử lý riêng nhưng **cùng logic mô hình với tham số khác**, và được tiêu thụ cùng lúc ở hệ phía sau. Tuân thủ CCPA và tuỳ chọn dữ liệu của người dùng.

## Vì sao
- Sở thích dài hạn và tín hiệu ngắn hạn có tốc độ đổi khác nhau nên hợp với hai đường batch và streaming ([[stream-processing]]); gộp lại thành một "bộ nhớ" phục vụ nhiều bề mặt cá nhân hoá ([[nen-tang-ml]]).

## Bài học cho SWE
- Chọn latency xử lý theo tốc độ thay đổi của tín hiệu, không theo mốt.
- Giữ cả dữ liệu thô lẫn tóm tắt: tóm tắt cho mô hình, dữ liệu thô cho tính năng cần chính xác.

## Liên quan
- [[zillow-2022-elasticsearch-real-time-recs]] · [[zillow-2024-next-best-action]] · [[zillow-2026-foundation-user-behavior-model]]
- [[nen-tang-ml]] · [[stream-processing]]
