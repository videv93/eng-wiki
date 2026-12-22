---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-11-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2026/11/10/ml-applications/your-algorithm-giving-people-more-ways-to-personalize-facebook-recommendations/"
tags: "Recommendation, LLM reranker, Preference store, Cache invalidation, Retrieval, LLM judge"
concepts: ["nen-tang-ml", "cache-va-invalidation"]
fulltext: true
---
# Your Algorithm: sở thích viết bằng lời thường đi vào ranking (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/11/10/ml-applications/your-algorithm-giving-people-more-ways-to-personalize-facebook-recommendations/)

> Theo Meta, 2026. Bài không nêu số đo.

## Bối cảnh
Recommendation học từ engagement ngầm nên thích ứng chậm, ít sắc thái. Meta cho người dùng tự ghi "Interested In" và "Not Interested In" cho Facebook Feed và Reels.

## Thay đổi chính
- Một preference store duy nhất cho cả Feed và Reels: thứ hiện trên trang là thứ ranking dùng.
- Mỗi interest có bốn retrieval source riêng; mỗi request lấy một interest, rerank giãn cách và đặt trần theo ngày.
- "Not Interested In" lọc ở ranking (embedding, demotion), rồi LLM rerank, rồi ở thiết bị.
- Thêm interest thì gửi fetch phụ ngay; chặn chủ đề thì client xoá nội dung đã cache khớp cluster.
- LLM sinh profile ban đầu, kiểm mỗi lần sửa bằng model nhỏ; LLM khác làm judge để so prompt và model.

## Vì sao
Không retrieval riêng thì nội dung của sở thích mới có thể không bao giờ vào pipeline. Topic mờ nên một filter đơn luôn sót. Cái đã cache được xếp trước khi người dùng đổi ý. Reranker fine-tune chỉ trả danh sách item cần bỏ nhanh và ổn định hơn model lớn chấm từng item.

## Cái giá
Ưu tiên cân bằng hơn khối lượng: interest mới bị giới hạn để không chiếm feed.

## Bài học cho SWE
- Khi người dùng đổi preference thì invalidate cả cache ở client (vì kết quả đã tải về được tính theo ý cũ).
- Khi một filter không đủ chính xác thì xếp nhiều tầng từ rẻ tới đắt (vì embedding nhanh nhưng thô).

## Liên quan
- [[nen-tang-ml]] · [[cache-va-invalidation]]
- [[meta-2020-how-instagram-suggests-new-content]]
