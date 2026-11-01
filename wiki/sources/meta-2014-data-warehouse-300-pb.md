---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-04-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2014/04/10/core-infra/scaling-the-facebook-data-warehouse-to-300-pb/"
tags: "Hive, RCFile, ORCFile, Columnar storage, Dictionary encoding, Compression, Data warehouse"
concepts: ["pipeline-du-lieu-va-analytics", "chi-phi-ha-tang"]
fulltext: true
---
# Scaling the Facebook data warehouse to 300 PB (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2014/04/10/core-infra/scaling-the-facebook-data-warehouse-to-300-pb/)

> Số liệu là "theo Facebook", năm 2014.

## Bối cảnh
- Warehouse Hive hơn 300 PB, nhận khoảng 600 TB mỗi ngày, tăng gấp ba trong một năm. Ngoài cold storage và RAID trên HDFS, cách giảm dung lượng chính là định dạng lưu trên đĩa. Định dạng cũ là RCFile (do Facebook làm): chia bảng theo nhóm row rồi theo cột, nén từng cột, khoảng 5 lần.

## Thay đổi chính
- **Lấy ORCFile của HortonWorks làm nền:** stripe 256 MB, mã hoá theo cột trước khi nén, index mỗi 10.000 row kèm min/max để bỏ qua row khi lọc, dùng offset thay ký tự phân cách.
- **Mã hoá thích ứng:** bật dictionary encoding cho mọi cột chuỗi thì bảng có entropy cao lại phình ra, nên writer chỉ bật khi số giá trị khác nhau trong stripe dưới ngưỡng và xét cả tập ký tự. Chuỗi chiếm khoảng 80% số cột. Số nguyên lớn dùng dictionary thay run-length.
- **Writer nhanh hơn:** hash map thay cây đỏ-đen cho dictionary (RAM giảm 30%, ghi nhanh 1,4 lần), quyết định encoding theo vài stripe đầu rồi dùng lại, hạ mức nén Zlib.
- **Reader:** giải nén và decode lười, chỉ cho row qua filter; truy vấn chọn lọc nhanh gấp ba bản ORCFile open source.

## Vì sao
- Kết quả theo Facebook: nén từ 5 lần lên 8 lần, lấy lại hàng chục PB khi chuyển từ RCFile. Họ cũng thử stripe lớn hơn và run-length thích ứng nhưng không được lợi hoặc làm chậm ghi.

## Bài học cho SWE
- Mặc định "bật cho mọi cột" có thể làm tệ hơn; quyết định theo dữ liệu quan sát được.

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[chi-phi-ha-tang]]
- [[meta-2013-presto]] · [[meta-2015-cold-storage]]
