---
type: concept
name: Object storage và file system phân tán
sources: [meta-2009-haystack-luu-tru-anh, meta-2012-hdfs-avatarnode, meta-2014-hdfs-raid, meta-2015-cold-storage, yahoo-2015-cloud-object-store, dropbox-2016-magic-pocket, dropbox-2016-ben-trong-magic-pocket, quantcast-2016-qfs-tren-s3, box-2018-snitch-s3-consistency, dropbox-2018-smr-magic-pocket, linkedin-2018-dynamometer-hdfs, linkedin-2019-ambry-compaction, dropbox-2019-magic-pocket-cold-storage, netflix-2019-mezzfs, linkedin-2021-hdfs-exabyte, dropbox-2022-magic-pocket-bo-ssd-cache, dropbox-2023-smr-storage, twitter-2023-blobstore-vong-doi-phan-cung, uber-2023-hdfs-datanode-cache, flyio-2024-tigris-object-storage, uber-2024-can-bang-hdfs-datanode, hrt-2025-distributed-filesystem-research, warpstream-2025-don-rac-object-storage, dropbox-2026-compaction-magic-pocket, line-2026-noi-hai-hdfs, linkedin-2026-hdfs-block-placement, meta-2026-ai-storage-blueprint, spotify-2026-random-access-parquet, linkedin-2021-ambry-http2]
---
# Object storage và file system phân tán

## Bài toán
Lưu file lớn thì dễ, lưu hàng tỉ file thì khó ở ba chỗ. **Metadata:** ai biết byte nằm ở đâu, và người đó chịu được bao nhiêu request. **Độ bền:** giữ nhiều bản thì đắt, erasure coding thì đọc và sửa chậm hơn. **Bảo trì:** đĩa hỏng, máy phải vá, dữ liệu xoá rồi vẫn chiếm chỗ, và mọi việc dọn dẹp đều tranh I/O với người dùng.

## Diễn tiến theo thời gian
- **2009 · Facebook:** NFS nghẽn ở metadata chứ không ở byte; Haystack gộp ảnh vào file lớn và giữ index trong RAM, nên một lần đọc là một lần I/O. [[meta-2009-haystack-luu-tru-anh]]
- **2012 · Facebook:** Namenode là điểm chết của HDFS; Avatarnode thêm node dự phòng, lợi nhất là lúc bảo trì. [[meta-2012-hdfs-avatarnode]]
- **2014 · Facebook:** erasure coding cho HDFS theo cả thư mục, vì hơn nửa số file quá nhỏ để tiết kiệm được. [[meta-2014-hdfs-raid]]
- **2015 · Facebook:** cold storage trong tòa nhà riêng, mỗi khay chỉ một đĩa được cấp điện cùng lúc. [[meta-2015-cold-storage]]
- **2015 · Yahoo:** nhiều cluster Ceph cỡ 3 petabyte thay vì một cluster lớn, để việc phục hồi không kéo chậm tất cả; đọc dư mảnh để cắt long tail. [[yahoo-2015-cloud-object-store]]
- **2016 · Dropbox:** hơn 500 PB rời S3 về hệ tự xây. [[dropbox-2016-magic-pocket]]
- **2016 · Dropbox:** bên trong hệ đó: block bất biến, index trên MySQL chia shard, Master trung tâm và generation number thay cho consensus. [[dropbox-2016-ben-trong-magic-pocket]]
- **2016 · Quantcast:** đặt file system lên S3 bằng cách giữ metaserver của mình; phần nhanh hơn rõ nhất là thao tác metadata. [[quantcast-2016-qfs-tren-s3]]
- **2018 · Box:** S3 khi đó list chưa nhất quán, phải ghi thêm danh sách object vào DynamoDB để khỏi bỏ sót. [[box-2018-snitch-s3-consistency]]
- **2018 · Dropbox:** đĩa SMR chỉ ghi tuần tự; bỏ filesystem, tách metadata khỏi block, dùng SSD đón ghi. [[dropbox-2018-smr-magic-pocket]]
- **2018 · LinkedIn:** thử NameNode ở quy mô thật bằng DataNode giả và audit log của production. [[linkedin-2018-dynamometer-hdfs]]
- **2019 · LinkedIn:** compaction cho Ambry sau khi chia log thành segment. [[linkedin-2019-ambry-compaction]]
- **2019 · Dropbox:** cold tier chia block thành mảnh ở ba region; bỏ một thiết kế sau 9 tháng vì một bug có thể xoá mọi thứ. [[dropbox-2019-magic-pocket-cold-storage]]
- **2019 · Netflix:** mount object S3 thành file, tự đoán kiểu đọc để chọn cỡ buffer. [[netflix-2019-mezzfs]]
- **2021 · LinkedIn:** HDFS một exabyte; tách file nhỏ sang cluster vệ tinh và cho Standby phục vụ đọc. [[linkedin-2021-hdfs-exabyte]]
- **2021 · LinkedIn:** Ambry đổi giao thức nội bộ sang HTTP/2, latency p95 tới storage từ 100 ms còn 38 ms. [[linkedin-2021-ambry-http2]]
- **2022 · Dropbox:** SSD đón ghi của năm 2018 thành bottleneck và hỏng cùng loạt, nên bỏ hẳn. [[dropbox-2022-magic-pocket-bo-ssd-cache]]
- **2023 · Dropbox:** SMR chiếm khoảng 90% fleet; khó khăn chuyển sang IOPS trên mỗi TB và độ rung. [[dropbox-2023-smr-storage]]
- **2023 · Twitter:** vòng đời của máy lưu trữ thành bốn trạng thái có metric, thay cho query tay. [[twitter-2023-blobstore-vong-doi-phan-cung]]
- **2023 · Uber:** đĩa 16 TB không nhanh hơn đĩa cũ; SSD bằng 0,6% dung lượng gánh gần 60% lượt đọc của DataNode. [[uber-2023-hdfs-datanode-cache]]
- **2024 · Fly.io:** object storage nhiều region của Tigris: metadata trên FoundationDB, byte trên NVMe rồi tới object store. [[flyio-2024-tigris-object-storage]]
- **2024 · Uber:** HDFS Balancer chia nhóm theo percentile thay cho trung bình, nhanh hơn 5 lần. [[uber-2024-can-bang-hdfs-datanode]]
- **2025 · HRT:** tự xây file system append-only cho nghiên cứu, metadata trên FoundationDB. [[hrt-2025-distributed-filesystem-research]]
- **2025 · WarpStream:** xoá file bằng queue trong RAM, có vòng đối chiếu cả bucket đỡ phía sau. [[warpstream-2025-don-rac-object-storage]]
- **2026 · Dropbox:** một service mới tạo volume gần rỗng; cần ba kiểu compaction cho ba mức đầy. [[dropbox-2026-compaction-magic-pocket]]
- **2026 · LY Corporation:** nối hai HDFS khác kiểu chia namespace và khác đơn vị phân quyền sau sáp nhập. [[line-2026-noi-hai-hdfs]]
- **2026 · LinkedIn:** đặt ba replica theo nhóm bảo trì, vá máy mà không phải chép dữ liệu. [[linkedin-2026-hdfs-block-placement]]
- **2026 · Meta:** training AI đọc thẳng từ storage server, bỏ các layer tra metadata chồng nhau. [[meta-2026-ai-storage-blueprint]]
- **2026 · Spotify:** đọc theo chuỗi mới là thứ chậm trên object storage; biết trước vị trí thì các lần đọc chạy song song. [[spotify-2026-random-access-parquet]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Một server giữ mọi metadata trong RAM | Đơn giản, tra nhanh | File nhỏ và heap thành trần | [[linkedin-2021-hdfs-exabyte]] [[line-2026-noi-hai-hdfs]] |
| Metadata trong database chia shard | Scale được, dùng thứ đã hiểu | Dời dữ liệu là phải ghi lại nhiều metadata | [[dropbox-2016-ben-trong-magic-pocket]] [[dropbox-2026-compaction-magic-pocket]] |
| Replication | Đọc và sửa nhanh | Tốn chỗ gấp nhiều lần | [[yahoo-2015-cloud-object-store]] |
| Erasure coding | Ít chỗ hơn hẳn | Đọc lúc hỏng phải dựng lại; file nhỏ không được lợi | [[meta-2014-hdfs-raid]] [[yahoo-2015-cloud-object-store]] |
| Thuê object storage | Không lo độ bền | Thiếu rename, LIST đắt, phải tự dọn orphan file | [[quantcast-2016-qfs-tren-s3]] [[warpstream-2025-don-rac-object-storage]] |
| Tự xây | Tối ưu tới tận đĩa | Chỉ đáng khi quy mô rất lớn | [[dropbox-2016-magic-pocket]] [[dropbox-2018-smr-magic-pocket]] |

## Quy tắc rút ra
1. **Tìm bottleneck ở metadata trước.** Nó thường tới giới hạn trước đĩa: từ inode của NFS tới heap của NameNode. [[meta-2009-haystack-luu-tru-anh]] [[linkedin-2021-hdfs-exabyte]]
2. **Giữ dữ liệu bất biến, sửa ở layer trên.** Replication, cache và dọn dẹp đều đơn giản hơn. [[dropbox-2016-ben-trong-magic-pocket]]
3. **Tính thời gian phục hồi trước khi tăng dung lượng mỗi máy hay mỗi cluster.** [[dropbox-2018-smr-magic-pocket]] [[yahoo-2015-cloud-object-store]]
4. **Đĩa to hơn không nhanh hơn.** Theo dõi IOPS trên mỗi TB. [[uber-2023-hdfs-datanode-cache]] [[dropbox-2023-smr-storage]]
5. **Theo dõi số byte vật lý trên mỗi byte sống.** Đó là chỗ một lỗi ở write path hiện ra khi chưa có gì hỏng. [[dropbox-2026-compaction-magic-pocket]]
6. **Mỗi đường xoá nhanh cần một vòng đối chiếu chậm phía sau.** [[warpstream-2025-don-rac-object-storage]]
7. **Đặt replica theo cách mình sẽ tắt máy,** không chỉ theo cách máy hỏng. [[linkedin-2026-hdfs-block-placement]]
8. **Chép dữ liệu nền phải có trần,** kể cả Balancer lẫn việc phục hồi. [[yahoo-2015-cloud-object-store]] [[line-2026-noi-hai-hdfs]]

## Câu hỏi mở
- Dropbox chọn một Master trung tâm, HRT và Tigris dựa vào database giao dịch. Chưa có nguồn so hai cách trên cùng quy mô.
- SSD đón ghi hợp lý năm 2018 và bị bỏ năm 2022 ở cùng công ty; chưa có nguồn nêu ngưỡng mật độ đĩa làm nó đổi từ lợi sang hại.
- Quantcast không nêu chuyện gì xảy ra khi metaserver hỏng.
- Liên hệ: [[tach-compute-va-storage]], [[storage-engine]], [[backup-va-restore]], [[chi-phi-ha-tang]], [[failover-va-replica]], [[pipeline-du-lieu-va-analytics]].
- Liên hệ: [[cdc-va-lakehouse]] (bảng sửa được nằm trên file bất biến).
