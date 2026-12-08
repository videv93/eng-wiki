---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-03-09 (trong URL), dịp OCP Summit 2016. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 73, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2016/03/09/data-center-engineering/facebook-s-new-front-end-server-design-delivers-on-performance-without-sucking-up-power/"
tags: "Xeon-D, Broadwell-D, Mono Lake, Yosemite, Single-socket, SoC, NUMA, Performance per watt, Rack power budget, Multi-host NIC, HHVM, Open Compute"
concepts: ["chi-phi-ha-tang"]
fulltext: true
---
# Facebook's new front-end server design delivers on performance without sucking up power (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2016/03/09/data-center-engineering/facebook-s-new-front-end-server-design-delivers-on-performance-without-sucking-up-power/)

> Theo Facebook, 2016. Số liệu là theo Facebook. Server OCP thế hệ trước: [[meta-2011-open-compute-server]].

## Bối cảnh
- Mỗi cluster của Facebook hơn 10.000 server; web server chạy HHVM chiếm phần lớn front-end cluster. Workload vừa nhạy latency vừa bị chặn bởi throughput; request stateless nên scale out dễ; code base lớn nên nặng memory bandwidth (không phải capacity) và hay stall ở phần fetch/decode lệnh của CPU.
- Hơn năm thế hệ dùng server hai socket với CPU Intel ngày càng mạnh: 95 W → 115 W → 120–130 W. Link QPI giữa hai CPU gây vấn đề NUMA, chipset kèm theo tốn điện; với ngân sách 11 kW mỗi rack, tăng điện CPU không còn scale và hiệu năng không tăng theo điện.

## Thay đổi chính
- **Cùng Intel thiết kế CPU (bắt đầu khoảng 2013):** Broadwell-D (dòng Xeon-D) một socket, bỏ QPI, SoC tích hợp chipset, TDP thấp hơn.
- **Phép tính rack:** 30 server/rack; 120 W/CPU thì được 60 CPU, 65 W/CPU thì được 120 CPU trong cùng hạ tầng điện, tức gấp đôi compute mỗi rack.
- **Mono Lake:** board đơn giản cho một Xeon-D, 32 GB RAM, 128 GB storage cho boot và log; làm khối xây dựng để sau này gắn FPGA hay GPU.
- **Yosemite:** sled bốn Mono Lake chung một multi-host NIC qua PCIe, mỗi server một IP riêng, NIC 2×25 Gbps chia động giữa bốn CPU; gom port ở mức sled để dùng port TOR hiệu quả hơn; không có link trực tiếp giữa server nên hết NUMA, CPU cùng sled nói chuyện qua switch trong NIC.

## Vì sao
- Một CPU 65 W chậm hơn CPU 120 W nhưng không nhiều vì chạy ở điểm hiệu quả của process; gấp đôi số CPU mỗi rack thắng xa phần mất mát đó. Với web workload, server một socket có performance per watt tốt hơn hai socket.
- Cái giá: TDP dưới 65 W thì hiệu năng mỗi CPU tụt quá mức chấp nhận (theo Facebook, đó là lý do CPU lớp Atom không chen được vào workload phân tán lớn); Xeon-D chỉ có hai memory channel, đủ cho thế hệ web server hiện tại nhưng SoC sau phải thêm.

## Bài học cho SWE
- Khi giới hạn cứng là điện mỗi rack chứ không phải số server thì tối ưu performance per watt ở mức rack (vì nhiều CPU ở điểm hiệu quả có thể thắng ít CPU mạnh nhất).
- Khi workload stateless và ít tương tác giữa request thì ưu tiên nhiều node nhỏ độc lập thay vì máy nhiều socket (vì phần kết nối giữa socket như NUMA, chipset chỉ thêm điện và độ phức tạp mà workload không dùng tới).

## Liên quan
- [[chi-phi-ha-tang]]
- [[meta-2011-open-compute-server]] · [[meta-2011-hphpi-faster]] · [[meta-2015-wedge-fboss-operations]]
