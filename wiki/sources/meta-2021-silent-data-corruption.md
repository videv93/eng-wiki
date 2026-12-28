---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-02-23 (trong URL). Bài tóm tắt paper, lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/02/23/data-infrastructure/silent-data-corruption/"
tags: "Silent data corruption, SDC, CPU defect, Debug, Reproducer, Fleet, Fault tolerance"
concepts: ["su-co-va-postmortem", "kiem-thu-do-tin-cay", "hardware-failure-va-data-corruption"]
fulltext: true
---
# Mitigating the effects of silent data corruption at scale (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2021/02/23/data-infrastructure/silent-data-corruption/)

> Bài ngắn tóm tắt paper. Nhận định là "theo Facebook", năm 2021.

## Bối cảnh
- Silent data corruption (SDC) là lỗi tính toán của phần cứng mà hệ thống không phát hiện, không để lại log; nó lan lên application layer và có khi mất hàng tháng để debug.

## Thay đổi chính
- **Incident mẫu:** trước khi giải nén, code kiểm kích thước file > 0. Trên một máy, phép tính này đôi khi trả 0 cho file có nội dung nên file bị bỏ qua; database phía sau thiếu file và hạ tầng query báo mất dữ liệu.
- **Thu hẹp reproducer:** từ query nhiều máy xuống workload một máy; chạy single-threaded thì lỗi hết ngẫu nhiên và chỉ xảy ra trên một core cụ thể (core 59) với một số giá trị đầu vào. Thủ phạm: `math.pow` trong Scala, Int(1.1^53) ra 0 trên core đó, còn 1.1^52 ra đúng 142.
- Đưa reproducer vào cơ chế phát hiện thì thêm nhiều máy khác bị gắn cờ.

## Vì sao
- Lỗi phụ thuộc cả core lẫn dữ liệu, giữa hàng trăm nghìn máy, nên không thể chờ tự lộ. Kết luận của bài: cần cả độ bền phần cứng, cơ chế phát hiện trong production và kiến trúc phần mềm chịu lỗi.

## Bài học cho SWE
- Khi lỗi ngẫu nhiên, giảm dần biến số (nhiều máy → một máy → một thread → một core) cho tới khi tái hiện chắc chắn.
- Kiểm tính toàn vẹn ở ranh giới dữ liệu (kích thước, EoF, checksum) thay vì tin phép tính.

## Liên quan
- [[hardware-failure-va-data-corruption]]
- [[su-co-va-postmortem]] · [[kiem-thu-do-tin-cay]]
- [[meta-2022-silent-errors]] · [[meta-2021-pcie-faults]]
