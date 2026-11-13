---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-10-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 68)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2026/10/19/data-center-engineering/inside-prometheus-meta-gigawatt-scale-supercluster/"
tags: "Prometheus, Supercluster, GB200, GB300, NVL72, Goodput, MTBI, Spare GPU, Checkpoint, Fault tolerance, Power capping, Liquid cooling"
concepts: ["nen-tang-ml", "do-tin-cay-va-multi-region", "load-test-va-capacity", "deploy-va-release-an-toan"]
fulltext: true
---
# Inside Prometheus: Meta's Journey to a Gigawatt-Scale Supercluster (2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/10/19/data-center-engineering/inside-prometheus-meta-gigawatt-scale-supercluster/)

> Số liệu là theo Meta, năm 2026.

## Bối cảnh
- Prometheus ở New Albany, Ohio, hai năm trước là site data center chạy web traffic. Nay là cluster training hàng trăm nghìn GPU trải trên nhiều toà nhà (cả toà thuê và nhà dựng nhanh), nhắm khoảng một triệu GPU; giai đoạn đầu đã train họ model Muse.
- Training lớn chạy lockstep: một host lỗi có thể làm chậm hoặc dừng cả job, nên chỉ số chính là goodput và MTBI (thời gian trung bình giữa hai lần gián đoạn).

## Thay đổi chính
- **Phần cứng**: Catalina dùng GB200 NVL72 bản Ariel (hai rack, 72 GPU một NVLink domain) với hai NIC 400G mỗi GPU; Clemente dùng GB300 NVL72 (288 GB HBM mỗi GPU, 800G mỗi GPU sẵn trên NIC, gọn trong một rack); thế hệ Vera Rubin sắp tới.
- **Network**: ngoài network data center thường có backend network Ethernet riêng cho GPU. Mỗi fabric toà nhà nối tới 20.736 GPU, ban đầu là DSF, sau chuyển sang Non-Scheduled Fabric khi NIC tự sắp lại packet; tầng aggregation nối các toà cách nhau 2 km tới hơn 100 km (chi tiết ở [[meta-2026-prometheus-backend-aggregation]]).
- **Spare trong rack**: NVL72 tăng blast radius lên 9 lần so với NVL8. Mỗi rack chạy 64 GPU (song song hoá hợp nhất với luỹ thừa của 2) và giữ 8 GPU làm spare:
  1. **Một GPU hỏng**; **spare trong rack** thay ngay, job restart từ checkpoint mà không chờ sửa phần cứng.
  2. **Lỗi nằm gọn trong một data-parallel replica**: PAFT đưa replica đó offline, phần còn lại lặp lại bước và train tiếp; replica khởi động lại trên host spare rồi resync.
  3. **Lỗi lớn hơn một replica**: cả job quay về checkpoint gần nhất; checkpoint ghi async xuống storage nhiều tầng, dùng delta checkpoint và staging trong memory.
  4. **Lỗi cả rack**: lấy từ khoảng 2% rack dự phòng.
  Với job 32.768 GPU, Meta cấp 523 rack (37.656 GPU), dư khoảng 13%.
- **Giảm gián đoạn theo từng nguyên nhân**: NVLink signal integrity (hơn 600.000 kết nối, burn-in chẩn đoán trước production, phân biệt lỗi thoáng qua với lỗi bền), memory HBM/LPDDR (firmware, scrubbing, retire thiết bị đang xuống cấp), NVLink switch theo dõi ở độ phân giải mili giây, và mọi máy sửa xong phải qua quarantine.
- **Firmware**: tự động hoá đẩy firmware và driver tới hơn 100.000 GPU trong vài giờ; P90 nâng cấp một pod giảm từ hơn 7 giờ xuống 2 giờ.
- **Điện**: GPU đồng loạt chuyển giữa pha compute và communication tạo dao động tải 30–40%; bật hay dừng job lớn đổi hàng chục MW trong vài giây. Dynamo Dimmer hạ dần power limit của GPU khi gần trần thay vì dừng job, cùng pin ở rack, tụ điện và battery ở mức facility.

## Vì sao
- Ariel được chọn vì GB200 tăng FLOPS, HBM và scale-up nhưng giữ scale-out 400G mỗi GPU; Meta đoán sự lệch đó sẽ tốn hiệu năng nên lấy 800G sớm.
- Spare trong rack biến một GPU hỏng thành restart ngắn thay vì mất cả rack khỏi job; phần lớn biên dư (11%) nằm ở spare trong rack, theo bài.
- Tỉ lệ gián đoạn chỉ giảm khi tách từng lần dừng theo root cause: đội NVIDIA ngồi tại site, triage chung, mỗi bên nhận phần của mình (Meta lo scheduling và hạ tầng, NVIDIA lo firmware và memory).
- Kết quả: giữa 2025, gián đoạn lên tới gần 1.000 lần mỗi 8.000 GPU mỗi ngày; sau một năm giảm 99%. Goodput hơn 85% cho pre-training và hơn 90% cho RL; MTBI khoảng 47.000 GPU-giờ, sau sửa firmware hơn 54.000. Mục tiêu là hai gián đoạn mỗi 8.000 GPU mỗi ngày (khoảng 100.000 GPU-giờ MTBI).
- Cái giá: 13% GPU nằm chờ làm spare, và mỗi platform mới phải qua lại quá trình trưởng thành phần cứng; bài không nêu goodput mất bao nhiêu do checkpoint.

## Bài học cho SWE
- Khi failure domain lớn lên (từ 8 lên 72 GPU), đặt spare bên trong domain và đo biên dư bằng phần trăm, vì chờ sửa phần cứng sẽ giữ cả domain ngoài job.
- Khi job synchronous chạy trên hàng chục nghìn máy, chia cách phục hồi theo phạm vi lỗi (thay một máy, bỏ một replica, quay về checkpoint), vì restart cả job cho mọi lỗi làm goodput rơi.
- Khi giảm tỉ lệ gián đoạn, phân loại từng lần dừng theo root cause và giao chủ cho từng loại, vì con số tổng không chỉ ra phải sửa gì.

## Liên quan
- [[nen-tang-ml]] · [[do-tin-cay-va-multi-region]] · [[load-test-va-capacity]] · [[deploy-va-release-an-toan]]
- [[meta-2026-prometheus-backend-aggregation]] · [[meta-2024-llm-training-at-scale]] · [[meta-2026-metaroce-rdma-transport]]
