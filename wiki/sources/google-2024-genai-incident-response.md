---
type: "source"
company: "Google"
year: 2024
year_note: "Tháng 4/2024 theo URL bài (security.googleblog.com/2024/04)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://security.googleblog.com/2024/04/accelerating-incident-response-using.html"
tags: "Incident response, security incident, LLM summary, prompt engineering, input tagging, human in the loop, privacy, executive update"
concepts: ["coding-agent-trong-engineering", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# Accelerating incident response using generative AI

**[[google]] · 2024 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://security.googleblog.com/2024/04/accelerating-incident-response-using.html)

> Số liệu là theo Google (2024), đo trong đội Detection & Response.

## Bối cảnh
- Incident security và privacy ở Google phải được tóm tắt cho nhiều đối tượng (executive, lead, đội đối tác). Theo ước tính của Google, một bản tóm tắt kỹ mất gần một giờ, bản phức tạp mất vài giờ.
- Dữ liệu incident lộn xộn: text tự do, log, ảnh, link, timeline, code; lại chứa dữ liệu mật và đặc quyền.

## Thay đổi chính
- **Không lưu gì:** mọi component của pipeline (UI, LLM, xử lý output) tắt logging; input và output không dùng để train lại. Chất lượng theo dõi bằng metric.
- **Gắn tag cho input trước khi gửi:** thay đoạn code và log dài bằng tag tự đóng (`<Code Section/>`, `<Logs/>`) để giữ cấu trúc, tiết kiệm token và giảm hallucination; thêm tag `<Title>`, `<Impact>`, `<Mitigation History>`... khớp template truyền thông incident, nên prompt gọi được "tóm tắt `<Security Incident>`".
- **Prompt qua ba vòng:**
  1. Prompt ngắn: tóm tắt quá dài, thiếu impact và mitigation, lẫn dữ liệu thừa từ email, không biết đâu là tin mới nhất.
  2. Prompt chi tiết (ngắn gọn, nêu thế nào là tóm tắt tốt): vẫn lệch định dạng, quên hướng dẫn, đôi khi kết luận từ giả thuyết.
  3. Thêm hai bản tóm tắt do người viết làm ví dụ, tag `<Good Summary>`, bảo model vào thẳng nội dung.
- **Người luôn duyệt:** UI có nút "Generate Summary" điền sẵn bản nháp; người chấp nhận, sửa rồi chấp nhận, hoặc bỏ.
- **Chặn bằng code:** input dưới 200 token thì không gọi LLM, vì khi input nhỏ so với prompt model bịa gần hết.

## Vì sao
- Thí nghiệm mù 50 bản người viết với 50 bản LLM: bản LLM phủ đủ ý chính và được chấm cao hơn 10%. Trên 300 mẫu, thời gian viết nháp giảm 51%.
- Mở rộng sang executive update (nhiều mục, cấu trúc cố định): thời gian của Incident Commander giảm 53%, chất lượng ít nhất ngang người viết.
- Google nêu cả rủi ro phía người: người đọc hiểu sai câu do LLM viết, nên vẫn cần trách nhiệm của người duyệt và theo dõi phản hồi.

## Bài học cho SWE
- Khi đưa dữ liệu vận hành vào LLM thì cấu trúc hoá input bằng tag khớp template đầu ra và thay khối log/code dài bằng placeholder, vì Google thấy cách này vừa tiết kiệm token vừa giảm hallucination.
- Khi biết điều kiện model hay bịa (input quá ngắn so với prompt) thì chặn bằng một luật trong code, không dựa vào prompt.

## Liên quan
- [[coding-agent-trong-engineering]] · [[xu-ly-su-co-va-on-call]]
- [[meta-2024-ai-incident-response]] (cùng năm: LLM xếp hạng code change nghi gây incident)
