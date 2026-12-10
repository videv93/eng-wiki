---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-02-17 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/02/17/developer-tools/fix-fast/"
tags: "Fix Fast, Regression, Shift left, Cost per developer, Meaningful action, Signal, Multisect, Ownership, NullSafe, Developer productivity"
concepts: ["ci-va-build-quy-mo-lon", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Faster, more efficient systems for finding and fixing regressions (Fix Fast) (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2021/02/17/developer-tools/fix-fast/)

> Theo Facebook, 2021. Số liệu là theo bài.

## Bối cảnh
- Mỗi ngày engineer Facebook commit hàng nghìn diff vào production, và mỗi diff có thể sinh hàng trăm signal (test, static analysis, performance log, crash dump, alarm) về regression.
- Lượng signal tăng theo số công cụ, thành nguồn phân tâm: signal quan trọng bị lẫn trong noise.
- Số liệu của Facebook: lỗi tìm trong IDE sửa trong vài phút, khi review sửa trong vài giờ, khi đã lên production mất vài ngày.

## Thay đổi chính
Facebook lập nỗ lực liên team Fix Fast (2019) để giảm công sức sửa regression:
1. Metric cost per developer (CPD): thời gian engineer sửa lỗi, mỗi giai đoạn có trọng số tăng dần (lấy từ dữ liệu nội bộ và backtest) để thưởng cho việc dịch sang trái (shift left).
2. Shift left: chọn test chạy ở từng giai đoạn bằng heuristic và ML theo capacity còn lại (mỗi ngày chạy hàng triệu test chỉ cho diff); test trong IDE trả kết quả trong vài phút, có tín hiệu test sớm hơn 90% và giảm hơn 10% lỗi sau commit.
3. Signal quality: heuristic meaningful action (task có comment người, diff đính kèm hay hành động đáng kể khác) để tìm và loại bot gây noise. Health Compass tăng tỉ lệ meaningful action 20% trong năm trước đó.
4. Attribution: task có từ ba owner trở lên mất gần 50% cycle time cho việc chuyển qua lại; nút "I'm not the right owner" kích thuật toán chọn owner kế tiếp; dịch vụ multisect tìm diff gây regression nhanh hơn ba lần.
5. Get clean, stay clean: static analysis tìm code Java chưa NullSafe, lớp sạch được gắn `@NullSafe` để chặn land khi có issue mới. File Java không NullSafe có nguy cơ NPE crash cao gấp ba.

## Vì sao
- Lỗi càng muộn càng tốn công, nên metric thưởng phát hiện sớm.
- Signal chỉ có ích khi dễ hành động: giảm noise và chuyển đúng người ngay lần đầu rút ngắn vài ngày fix time.

## Cái giá
Chạy test ở CI và production tốn nhiều capacity data center nên phải chọn test bằng heuristic. Bài không nêu tổng mức giảm thời gian fix hay giá trị CPD.

## Bài học cho SWE
- Khi nhiều nguồn signal làm engineer ngập noise thì đặt một metric thống nhất theo giai đoạn và đo meaningful action của từng nguồn (vì bot nhiều noise bị loại khỏi pipeline).
- Khi task hay bị chuyển người thì thêm nút từ chối owner nối vào thuật toán chọn owner (vì ping-pong chiếm gần 50% cycle time ở task có từ ba owner).

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[kiem-thu-do-tin-cay]]
- [[meta-2020-probabilistic-flakiness]] · [[meta-2020-health-compass-incident-tracker]]
