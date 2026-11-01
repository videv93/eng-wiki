---
type: "source"
company: "YouTube"
year: 2007
year_note: "Bản Wayback sớm nhất 2007-08-29; metadata trang mới ghi 2008-03-12 (ngày cập nhật). Tóm tắt talk Google Video về scale YouTube; số liệu của 2006–2007. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "1. Nền tảng"
url: "http://highscalability.com/youtube-architecture"
tags: "Python, MySQL, lighttpd, NetScaler, CDN, mini-cluster video, long tail, thumbnail, BigTable, replica lag, tách pool xem video, sharding theo user, colocation"
concepts: ["sharding-va-tach-database", "cache-va-invalidation", "chi-phi-ha-tang"]
fulltext: true
---
# YouTube Architecture

**[[youtube]] · 2007 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](http://highscalability.com/youtube-architecture)

> Nguồn thứ cấp: HighScalability tóm tắt một talk của YouTube (nguồn ghi "Google Video"); ghi "theo YouTube qua lời kể của HighScalability".

## Bối cảnh
- Thành lập 2/2005; 3/2006 30 triệu lượt xem/ngày, 7/2006 100 triệu, với một nhóm rất nhỏ (2 sysadmin, 2 kiến trúc sư scale, 2 dev tính năng, 2 kỹ sư network, 1 DBA). Stack: Apache, Python, Linux (SuSE), MySQL, psyco, lighttpd cho video.

## Thay đổi chính
- **Web:** NetScaler load balancing và cache tĩnh, Apache + mod_fastcgi, app server Python; Python không phải bottleneck vì chủ yếu chờ RPC; dưới 100 ms mỗi trang. Cache nhiều tầng: HTML dựng sẵn, cache dòng trong DB, object Python, giá trị tính sẵn đẩy vào bộ nhớ từng app server.
- **Video:** mỗi video nằm trên một mini-cluster nhiều máy; lighttpd thay Apache (epoll, nhiều process). Video phổ biến đẩy lên **CDN**; video ít xem (1–20 lượt/ngày) phục vụ từ colo của YouTube, nơi truy cập đĩa ngẫu nhiên kiểu long tail nên **cache ít tác dụng**, phải tune RAID và bộ nhớ.
- **Thumbnail** khó hơn video: số lượng gấp khoảng 4, nhiều file nhỏ gây seek, giới hạn file mỗi thư mục của ext3; squid trước Apache từ 300 xuống 20 request/giây khi tải tăng; máy mới dựng mất hơn 24 giờ, reboot mất 6–10 giờ cache warming. Giải bằng **BigTable** (gom file nhỏ, cache nhiều tầng xuyên colo).
- **Database:** một server → master + nhiều read slave → partition → **shard theo user**. Slave single-threaded tụt sau master; tạm thời tách hai cluster: pool phục vụ xem video được ưu tiên, tính năng mạng xã hội sang cluster kém hơn. Sharding giảm 30% phần cứng và replica lag về 0.
- **Data center:** từ managed hosting (sống bằng thẻ tín dụng) sang colocation để tự quyết phần cứng và hợp đồng network; 5–6 DC cộng CDN.

## Vì sao
- Theo bài, vòng lặp "tìm bottleneck, sửa, gặp bottleneck mới" chạy nhiều lần mỗi ngày; ưu tiên thứ cốt lõi (xem video), thuê ngoài thứ không đáng tự làm (CDN).

## Bài học cho SWE
- Với workload long tail, thêm cache không cứu được; tối ưu đường đĩa ngẫu nhiên.
- Hàng triệu file nhỏ là bài toán khác hẳn file lớn.
- Replica đọc mua được thời gian nhưng không mua được write; khi lag do slave single-threaded, shard là bước tiếp.

## Liên quan
- [[sharding-va-tach-database]] · [[cache-va-invalidation]] · [[chi-phi-ha-tang]]
- Vitess (YouTube làm) về sau: [[vitess-2015-cloud-native-sharding]]
