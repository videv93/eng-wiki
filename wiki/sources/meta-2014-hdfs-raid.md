---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-06-05 (trong URL); rollout xong năm 2013. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 63)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2014/06/05/core-infra/saving-capacity-with-hdfs-raid/"
tags: "HDFS RAID, Erasure code, XOR, Reed-Solomon, Replication factor, Directory RAID, Small file problem, Parity file, Block reconstruction, Hive"
concepts: ["chi-phi-ha-tang", "pipeline-du-lieu-va-analytics", "hardware-failure-va-data-corruption", "object-storage-va-file-system"]
fulltext: true
---
# Saving capacity with HDFS RAID (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2014/06/05/core-infra/saving-capacity-with-hdfs-raid/)

> Số liệu là "theo Facebook", năm 2014. Bối cảnh warehouse: [[meta-2014-data-warehouse-300-pb]].

## Bối cảnh
- HDFS mặc định replicate 3 lần. HDFS RAID dùng erasure code giảm replication thực tế, an toàn nhờ parity: XOR giữ file ở replication 2 cộng 1 parity block mỗi 10 block (2,2); Reed-Solomon giữ replication 1 cộng 4 parity block (1,4).
- Trên production, tiết kiệm thấp hơn dự kiến vì "small file problem": file dưới ba block không tiết kiệm được gì, mà hơn 50% file là file nhỏ.

## Thay đổi chính
- **Directory RAID:** file trong thư mục lá của Hive hầu như không đổi sau khi tạo, nên Facebook coi cả thư mục như một file nhiều block (xếp theo chữ cái) với một parity file.
- **RAID node** chạy job MapReduce sinh parity, định kỳ tìm file hỏng rồi decode để sửa; đọc trúng block mất thì dựng lại ngay. 10 block của một stripe nằm trên các rack khác nhau.
- **Ba vấn đề khi triển khai:**
  - Bug ở logic reconstruct từng làm hỏng dữ liệu, nên checksum CRC của block được lưu vào MySQL lúc RAID và so lại khi dựng block.
  - RAID thư mục hơn 10.000 file trong một process mất cả ngày, lỗi là làm lại; job chỉ có mapper, mỗi mapper sinh một phần parity, mapper cuối nối lại, lỗi thì retry mapper đó. Còn vài giờ.
  - Thêm, xoá file đổi thứ tự block nên parity cũ sai. Block ID của cả stripe cũng được lưu trong MySQL, và file xoá nằm trong trash vài ngày, đủ cho vài giờ re-RAID.
- **Policy theo tuổi:** dữ liệu mới replication 3 (ngày đầu query nhiều); sau một ngày directory XOR; sau một tháng compact thành file có số block gần bội của 10 rồi Reed-Solomon.

## Vì sao
- RAID theo file thất bại vì đơn vị tiết kiệm là stripe 10 block mà phần lớn file quá nhỏ; gom theo thư mục lá tạo đủ block mà không đổi file. Kết quả: hàng chục PB capacity tiết kiệm được tới cuối 2013.
- Cái giá theo bài: RAID node nằm ngoài HDFS nên file phải ghi rồi đọc lại (tốn bandwidth, disk I/O); copy giữa cluster có lúc bỏ sót parity, dẫn tới mất dữ liệu; sửa block chậm vì phụ thuộc slot MapReduce. Hướng tiếp theo là RAID native trong HDFS.

## Bài học cho SWE
- Khi erasure code tiết kiệm ít hơn dự kiến thì đo phân bố kích thước file trước, vì file nhỏ hơn một stripe không tiết kiệm được gì.
- Khi một tầng sửa dữ liệu tự dựng lại block thì lưu checksum độc lập để kiểm kết quả, vì bug ở logic reconstruct sẽ âm thầm ghi dữ liệu sai.

## Liên quan
- [[hardware-failure-va-data-corruption]]
- [[object-storage-va-file-system]]
- [[chi-phi-ha-tang]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2015-cold-storage]] · [[meta-2012-hdfs-avatarnode]]
