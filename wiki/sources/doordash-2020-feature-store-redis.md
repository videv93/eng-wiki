---
type: "source"
company: "DoorDash"
year: 2020
year_note: "Bài đăng 19/11/2020, theo đường dẫn."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://doordash.engineering/2020/11/19/building-a-gigascale-ml-feature-store-with-redis/"
tags: "Redis, Feature store, Protobuf, Snappy, xxHash, YCSB"
concepts: ["nen-tang-ml", "chi-phi-ha-tang", "key-value-store", "compression"]
fulltext: true
---
# Giữ Redis cho feature store, và ép dữ liệu xuống còn hơn một phần ba (DoorDash, 2020)

**[[doordash]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://doordash.engineering/2020/11/19/building-a-gigascale-ml-feature-store-with-redis/)

> Số liệu là theo DoorDash, 2020. Benchmark so database chạy bằng Docker trên một máy Mac.

## Bối cảnh
Feature store cung cấp dữ liệu đầu vào cho model lúc chạy. Riêng xếp hạng cửa hàng đã cần hơn một triệu dự đoán mỗi giây, mỗi dự đoán vài chục feature, tức hàng chục triệu lượt đọc. Cluster Redis cũ sắp hết chỗ.

## Đổi database hay không
Họ so năm kho: Redis, Cassandra, CockroachDB, ScyllaDB, YugabyteDB. CockroachDB tốt nhất trong nhóm lưu trên đĩa, nhưng cần hơn gấp đôi số node để đạt cùng throughput. Ở tải đọc này, **CPU hết trước dung lượng**, nên ưu thế đĩa rẻ không còn.

Dưới bài có tranh luận: phía ScyllaDB cho rằng chạy trong Docker trên Mac không phản ánh database của họ.

## Thay đổi chính
1. **Gộp theo entity.** Thay vì mỗi feature một key, mỗi entity là một Redis hash. Một lệnh lấy được nhiều feature. Đây là bước lợi nhất.
2. **Rút tên feature.** Tên dài như `daf_cs_p6m_consumer2vec_emb` thành số 32 bit bằng xxHash.
3. **Mỗi kiểu một cách lưu.** Số thực giữ dạng chuỗi, vì phần lớn là 0 và chỉ tốn một byte. Embedding thì Protobuf. Danh sách số nguyên thì Protobuf rồi nén Snappy; embedding không nén vì nén không nhỏ đi.

## Kết quả
| | Trước | Sau |
|---|---|---|
| RAM cho mỗi tỉ feature | 298 GB | 112 GB |
| CPU cho mỗi 10 triệu lượt đọc/giây | 208 vCPU | 72 vCPU |

Latency đọc Redis giảm khoảng 40%; cả feature store chỉ giảm 15%.

## Cái giá
Redis hash chỉ đặt được TTL cho cả entity, nên feature cũ phải tự xoá. Tên đã băm thì không đọc được bằng mắt.

## Bài học cho SWE
- Khi so chi phí database thì tìm xem CPU hay dung lượng hết trước (vì giá mỗi GB chỉ quan trọng khi dung lượng là trần).
- Khi nén thì đo theo từng kiểu dữ liệu (vì nén embedding chỉ tốn CPU).

## Liên quan
- [[nen-tang-ml]] · [[chi-phi-ha-tang]] · [[key-value-store]] · [[compression]]
- [[dropbox-2025-feature-store-dash]] · [[uber-2023-hdfs-datanode-cache]]
