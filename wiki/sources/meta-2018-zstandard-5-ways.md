---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-12-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2018/12/19/core-infra/zstandard/"
tags: "Zstandard, Compression, Dictionary compression, Managed compression, Long range mode, SquashFS, Btrfs, RocksDB, MyRocks, Data warehouse"
concepts: ["chi-phi-ha-tang", "cache-va-invalidation", "pipeline-du-lieu-va-analytics", "compression"]
fulltext: true
---
# Zstandard ở Facebook: năm cách dùng nén vượt quá thay zlib (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/12/19/core-infra/zstandard/)

> Theo Facebook, 2018. Số liệu là theo bài. Bài trước: [[meta-2016-zstandard]]; nền tảng liên quan: [[meta-2016-myrocks]], [[meta-2018-xars]].

## Bối cảnh
- Sau khi mở nguồn Zstandard 1.0 (2016), Facebook thay zlib bằng zstd; theo bài, lợi ích thường là ratio tốt hơn tới 30% hoặc nhanh hơn tới 3 lần. Zstd cũng thay các codec nhanh (ratio tốt hơn 50% so với mọi thứ trừ LZ4) và các codec nén mạnh như XZ (giải nén nhanh hơn trên 10 lần).
- Bài đi qua bốn ngữ cảnh mà việc thay codec chỉ là bước đầu: payload rất lớn, warehouse, filesystem nén và database.

## Thay đổi chính
1. **Payload lớn (backup development server, fbpkg):** thêm nén multi-threaded (backup dùng 2 core, fbpkg dùng mọi core), long range mode (window tối đa 2 GB, preprocessor tìm match ở 100 MB/s), và adaptive mode tự chỉnh level theo bottleneck (thử nghiệm đầu: ratio tốt hơn khoảng 10% cùng thời gian truyền).
2. **Warehouse (ORC, block 256 KB):** thay zlib đã cho ratio và tốc độ tốt hơn hai chữ số phần trăm. Vì zstd dùng được history lớn hơn nhiều so với 32 KB của zlib, Facebook xét lại block size 256 KB và giảm số bước data transformation vốn thiết kế để "giúp" zlib.
3. **Filesystem nén:** SquashFS (phân phối HHVM và XAR) chuyển từ gzip sang zstd; Btrfs (development server dùng chung SSD) bật nén trong suốt.
4. **Database (RocksDB):** MyRocks dùng zstd ở level cuối và LZ4 ở các level trên (LZ4 nén nhanh để kịp tốc độ ghi); thêm dictionary compression để giảm block từ 16 KB mà không mất ratio.
5. **Managed compression:** một service ghi vượt giới hạn dùng dictionary riêng, giảm storage một nửa và write rate còn một phần tư. Thay vì mỗi service tự làm, Facebook dựng nền tảng dùng chung gồm hai nửa: thư viện online bọc zstd, nạp dictionary từ hệ thống phân phối config và ghi sample ra logging; nửa offline chạy cron train dictionary mới, so với bản đang chạy và ship nếu tốt hơn. API ngoài vẫn "stateless", chỉ cần chọn category.

## Vì sao
- Kết quả: backup đầy đủ nhỏ hơn 16% và backup diff nhỏ hơn 27% khi dùng long range mode, P90 thời gian backup giảm 16%; fbpkg dùng window 128 MB vì không được cấp quá nhiều memory khi giải nén trên production host, package lớn nhỏ hơn khoảng 10%.
- SquashFS với zstd: đọc nhanh gấp đôi, package nhỏ hơn 15% (HHVM); Btrfs: developer cảm nhận dung lượng gấp 3 lần.
- Managed compression: hàng trăm use case, ratio tốt hơn trung bình 50% so với cách trước; cache chứa nhiều hơn tới 40% dữ liệu trên cùng phần cứng, nhờ nhóm value theo category suy ra từ key. Reliability tăng từ six nines lên trên eight nines nhờ chế độ dự phòng (dùng dictionary cũ hoặc không dùng) và nửa offline có mất cũng không ảnh hưởng service đang chạy.
- Cái giá: dictionary là state tường minh, phải thu sample, lưu, phân phối tới mọi nơi chạy, và dùng đúng dictionary lúc giải nén; dữ liệu đổi bản chất thì phải cập nhật.

## Bài học cho SWE
- Khi đổi codec thì xét lại các lựa chọn xây quanh codec cũ (block size, bước transformation) (vì chúng thiết kế để bù giới hạn 32 KB của zlib).
- Khi nhiều service cần dictionary compression thì dựng một nền tảng dùng chung có phần train offline (vì mỗi service tự làm lặp lại việc lấy sample, train, phân phối).

## Liên quan
- [[compression]]
- [[chi-phi-ha-tang]] · [[cache-va-invalidation]] · [[pipeline-du-lieu-va-analytics]]
- [[meta-2016-zstandard]] · [[meta-2016-myrocks]] · [[meta-2018-xars]]
