---
type: concept
name: Thử nghiệm A/B và nền tảng experimentation
sources: [linkedin-2020-t-rex-experimentation, airbnb-2021-experimentation-guardrails, tinder-2019-phoenix-experimentation-phan-1, tinder-2019-phoenix-experimentation-phan-2, tinder-2020-phoenix-experimentation-phan-3, spotify-2022-experimentation-search, twitter-2022-do-tac-dong-latency-mang]
---
# Thử nghiệm A/B và nền tảng experimentation

## Bài toán
Khi nhiều team cùng thay đổi một sản phẩm, "ship rồi xem metric" không còn trả lời được thay đổi nào gây ra gì. Thí nghiệm có đối chứng trả lời được, nhưng ở quy mô lớn nó thành một hệ thống: **gán** người dùng vào biến thể (ngẫu nhiên thật, ổn định, không để các thí nghiệm nhiễm nhau), **phân phối** cấu hình tới mọi service và app mà không cần deploy, **tính** metric hằng ngày cho hàng nghìn thí nghiệm, và **quyết định** đúng (đủ mẫu, không nhìn trộm, không chọn metric sau khi xem kết quả, không hại metric của team khác).

Trang này giữ phần hạ tầng và quy trình của thí nghiệm. Canary và rollout dần cho mục tiêu an toàn ở [[deploy-va-release-an-toan]]; pipeline batch tính metric chung ở [[pipeline-du-lieu-va-analytics]]; feature flag như một nguồn nợ code ở [[quan-ly-fleet-va-migrate-code]].

## Diễn tiến theo thời gian
- **2009→2013 · LinkedIn:** từ `member_id mod 1000` và xin dải bucket qua email (chi phí phối hợp O(số test²), định nghĩa test rải trong code, bật một test mất hàng giờ vì phải deploy config, báo cáo tính tay) sang nền tảng tập trung khoảng 2010: tách *test* (interface với ứng dụng) khỏi *experiment* (một bậc ramp bất biến), deploy experiment dưới 5 phút, targeting và Lix DSL thuộc về nền tảng; tới 2013 evaluate cục bộ với cache nhiều tầng (dưới 2% lần gọi qua mạng). Năm 2020: tới 41.000 test cùng lúc trên hơn 700 triệu thành viên. [[linkedin-2020-t-rex-experimentation]]
- **2019 · Airbnb:** guardrails toàn công ty: ba điều kiện (Impact theo ngưỡng, Power theo sai số chuẩn, Stat Sig Negative cho metric quan trọng nhất), ngưỡng co giãn theo độ phủ, trượt thì escalation cho người quyết. Năm 2021: khoảng 25 thí nghiệm/tháng bị escalate, 20% trong đó bị dừng. [[airbnb-2021-experimentation-guardrails]]
- **2019 · Tinder:** Phoenix: experiment family (trong một family, user chỉ vào một thí nghiệm), gán bằng hash có salt là experiment ID (để không cùng một nhóm luôn gánh control), shuffle ID để xáo lại; tách feature gating (kiểm soát) khỏi thí nghiệm (so sánh). [[tinder-2019-phoenix-experimentation-phan-1]]
- **2019 · Tinder:** Levers: remote config cho app mobile với manifest kiểu phía client, giá trị dự phòng, chính sách khoá; Config Service không biết "thí nghiệm" là gì, mỗi lần đọc Lever tự ghi lại giá trị đã dùng nên metric phân bổ có sẵn. [[tinder-2019-phoenix-experimentation-phan-2]]
- **2020 · Tinder:** pipeline metric: hơn 80 job Spark mỗi ngày trên EMR, khối gán thí nghiệm tăng từ 2 lên 25 job (pre-auth/post-auth, loại bot); hiệu chỉnh so sánh bội trong hệ thống, chỉ tô ý nghĩa thống kê sau 2 tuần để chống nhìn trộm. [[tinder-2020-phoenix-experimentation-phan-3]]
- **2021 · Spotify:** nhóm Search đưa thực hành vào thói quen bằng template điền sẵn, điều phối thí nghiệm loại trừ nhau, quy tắc quyết định đặt trước, champion mỗi team, và **holdback theo quý** để đo tổng tác động của mọi thay đổi đã ship. [[spotify-2022-experimentation-search]]
- **2022 · Twitter:** thay đổi hạ tầng mạng (vị trí edge) không A/B theo người dùng được; dựng phản thực bằng CausalImpact từ các nước không đổi, thiết kế trước (chốt metric, chạy đủ dài), xác nhận thay đổi kỹ thuật thật sự xảy ra rồi mới đo doanh thu. [[twitter-2022-do-tac-dong-latency-mang]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Bucket cố định theo modulo | Đơn giản | Không ngẫu nhiên đúng nghĩa; cùng nhóm người luôn chịu cùng thí nghiệm; phải phân dải tay | [[linkedin-2020-t-rex-experimentation]] |
| Hash định danh + salt theo thí nghiệm | Độc lập giữa các thí nghiệm, không cần lưu bảng gán | Muốn xáo lại phải thêm shuffle ID | [[tinder-2019-phoenix-experimentation-phan-1]] |
| Experiment family / thí nghiệm loại trừ nhau | Quy được tác động về đúng thí nghiệm | Tiêu hao user khả dụng, cần điều phối giữa team | [[tinder-2019-phoenix-experimentation-phan-1]] [[spotify-2022-experimentation-search]] |
| Evaluate cục bộ có cache | Thí nghiệm không thêm latency vào đường request | Cấu hình tới chậm vài phút; cần kho thuộc tính phía sau | [[linkedin-2020-t-rex-experimentation]] |
| Remote config cho client mobile | Đổi và rollback trong vài giây thay vì chờ app store | Phải có manifest kiểu và giá trị dự phòng cho app cũ | [[tinder-2019-phoenix-experimentation-phan-2]] |
| Guardrail tự động + escalation | Thấy đánh đổi giữa các team trước khi launch | Thêm thời gian chạy (Power) và công review; nhiều metric thì nhiều báo giả | [[airbnb-2021-experimentation-guardrails]] |
| Bất biến thống kê nhúng vào hệ thống | Khó dùng sai (nhìn trộm, chọn metric sau) | Chậm thấy kết quả (2 tuần) | [[tinder-2020-phoenix-experimentation-phan-3]] |
| Holdback dài hạn | Đo được tổng tác động và tương tác | Một nhóm người dùng không nhận cải tiến cả quý | [[spotify-2022-experimentation-search]] |
| Phản thực từ chuỗi thời gian | Đo được thay đổi không chia theo user được | Nhạy với cú sốc ngoài, cần dữ liệu lịch sử dài | [[twitter-2022-do-tac-dong-latency-mang]] |

## Quy tắc rút ra
1. **Tách định nghĩa thí nghiệm khỏi code:** ứng dụng chỉ hỏi "user này nhận biến thể nào", còn phân bổ, targeting, ramp là dữ liệu của nền tảng; khi đó thí nghiệm và rollout dùng chung một cơ chế. [[linkedin-2020-t-rex-experimentation]] [[tinder-2019-phoenix-experimentation-phan-2]]
2. **Phép gán phải độc lập giữa các thí nghiệm và loại trừ được khi cần:** salt theo thí nghiệm, family cho các thí nghiệm có thể nhiễm nhau. [[tinder-2019-phoenix-experimentation-phan-1]]
3. **Bất biến rẻ thì nhúng vào hệ thống, bất biến đắt thì để quy trình:** thời gian tối thiểu, hiệu chỉnh so sánh bội, quy tắc quyết định đặt trước; template điền sẵn là cách nhân rộng. [[tinder-2020-phoenix-experimentation-phan-3]] [[spotify-2022-experimentation-search]]
4. **Cổng an toàn cho thí nghiệm cần ngân sách báo giả:** ít metric được bảo vệ, ngưỡng theo cái phát hiện được, đủ mẫu trước khi kết luận "không xấu đi"; trượt thì đưa cho người quyết thay vì chặn cứng. [[airbnb-2021-experimentation-guardrails]] Xem [[deploy-va-release-an-toan]].
5. **Tổng hiệu ứng từng thí nghiệm không phải tổng tác động:** đo cộng dồn bằng holdback. [[spotify-2022-experimentation-search]]
6. **Thay đổi không chia theo người dùng được thì dựng phản thực và xác nhận thay đổi kỹ thuật đã xảy ra trước khi đo tác động nghiệp vụ.** [[twitter-2022-do-tac-dong-latency-mang]]

## Câu hỏi mở
- Chi phí hạ tầng của nền tảng thí nghiệm (pipeline metric, kho gán) so với hạ tầng sản phẩm: chưa nguồn nào nêu.
- Thí nghiệm trên hệ phía server có hiệu ứng mạng (marketplace hai phía, một user ảnh hưởng user khác): các nguồn hiện có đều gán theo user hoặc device, chưa nói tới gán theo cụm hay theo thời gian.
- Phần tiếp của series T-REX (engine nhanh 20 lần, pipeline phân tích offline) và nền tảng mới của Spotify (2020) chưa ingest.
- Feature flag sinh từ thí nghiệm thành nợ code (DoorDash 2026 dọn bằng agent, [[doordash-2026-don-feature-flag-bang-agent]]): chưa nguồn nào nói nền tảng thí nghiệm nên tự dọn flag khi thí nghiệm kết thúc thế nào.
- Liên hệ: [[deploy-va-release-an-toan]], [[pipeline-du-lieu-va-analytics]], [[kien-truc-frontend]], [[observability-va-monitoring]].
