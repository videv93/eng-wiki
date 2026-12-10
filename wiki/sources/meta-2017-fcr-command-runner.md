---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-08-28 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2017/08/28/networking-traffic/fcr-open-source-command-runner-for-network-devices/"
tags: "FCR, FBNet Command Runner, Robotron, Network automation, CLI, Thrift, Multi-vendor, Device database, Bulk run"
concepts: ["tu-dong-hoa-van-hanh", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# FCR: command runner cho network device (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2017/08/28/networking-traffic/fcr-open-source-command-runner-for-network-devices/)

> Theo Facebook, 2017. Số liệu là theo bài. FCR là một phần của Robotron: [[meta-2016-robotron]].

## Bối cảnh
- Network của Facebook (2017) có hàng chục nghìn network device. Device được giám sát qua SNMP, XML, Thrift và CLI, và mitigate khi có incident, có thể bằng cách đổi cấu hình.
- Tự động hoá qua CLI gặp ba vấn đề: nhiều vendor (mỗi vendor một prompt, lệnh setup, kiểu session); số device lớn, mỗi device nhiều địa chỉ (IPv4/IPv6, management/in-band); số lệnh chạy định kỳ lớn.
- Theo bài, mỗi device cần một connection riêng và script phải chỉnh liên tục khi network lớn lên, nên hệ thống non-deterministic. Mỗi application tự chia tải qua nhiều instance thì phức tạp và dễ lỗi.

## Thay đổi chính
FCR là service độc lập, định nghĩa Thrift API để chạy lệnh trên device:
1. Application gọi `run` (một device) hoặc `bulk_run` (nhiều device, chạy song song, không phải tự quản lý thread và socket).
2. FCR tra device database riêng, sync với FBNet, thay vì query hay name lookup mỗi lần.
3. FCR chọn địa chỉ tốt nhất theo trạng thái device, rồi dùng thông tin vendor (prompt, lệnh setup, kiểu session) để mở session.
4. Request lớn có thể được tách và chuyển cho instance khác; thêm instance để scale.

Cần tương tác thì dùng `open_session`, `run_session`, `close_session`. Active monitoring của Robotron, tool provisioning và deployment đều chạy trên FCR.

## Vì sao
- Thrift cho phép client viết bằng ngôn ngữ bất kỳ, cùng một API.
- Thông tin vendor nằm trong FCR nên thêm vendor hoặc đổi cách truy cập chỉ sửa ở FCR.
- Biết device đang down thì FCR fail lệnh ngay thay vì chờ timeout.
- Bài không nêu throughput, latency, hay cách xử lý lệnh chạy dở khi device lỗi.

## Bài học cho SWE
- Khi nhiều application cùng chạy lệnh trên nhiều loại device thì gom quản lý connection, khác biệt vendor và chọn địa chỉ vào một service chung (vì mỗi application tự làm sẽ phải tự scale, theo bài).

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[nen-tang-noi-bo-cho-service]]
- [[meta-2016-robotron]]
