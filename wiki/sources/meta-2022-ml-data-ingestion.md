---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-09-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2022/09/19/ml-applications/data-ingestion-machine-learning-training-meta/"
tags: "Data ingestion, DPP, Tectonic, Hive, DWRF, Feature flattening, Feature projection, Feature reordering, FlatMaps, Memory bandwidth, Power budget, ML training"
concepts: ["nen-tang-ml", "tach-compute-va-storage", "chi-phi-ha-tang"]
fulltext: true
---
# Scaling data ingestion for machine learning training at Meta (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/09/19/ml-applications/data-ingestion-machine-learning-training-meta/)

> Số liệu là theo Meta, năm 2022, đo trên một số model ranking trong production.

## Bối cảnh
- GPU cho training mạnh gấp đôi sau khoảng hai năm, còn CPU dùng để đọc và biến đổi dữ liệu tăng chậm hơn nhiều. Trong hai năm trước bài, lượng dữ liệu training tăng 1,75–2 lần và throughput ingestion tăng 3–4 lần.
- Dữ liệu training (cỡ exabyte) nằm trên Tectonic, dưới dạng bảng Hive mã hoá bằng DWRF (format columnar dựa trên ORC). Feature được lưu như một cột map để kỹ sư ML thêm, bớt feature mà không phải sửa schema.
- Data center có power budget cố định. Với nhiều model recommendation, điện cho storage và tầng đọc chiếm phần lớn, nên ingestion giới hạn số accelerator có thể lắp.

## Thay đổi chính
Meta dựng tầng **DPP (Data PreProcessing)** tách khỏi trainer, rồi tối ưu từng tầng:
1. **DPP worker** đọc dữ liệu từ cluster Tectonic, giải mã, decode, trích feature, chuyển sang tensor và chạy biến đổi last-mile (normalize, bucketize, crop ảnh...). Mỗi worker xử lý một phần row, theo kiểu data parallel.
2. **DPP client** trong process trainer kéo batch từ hàng chục đến hàng trăm worker. Model cần ít throughput thì chạy DPP như library ngay trên máy training (on-box mode).
3. **DPP** checkpoint con trỏ dữ liệu để job chạy nhiều ngày resume được; worker hỏng được thay mà job không dừng; số worker scale theo nhu cầu của trainer.
4. **Storage**: feature flattening lưu mỗi feature thành một stream riêng thay vì một map, nên job chỉ đọc feature nó cần (feature projection). Feature reordering xếp các feature hay được đọc cùng nhau vào block liền kề.
5. **Reader**: FlatMaps đổi biểu diễn batch trong memory sang column major khớp với bảng đã flatten. Client-side rebatching cho worker đọc batch nhỏ rồi client trên máy training ghép thành batch lớn.

## Vì sao
- Một job thường chỉ đọc 20–37% số byte đã lưu. Với layout map cũ, muốn lấy feature A và E vẫn phải fetch, giải mã và decode cả map. Flattening tăng throughput đọc mỗi reader 2–2,3 lần.
- Đọc chọn lọc làm IO size nhỏ, nên nhu cầu IOPS tăng; đọc dư block liền kề để giảm seek thì kéo theo byte sẽ bị bỏ, có model nghẽn ở NIC của reader. Reordering giảm 45–55% dữ liệu chuyển từ storage sang reader và cải thiện service time 30–70%.
- Trainer mạnh hơn kéo batch size lên, worker CPU thiếu memory nên người dùng giảm số thread để tránh OOM, mất hiệu suất mỗi node. Rebatching ở client tăng rows/s mỗi reader 20–40%.
- CPU mới nhiều core hơn nhưng memory bandwidth không tăng tương ứng; batch trong memory vẫn theo layout map cũ nên tốn những lần đổi format thừa. FlatMaps tăng rows/s 9–17%.
- Gộp lại, power budget cho ingestion giảm 35–45%.
- Cái giá theo bài: tách DPP ra tầng riêng nghĩa là nhiều job recommendation phải chạy thêm hàng chục đến hàng trăm node đọc; đưa preprocessing lên GPU còn vướng chi phí chuyển dữ liệu và overhead launch CUDA kernel.

## Bài học cho SWE
- Khi một job chỉ đọc một phần nhỏ các cột đã lưu, lưu mỗi feature thành stream riêng thay vì một cột map, vì layout map buộc giải mã cả map để lấy vài key.
- Khi accelerator tăng tốc nhanh hơn CPU đọc dữ liệu, tách tầng đọc và biến đổi khỏi máy training để scale riêng, vì ingestion mới là thứ giới hạn số accelerator trong power budget.
- Khi đổi layout trên đĩa, kiểm cả biểu diễn trong memory của reader, vì format cũ còn sót lại tạo thêm các bước chuyển đổi tốn memory bandwidth.

## Liên quan
- [[nen-tang-ml]] · [[tach-compute-va-storage]] · [[chi-phi-ha-tang]]
- [[meta-2016-fblearner-flow]] · [[meta-2014-data-warehouse-300-pb]] · [[meta-2026-migrate-data-ingestion]]
