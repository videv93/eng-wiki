---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-02-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2018/02/12/production-engineering/how-production-engineers-support-global-events-on-facebook/"
tags: "Production Engineering, Facebook Live, New Year's Eve, Peak load, Capacity planning, Load test, Shadow traffic, Synthetic load, Health check"
concepts: ["load-test-va-capacity", "load-shedding-va-backpressure", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Chuẩn bị Facebook Live cho đêm giao thừa (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2018/02/12/production-engineering/how-production-engineers-support-global-events-on-facebook/)

> Theo Facebook, 2018. Số liệu là theo bài. Cùng chủ đề đỉnh tải có hẹn trước: [[meta-2020-live-streaming]].

## Bối cảnh
- Bài chia load thay đổi do usage thành ba loại: routine (theo giờ trong ngày, tuần), spontaneous (sự kiện bất ngờ như Ice Bucket Challenge 2014, cần service co giãn) và planned (đêm giao thừa, Olympic, World Cup 2018: đỉnh ngắn và cao, không nằm trong capacity hằng ngày nên cần production engineer lên kế hoạch riêng).
- Facebook Live chạy qua chuỗi: client → edge PoP (RTMPS) → Facebook Live server (FBLS) trong data center → encode nhiều resolution/bit rate (MPEG-DASH) → FB CDN cho live playback, đồng thời lưu vào distributed storage. Ba tài nguyên chịu tải: network, CPU để encode, storage.

## Thay đổi chính
Việc lập kế hoạch bắt đầu từ tháng 10 cho ngày 31/12:
1. **Chọn metric:** số broadcast đồng thời tại đỉnh. Live không thể dời việc sang giờ thấp điểm như batch, nên đây là metric khó nhất.
2. **Ước lượng đỉnh:** nhóm Production Engineering, capacity planning và data science dùng dữ liệu 24 giờ của năm trước để tìm giờ có đỉnh (khi từng múi giờ qua nửa đêm), rồi điều chỉnh theo tăng trưởng gần đây.
3. **Thêm tài nguyên và tối ưu:** cần thêm CPU, network, storage; đồng thời gộp segment ghi vào storage từ 10 giây (khoảng 1,25 MB, 1 Mb/s) thành 20 giây để giảm IOPS mà không ảnh hưởng reliability hay performance.
4. **Load test bằng ba cách:** dồn thêm traffic vào từng cluster/host để đo giới hạn CPU encode; synthetic load để kiểm storage; shadow traffic nhân bản stream production thành shadow stream.

## Vì sao
- Dồn traffic vào từng host cho biết giới hạn CPU nhưng không test được dependency, vì tổng traffic gửi tới network và storage không đổi. Synthetic load kiểm đúng dependency nhưng cần client riêng và dữ liệu giống production cho từng loại.
- Facebook ưu tiên shadow traffic vì một lần test kiểm hầu hết hệ thống cùng dependency với tải gần thật nhất; khó ở chỗ phải thêm hook an toàn và tách shadow stream để broadcast không bị nhân đôi trên production.
- Incident khi test 12/2017: khi mở rộng số FBLS trong một tier, health check 1 giây từ routing host tới FBLS (kết nối many-to-many) sinh traffic hàng trăm megabit mỗi giây, làm routing host chậm và ảnh hưởng service khác. Sửa bằng giảm tần suất health check và bỏ kết nối many-to-many.
- Kết quả: đêm giao thừa hơn 10 triệu người phát live, số video Live nhiều hơn năm trước 47%. Bài không nêu số broadcast đồng thời tại đỉnh hay mức dự phòng so với ước lượng.

## Bài học cho SWE
- Khi đỉnh tải có hẹn trước và không dời được thì lên kế hoạch theo metric đồng thời tại đỉnh và bắt đầu sớm vài tháng (vì phần lớn thời gian nằm ở load test).
- Khi tăng capacity một tầng thì kiểm cả dependency như health check và storage (vì thêm host làm tải của các hệ thống phụ tăng theo, như ca health check ở trên).

## Liên quan
- [[load-test-va-capacity]] · [[load-shedding-va-backpressure]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2020-live-streaming]]
