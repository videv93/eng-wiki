---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-01-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/01/21/production-engineering/strobelight-a-profiling-service-built-on-open-source-technology/"
tags: "Strobelight, Profiling, eBPF, bpftrace, Dynamic sampling, LBR, FDO, BOLT, Symbolization, Frame pointer, Scuba, Stack Schemas"
concepts: ["observability-va-monitoring", "chi-phi-ha-tang"]
fulltext: true
---
# Strobelight: A profiling service built on open source technology (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2025/01/21/production-engineering/strobelight-a-profiling-service-built-on-open-source-technology/)

> Số liệu là theo Meta, năm 2025.

## Bối cảnh
- Strobelight không phải một profiler mà là orchestrator của 42 profiler (memory qua jemalloc, đếm function call, event cho cả native lẫn Python, Java, Erlang, GPU, off-CPU, request latency), chạy trên mọi host production, phần lớn viết bằng eBPF.
- Static analysis bắt được lỗi như copy object lớn, nhưng không biết chi phí compute toàn cục; nhiều chỗ kém hiệu quả chỉ thành vấn đề khi phục vụ hàng triệu request mỗi phút.

## Thay đổi chính
- **Profile theo yêu cầu, liên tục hoặc theo trigger**: engineer chạy qua CLI hoặc web UI, hoặc khai báo trong Configerator (service, region, tần suất, số sample mỗi giờ mong muốn, cách symbolize).
- **Profiler ad hoc bằng bpftrace**: một script được commit là Strobelight chạy được trên bao nhiêu host cũng được trong vài giờ, thay vì vài tuần review để thêm profiler mới. Safeguard ngăn làm chậm workload và quá tải database đích, không cho hai profiler cùng dùng PMU counter, có luật concurrency và queue cho profiler.
- **Dữ liệu mặc định cho mọi service** như hộp đen máy bay: vài profiler chọn lọc chạy tự động trên mọi host theo chu kỳ, với **dynamic sampling** (mỗi ngày tự chỉnh run probability để đạt số sample mục tiêu) và **trọng số cho từng sample** để so được giữa host và giữa service.
- **LBR profiler** đưa dữ liệu vào pipeline FDO (CSSPGO lúc compile, BOLT sau compile) cho 200 service lớn nhất; **event profiler** (tương đương perf) nuôi tool phát hiện regression trước production.
- **Metadata**: Stack Schemas là DSL nhỏ gắn tag hoặc bỏ frame bằng regex; Strobemeta dùng thread-local storage gắn endpoint, request ID, latency vào stack lúc lấy sample.
- **Symbolization tách khỏi host**:
  1. **eBPF ở kernel** ghi địa chỉ stack thô xuống disk trong lúc profile.
  2. **Strobelight** gửi các stack địa chỉ tới symbolization service sau khi profile xong.
  3. **Symbolization service** đã tải và parse sẵn DWARF của mọi binary production vào database, trả về function, file, line, type, cả inline.
  4. **Engineer** xem kết quả trong Scuba vài giây sau, hoặc gộp nhiều luồng trên timeline bằng Tracery.

## Vì sao
- Sample ngẫu nhiên theo run probability tránh bias (ví dụ profile mỗi trưa sẽ che pattern traffic); trọng số bù cho tần suất khác nhau giữa host nên dữ liệu gộp vẫn đúng.
- DWARF có thể tới hàng gigabyte; tải và parse trên host đang chạy workload quá đắt và gây vấn đề memory. Hoãn symbolize còn giữ consumer không làm nghẽn producer: user space xử lý chậm sẽ làm rơi sample từ eBPF.
- Mọi binary user space của Meta có frame pointer, nhờ đó mới walk stack được với chi phí thấp.
- Kết quả: một số service giảm tới 20% CPU cycle nhờ FDO (10–20% số server); một commit thêm dấu `&` sau `auto` để bỏ copy vector trên hot path của một service ads lớn tiết kiệm ước tính 15.000 server mỗi năm.
- Cái giá theo bài: profiler ad hoc mạnh tới mức nguy hiểm, nên phải có safeguard và luật concurrency; service owner vẫn có thể cố ý dồn tải máy để lấy nhiều dữ liệu.

## Bài học cho SWE
- Khi muốn có dữ liệu hiệu năng lúc incident, chạy profiling liên tục ở tần suất thấp cho mọi service, vì lúc nhận alert mới bật profiler thì đã mất dữ liệu.
- Khi sample với tần suất khác nhau giữa host, ghi trọng số kèm từng sample, vì không có trọng số thì gộp dữ liệu sẽ lệch.
- Khi việc hậu xử lý dữ liệu profile đắt, chuyển nó ra một service tập trung và hoãn tới sau khi thu, vì làm trên host vừa tốn memory của workload vừa làm rơi sample.

## Liên quan
- [[observability-va-monitoring]] · [[chi-phi-ha-tang]]
- [[meta-2024-tail-utilization-ads-inference]] · [[meta-2020-health-compass-incident-tracker]]
