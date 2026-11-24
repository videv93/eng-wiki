---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-04-10 (trong URL); CT-Scan bắt đầu cuối 2013, số liệu nửa sau 2014 theo bài. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2015/04/10/developer-tools/mobile-performance-tooling-infrastructure-at-facebook/"
tags: "CT-Scan, Mobile performance, Performance regression, Continuous experiment, Regression range, Profiling, Sampling, Device lab"
concepts: ["ci-va-build-quy-mo-lon", "observability-va-monitoring"]
fulltext: true
---
# Mobile performance: Tooling infrastructure at Facebook (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2015/04/10/developer-tools/mobile-performance-tooling-infrastructure-at-facebook/)

> Số liệu là theo Facebook, 2015. Cùng hướng: [[meta-2013-faster-messenger]].

## Bối cảnh
- Mỗi platform mobile nhận hàng nghìn thay đổi mỗi tuần; một thay đổi vô hại cũng có thể làm chậm một tương tác hay tốn thêm data, memory, pin.
- Lab khó giống thế giới thật, dữ liệu thật thì nhiễu và phải thu từ máy người dùng. Facebook đặt cược vào lab, production chỉ lấy mẫu bổ sung.

## Thay đổi chính
- **CT-Scan** (từ cuối 2013) theo dõi hiệu năng qua các giai đoạn release:
  1. **Development:** engineer chọn revision (kể cả chưa commit), loại máy, điều kiện network; hệ thống chạy thí nghiệm có/không có revision, trả kết quả trong 30–60 phút nhờ chạy song song, device pool động, dùng chung build gốc. Kết quả hiện dạng phân phối từng lần lặp.
  2. **Staging, continuous experiment:** chạy mọi tương tác có thể bị ảnh hưởng mỗi *N* diff; thấy pattern đổi thì tự chạy lại từng revision trong khoảng; *N* co giãn theo độ dài queue.
  3. **Staging, triaging run:** chạy lại các revision đó với profiling (object allocation trên Android, instrument trên iOS).
  4. **Production:** lấy mẫu perf counter rất thưa (ví dụ 1/1.000 lần tương tác, trên một phần nhỏ người dùng), phân tích qua Scribe và Scuba.
- Hạ tầng: scheduling trên ZooKeeper, monitoring cho chính CT-Scan, device lab. Nửa sau 2014: hàng trăm nghìn continuous experiment, chặn hàng trăm regression.

## Vì sao
- Báo "memory tăng sau diff X" thì engineer chưa biết làm gì; báo "tăng do cấp phát object Y ở call stack Z" thì sửa được ngay, nên mỗi giai đoạn gồm cả detection lẫn diagnostics. Chạy mỗi *N* diff thay vì mỗi diff vì thí nghiệm hiệu năng tốn tài nguyên; thấy pattern đổi thì chạy lại từng revision trong khoảng để chỉ ra đúng diff. Bài thừa nhận chưa giải được việc làm test lab đủ đại diện cho thế giới thật.

## Bài học cho SWE
- Khi thí nghiệm hiệu năng quá đắt để chạy mỗi commit, chạy theo khoảng *N* commit rồi tự chạy lại từng commit trong khoảng có thay đổi, vì vẫn tìm được đúng commit gây ra thay đổi.
- Khi báo regression, kèm dữ liệu chẩn đoán (profile, call stack), vì con số đơn lẻ không cho biết sửa ở đâu.

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[observability-va-monitoring]]
- [[meta-2013-faster-messenger]] · [[meta-2015-augmented-traffic-control]] · [[meta-2015-ios-scroll-performance]]
