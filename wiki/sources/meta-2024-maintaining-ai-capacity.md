---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-06-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/06/12/production-engineering/maintaining-large-scale-ai-capacity-meta/"
tags: "AI training cluster, Maintenance train, Maintenance domain, Gradual rollout, OpsPlanner, Firmware upgrade, Capacity guarantee, CUDA"
concepts: ["tu-dong-hoa-van-hanh", "deploy-va-release-an-toan", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Maintaining large-scale AI capacity at Meta (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2024/06/12/production-engineering/maintaining-large-scale-ai-capacity-meta/)

> Số liệu là theo Meta, năm 2024.

## Bối cảnh
- Hàng chục AI cluster, dự kiến lên 600.000 GPU trong năm tới, chạy hàng nghìn job mỗi ngày. Job GenAI trải trên hàng nghìn host phải sync với nhau, nên một host hơi chậm cũng làm hỏng cả job.
- Có hơn 30 loại maintenance, hơn 50 component cần update và hàng nghìn task gây gián đoạn mỗi ngày. Nhiều job chạy online hoặc có hạn chót, nên không thể rút nhiều capacity một lúc.
- Cluster nhỏ upgrade mọi thứ trong một maintenance window được; ở quy mô của Meta thì cách đó rủi ro và không khả thi.

## Thay đổi chính
1. **Maintenance train** lấy một nhóm nhỏ server ra khỏi production, áp mọi upgrade đang chờ rồi trả lại, và cam kết đi hết fleet trong thời gian cố định.
2. **Host stack được upgrade dần, job stack thì giữ nhất quán**: driver và firmware (cài mất hàng giờ hoặc phải reboot) đổi dần theo từng phần cluster; còn container của job, gồm cả thư viện CUDA, luôn giống nhau trên mọi host.
3. **Kích thước maintenance domain** (phần trăm capacity rút ra mỗi lần) được chọn cùng các team AI, cân giữa chi phí gián đoạn job và capacity mất trong lúc bảo trì.
4. **OpsPlanner** gom mọi việc gây gián đoạn: serialize các thao tác có phạm vi chồng nhau, đưa host ra và vào production, chỉ trả host về khi đủ upgrade, giữ buffer cho bảo trì và hỏng hóc; khoảng một triệu thao tác mỗi ngày.
5. **Lớp an toàn**: train tự dừng khi hết buffer, upgrade lỗi bị tự gỡ khỏi train, upgrade đi qua các phase rollout, có emergency train khi cần sửa gấp.

## Vì sao
- Train bảo đảm mọi capacity trừ một maintenance domain luôn chạy, nên capacity dự đoán được; đây là điều bắt buộc với capacity cho training online và định kỳ.
- Thành phần cấp thấp cần reboot thì phải đổi dần, còn thành phần trong container restart được ngay; tách hai lớp này cho phép rollout dần mà job vẫn thấy một stack thống nhất.
- Job AI chịu chi phí gián đoạn cao, nên chỉnh kích thước domain giảm overhead bảo trì cho AI capacity.
- Cái giá theo bài: luôn có nhiều upgrade chồng nhau, nên phải test kỹ mọi lớp thấp, monitor riêng và làm chặt với vendor.

## Bài học cho SWE
- Khi fleet quá lớn để upgrade một lần, hãy bảo đảm các component tương thích với nhau rồi rollout cuốn chiếu theo domain nhỏ, vì như vậy capacity còn lại luôn biết trước.
- Khi job nhạy với khác biệt phần mềm giữa các host, tách phần đóng gói theo job (luôn nhất quán) khỏi phần theo host (đổi dần), vì chỉ phần cấp thấp cần reboot.
- Khi nhiều team cùng cần rút host, đưa mọi thao tác qua một orchestrator biết serialize và giữ buffer, vì thao tác chồng nhau dễ deadlock.

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[deploy-va-release-an-toan]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2024-genai-infrastructure]] · [[meta-2025-do-tin-cay-phan-cung-ai]] · [[meta-2020-hardware-remediation]]
