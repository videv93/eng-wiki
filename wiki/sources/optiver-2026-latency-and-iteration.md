---
type: "source"
company: "Optiver"
year: 2026
year_note: "Ngày đăng 2026-07-20 (metadata trang). Ngoài sheet. Không nêu năm của từng thế hệ; tác giả kể quá trình khoảng mười năm ở thị trường châu Á–Thái Bình Dương."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://optiver.com/insights/technology-blog/designing-for-latency-and-iteration/"
tags: "HFT, trading stack generations, visual graph, compiled DSL, native code, tick-to-trade, research to production, latency vs iteration speed, simulation fidelity, APAC markets, rebuild"
concepts: ["he-thong-do-tre-thap", "nghien-cuu-dinh-luong-va-backtest"]
fulltext: true
---
# Designing for latency and iteration

**[[optiver]] · 2026 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://optiver.com/insights/technology-blog/designing-for-latency-and-iteration/)

> Bài của một trưởng nhóm ở Optiver Thượng Hải, không có số liệu (kết quả "theo chính sách công bố"). Ghi "theo Optiver".

## Bối cảnh
- Thuật toán HFT biến dữ liệu thị trường live và model thành lệnh, rất nhanh, và phải đi cùng nghiên cứu, risk và mọi thứ đổi theo khi có ý tưởng mới.
- Theo tác giả, latency và tốc độ thử ý tưởng kéo nhau: stack dễ thử nghiệm thì mọc thêm tầng; stack tối giản thì làm chậm nghiên cứu. Giao dịch ngày càng hệ thống hoá và dựa vào model nên bottleneck mới đến thường hơn.

## Thay đổi chính (ba thế hệ)
1. **Đồ thị trực quan:** trader ghép logic trong đồ thị lớn. Dễ đọc, ra ý tưởng nhanh; nhưng đồ thị thành rừng, ý tưởng mới cần sửa nền tảng mới diễn đạt được, chạy tất cả trên đường live quá nặng; latency không cạnh tranh.
2. **Biên dịch:** định giá viết bằng ngôn ngữ cấp cao, biên dịch thành code production chạy trong runtime mỏng. Mở đường cho ML trong nghiên cứu và production, latency vào một dải nhanh hơn hẳn. Nhưng compiler thành bottleneck: build chậm, giữ compiler vừa đủ biểu đạt vừa đủ nhanh ngốn công ngày càng nhiều; ranh giới tổ chức giữa trading (bề mặt chiến lược) và engineering (runtime).
3. **Native end-to-end:** gộp các tầng giữa lúc dữ liệu thị trường tới và lúc lệnh đi; giữ đường tick-to-trade nhanh trong khi cho researcher/trader abstraction gần như không tốn chi phí runtime. Cốt lõi là quyết định độ phức tạp được phép nằm ở đâu, và giữ mô phỏng trung thực với production để nghiên cứu không "chạy được" theo cách production không lặp lại được.

## Vì sao
- Theo tác giả, stack lớn hiếm khi chết vì một bug mà vì ràng buộc tích tụ: abstraction giúp scale năm đầu thành thuế năm thứ năm.
- Kết quả triển khai sớm: các chỉ số quan trọng cải thiện (không công bố số); latency và tốc độ nghiên cứu "thôi đánh nhau" khi stack dễ đổi an toàn hơn. Ranh giới developer/researcher mờ đi, tính năng mới cần sở hữu chung.

## Bài học cho SWE
- Coi chi phí lặp (thời gian từ ý tưởng tới production) là đầu vào thiết kế ngang latency.
- Một tầng biên dịch/DSL giúp tách người viết logic khỏi runtime, nhưng chính nó có thể thành sản phẩm phải nuôi.
- Viết lại từ đầu có lý khi bottleneck đã nằm ở chính thiết kế, không ở một chỗ tối ưu được.

## Liên quan
- [[janestreet-2026-flex-model-feature-engineering]] (cũng bỏ monolith tín hiệu để cùng code chạy lịch sử và live) · [[optiver-2025-research-at-scale]] · [[optiver-2026-market-data-deep-learning]]
- [[he-thong-do-tre-thap]] · [[nghien-cuu-dinh-luong-va-backtest]]
