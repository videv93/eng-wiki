---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-07-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2018/07/19/production-engineering/oomd/"
tags: "oomd, OOM killer, Out of memory, Livelock, PSI, Pressure Stall Information, cgroup2, Memory overcommit, Userspace, Kill list, Linux"
concepts: ["load-shedding-va-backpressure", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Open-sourcing oomd, a new approach to handling OOMs (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2018/07/19/production-engineering/oomd/)

> Theo Facebook, năm 2018. Biểu đồ trong bài là test tổng hợp trên host lab.

## Bối cảnh
- Fleet của Facebook trộn nhiều thế hệ máy, nên một release hay config change có thể chạy ổn trên máy này mà gây out-of-memory (OOM) trên máy khác.
- Memory overcommit giả định không process nào dùng hết bộ nhớ được cấp. Khi giả định sai, OOM killer của kernel chỉ lo giữ kernel sống: nó giết process không xét độ quan trọng, và hay vào cuộc quá muộn, để máy livelock không rõ bao lâu.

## Thay đổi chính
**oomd** là OOM killer chạy ở userspace:
1. **PSI** (Pressure Stall Information, do Facebook viết) báo thời gian thực bị mất vì thiếu CPU, memory, I/O; **oomd** đọc nó như phong vũ biểu báo trước thiếu tài nguyên.
2. **cgroup2** cho số liệu tiêu thụ chính xác theo từng workload để oomd biết ai gây áp lực.
3. **Plugin** quyết định khi nào coi là OOM và xử lý thế nào: mặc định SIGKILL, hoặc gửi RPC "back off" cho workload chính, hoặc đẩy log ra service khác.
4. **Kill list** là danh sách "thủ phạm quen" giết trước nếu vượt ngưỡng áp lực hay dung lượng, ví dụ một cache phụ trợ lớn hơn kích thước định sẵn.

## Vì sao
- PSI đo áp lực trước khi workload bị ảnh hưởng, nên oomd hành động trước khi cả máy OOM.
- Tiêu chí OOM khác nhau theo workload, nên chính sách phải tuỳ biến được; kernel chỉ có một chính sách chung.
- Kết quả theo bài: hết livelock 30 phút; livelock giảm trên build server, rack switch, compute dùng chung.
- Bài không nêu tỉ lệ false kill hay overhead của PSI.

## Bài học cho SWE
- Khi chạy overcommit, đo áp lực tài nguyên và giải phóng theo thứ tự ưu tiên của từng workload, vì chờ tới lúc kernel tự cứu nó sẽ giết nhầm thứ quan trọng hoặc treo máy.

## Liên quan
- [[load-shedding-va-backpressure]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2019-twine]] · [[meta-2011-fbar-tu-sua-loi]]
