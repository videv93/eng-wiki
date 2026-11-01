---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-06-15 (trong URL). Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2021/06/15/data-infrastructure/network-hose/"
tags: "Backbone, Capacity planning, Traffic matrix, Network hose, Failure protection policy, Network cut, ILP"
concepts: ["load-test-va-capacity", "chi-phi-ha-tang"]
fulltext: true
---
# Network hose: Managing uncertain network demand with model simplicity (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2021/06/15/data-infrastructure/network-hose/)

> Nhận định là "theo Facebook", năm 2021.

## Bối cảnh
- Backbone nối các data center và phục vụ user. Cách lập kế hoạch cũ: dự báo **traffic matrix** (lượng traffic giữa từng cặp data center), đặt ra failure protection policy (đứt một tuyến cáp, mất hai cáp biển…), rồi giải bài toán integer linear programming tối thiểu chi phí.
- Vấn đề:
  - thêm capacity backbone mất hàng tháng tới hàng năm, nhưng dự báo quá sáu tháng đã khó, nên phải định cỡ theo giả định xấu (kiểu P95);
  - bắt mỗi service khai traffic theo từng cặp data center là không khả thi, nhất là với data center chưa có;
  - network là tài nguyên chung, không "tiêu dùng" được theo data center như compute và storage;
  - theo dõi từng đợt tăng traffic sinh nhiều false alarm.

## Thay đổi chính
- **Network hose:** chỉ dự báo tổng egress và ingress của mỗi data center. Mỗi service giảm từ O(N²) xuống O(N) số liệu, và statistical multiplexing có sẵn trong dự báo tổng.
- Khó khăn mới: mọi traffic matrix thoả ràng buộc hose tạo thành một vùng lồi liên tục; network phải phục vụ được mọi điểm trong đó. Cách giải là chọn một ít **reference demand set**: với mỗi network cut, lấy matrix đẩy nhiều traffic nhất qua cut đó. Nhờ topology gần như phẳng theo địa lý, chỉ cần các cut đơn giản (gần như đường thẳng); cut phức tạp đã được tổ hợp cut đơn giản bao phủ.
- Theo mô phỏng, capacity phải thêm để giữ hose model là không đáng kể.

## Vì sao
- Đổi một chút capacity lấy độ phức tạp dự báo giảm một bậc, service coi network như tài nguyên theo data center, và bớt alert vì chỉ theo dõi tăng traffic tổng của từng data center.

## Bài học cho SWE
- Khi dự báo chi tiết không tin được, lập kế hoạch theo đại lượng tổng ổn định hơn rồi chứng minh nó bao phủ các trường hợp chi tiết.

## Liên quan
- [[load-test-va-capacity]] · [[chi-phi-ha-tang]]
- [[meta-2020-throughput-autoscaling]] · [[meta-2021-outage-4-thang-10]]
