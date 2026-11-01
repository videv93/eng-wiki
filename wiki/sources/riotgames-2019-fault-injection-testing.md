---
type: "source"
company: "Riot Games"
year: 2019
year_note: "`datetime` 2019-12-17 trong bản Wayback sớm nhất (2019-12-26). Sheet chỉ trỏ trang chủ technology.riotgames.com, không ghi năm; URL bài tìm qua Wayback CDX. Output `cluster nodes` trong bài có timestamp 10/2018, nên incident Redis xảy ra khoảng 2018."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://technology.riotgames.com/news/controlled-chaos-fault-injection-testing"
tags: "Fault injection testing, Chaos engineering, Redis Cluster, Sidecar, rCluster, Leader election, Eventual consistency, Rate limiter, Active/active"
concepts: ["kiem-thu-do-tin-cay", "failover-va-replica"]
fulltext: true
---
# Controlled Chaos with Fault Injection Testing

**[[riot-games]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://technology.riotgames.com/news/controlled-chaos-fault-injection-testing)

> Sheet ghi link trang chủ blog; bài thật tìm được qua Wayback CDX.

## Bối cảnh
- Riot Games API (dữ liệu League cho developer bên ngoài) có rate limiter ở edge (ESRL); vì request rơi vào server bất kỳ, tổng số call mỗi khách phải đếm ở một chỗ trung tâm là **Redis**.
- Khi chuyển Riot API từ VM AWS vào rCluster (cloud nội bộ chạy container), đội chọn chạy Redis trong rCluster bằng một sidecar tự viết (hơn 3.000 dòng). Redis ra đời trước Docker: giả định IP tĩnh, bộ nhớ cố định, hiếm reboot, cluster dựng tay một lần.
- Test thủ công (reboot instance, xem secondary lên thay) đều ổn; bật thật thì **mọi cluster Redis sập** ở trạng thái không phục hồi được, API mất rate limit (may mà còn beta).

## Thay đổi chính
- **Framework Mundo Make Fail (MMF):** CLI Python, kill instance ngẫu nhiên mà không cần viết code; chế độ service đọc lịch dạng cron từ file cấu hình trong GitHub, chạy qua Parallel-SSH, báo kết quả về Slack.
- **Tự động hoá test vì người làm tay không đáng tin:** cứ thêm log, thêm terminal là lỗi biến mất; test trong code tốt dần, test trong đầu kém dần.
- **Lỗi tìm được:**
  - *`redis://:0`:* rCluster thu hồi IP của container chết; ở production ít thay đổi nên container mới hay nhận lại đúng IP cũ nhưng UUID mới, driver Redisson rối và ghi node là `:0`. Node hỏng nằm im ở vai secondary như **quả bom hẹn giờ**, chỉ nổ khi primary chết và nó được promote: trông như mất hai node cùng lúc. Sửa cùng tác giả Redisson (bản 3.7.2). Dev không thấy vì IP ít khi lặp lại.
  - *Leader election treo:* mọi instance đua ghi "tôi đầu tiên" vào server "trung tâm", nhưng đó là Discoverous (service discovery, 3 node, **eventual consistency**), nên hai instance có thể cùng thắng ở hai node. Không có dịch vụ lock strong consistency kiểu Chubby, họ cố định cluster 7 node, chờ đủ 7 trong Discoverous rồi sắp IP: thấp nhất là primary. Yêu cầu: test xoá và dựng lại cluster phải qua **100 lần liên tiếp**.
  - *Khác:* client hỏi trạng thái cluster từ một node có thể nhận tin cũ, phải hỏi từng node; master đầy bộ nhớ bị OOM thì replica (đầy cùng tốc độ) chết theo ngay sau; Docker chỉ giám sát PID 1 nên sidecar phải tự theo dõi tiến trình con.
- **Lên production theo hai mốc:** qua 100 lần liên tiếp, rồi chạy ở production (giờ hành chính trước, sau đó 24/7, một tuần không lỗi mới bật thật). Hiện khoảng 100 test/ngày trên production (7 cluster × 16 test). Test phá huỷ (dừng cả cluster) chỉ chạy ở QA.
- **Test không tự phán pass/fail:** ban đầu test tự kiểm sức khoẻ cluster; sau đổi sang để monitoring sẵn có phán. Không có alert khi fault injection nghĩa là hệ rất tốt hoặc monitoring có lỗ: họ phát hiện không thấy được cluster *suy giảm* (chỉ thấy khi cả primary lẫn secondary chết), nên thêm kiểm từng node. Slack chỉ báo khi cần người xem (100 tin/ngày thì sau một tuần không ai đọc).

## Vì sao
- Theo Riot, FIT "tua nhanh đồng hồ": mô phỏng lỗi của mười năm trong vài giờ, và cho thời gian nghĩ về incident khi không mệt hay sợ.
- Kết quả: sidecar tăng lên 6.000 dòng, 10 người đóng góp; Legends of Runeterra dùng FIT trước khi ra mắt và on-call gọi ngày ra mắt là "nhàm chán"; tập phản ứng incident hằng tuần ("Failure Fridays").
- Theo tác giả, active/active (mỗi bên 50% tải, hoặc N bên) đáng tin hơn active/backup vì bản dự phòng nằm im thì không biết có chạy không.

## Bài học cho SWE
- Phần mềm thiết kế cho IP tĩnh và máy sống lâu cần được kiểm riêng dưới điều kiện container: IP tái dùng, restart liên tục.
- Leader election trên kho eventual consistency không an toàn; hoặc dùng kho strong consistency, hoặc biến thành quyết định deterministic từ tập thành viên đã biết.
- Lỗi ở secondary chỉ lộ khi failover: phải fault injection đủ nhiều lần để đi qua đường promote.
- Kill -9 thường xuyên làm cho kill -9 thành đường tắt máy đã được kiểm; tắt "nhẹ nhàng" lại thành đường rủi ro.

## Liên quan
- [[riotgames-2015-chat-phan-2-servers]] · [[riotgames-2021-runeterra-cicd]] · [[riotgames-2020-load-test-valorant]] · [[google-2006-chubby]] (dịch vụ lock strong consistency mà Riot không có) · [[doordash-2022-fault-injection]]
- [[kiem-thu-do-tin-cay]] · [[failover-va-replica]]
