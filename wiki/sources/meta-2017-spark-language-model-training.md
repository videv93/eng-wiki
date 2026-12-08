---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-02-07 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2017/02/07/core-infra/using-apache-spark-for-large-scale-language-model-training/"
tags: "Apache Spark, RDD, Hive, HQL, TRANSFORM, N-gram, Language model, Data skew, Sharding, Progressive sharding, Smoothing, Scala, pipe(), OOM"
concepts: ["pipeline-du-lieu-va-analytics", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Using Apache Spark for large-scale language model training (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2017/02/07/core-infra/using-apache-spark-for-large-scale-language-model-training/)

> Theo Facebook, 2017. Cùng mảng data warehouse: [[meta-2014-data-warehouse-300-pb]].

## Bối cảnh
- Facebook train N-gram language model (ví dụ 5-gram) cho caption tự động của video đăng lên page và để phát hiện page có tên địa điểm kém chất lượng. Dataset càng lớn thì model càng chính xác, vì phủ được nhiều N-gram hiếm.
- Pipeline cũ chạy trên Hive: N-gram count shard theo history hai từ cuối, `TRANSFORM` gọi code C++ ước lượng model con theo từng nguồn data, cuối cùng nội suy có trọng số thành một model. Nó dựng được 5-gram với vài tỷ N-gram, nhưng tăng dataset thì thời gian end-to-end ra ngoài mức chấp nhận được.
- SQL không hợp với bài toán: các query cho mỗi model con gần giống nhau nên phải nhân bản, query càng thêm clause càng khó đọc, và sửa một phần phải chạy lại cả pipeline để kiểm regression. Viết Hadoop job thì linh hoạt hơn nhưng tốn nhiều thời gian và cần chuyên môn Hadoop.

## Thay đổi chính
1. **Giữ binary C++, chỉ đổi engine:** viết lại thuật toán bằng Scala hay Java là việc lớn, nên Spark gọi đúng các binary cũ qua `pipe()`. Không phải giữ hai bản logic C++, và user không thấy khác. Input và output vẫn là bảng Hive; data trung gian ghi xuống local disk của node. Ứng dụng khoảng 1.000 dòng Scala, sinh hơn 100 stage tuỳ số nguồn data.
2. **Dùng RDD thay vì Spark SQL** để tự điều khiển partition của data trung gian và việc sinh shard.
3. **Progressive sharding chống data skew:** lượt đầu shard theo history một từ, chỉ cần chia sẻ unigram (nhỏ hơn nhiều so với bigram) và chỉ xử lý shard dưới một ngưỡng kích thước. Lượt hai shard theo hai từ, chỉ chia sẻ các bigram chưa xử lý; phần còn dư sang lượt ba với ba từ. Theo bài, thường ba lượt là đủ cho dataset rất lớn.
4. **Chỉnh số shard động:** lượt đầu dùng một số shard định trước đủ lớn để hầu hết shard nhỏ, mỗi shard một Spark task; các lượt sau tính số shard theo lượng N-gram còn lại.
5. **Một ứng dụng Spark dùng chung** cho các pipeline với nguồn data và config khác nhau, tự bỏ bước theo config: không bật entropy pruning thì bỏ re-estimation; có count-cutoff thì gộp N-gram ít gặp thành một N-gram wildcard để giảm storage.

## Vì sao
- Smoothing cần count của mọi N-gram cùng history và các N-gram bậc thấp hơn, nên các N-gram ngắn nằm trong một "0-shard" phải gửi tới mọi node. Shard theo hai từ cân tải tốt hơn, nhưng với dataset lớn thì 0-shard to: phát nó tới mọi node làm chậm job, và khó đoán memory nên job có thể OOM giữa chừng. Cấp thêm memory trước không bảo đảm job ổn định và làm phí memory của cluster, vì không phải job nào cũng cần hơn mức trung bình.
- Trên Spark, dataset lớn gây executor bị đánh dấu lost vì mất heartbeat, executor OOM, GC dày, shuffle service OOM và giới hạn 2GB mỗi block; Facebook quy tất cả về data skew. Progressive sharding giữ phần chia sẻ nhỏ ở mỗi lượt, và Hive không cho điều khiển ở mức thấp này.
- Kết quả: pipeline Spark xử lý được lượng data gấp nhiều lần mức đỉnh của Hive, ví dụ train trên data gấp 15 lần ra model 19,2 tỷ N-gram trong vài giờ. Bài so CPU time, CPU reservation time và latency qua chart, và nói pipeline Spark không dịch 1:1 từ Hive mà có thêm tối ưu.
- Bài không nêu cái giá của pipeline Spark hay số liệu CPU cụ thể (chỉ có chart); phương án bị loại là viết Hadoop job, vì tốn thời gian và cần chuyên môn Hadoop.

## Bài học cho SWE
- Khi chuyển pipeline có logic lõi viết sẵn (ở đây C++) sang engine mới thì gọi lại binary cũ thay vì viết lại (vì không phải giữ hai bản logic và migration trong suốt với user).
- Khi mọi shard cần chung một phần data mà phần đó phình theo độ chi tiết của shard key thì shard theo nhiều lượt, key thô trước, chỉ đẩy shard quá ngưỡng sang lượt mịn hơn (vì 0-shard lớn làm job chậm và OOM khó đoán).

## Liên quan
- [[pipeline-du-lieu-va-analytics]] · [[hot-partition-va-thundering-herd]]
- [[meta-2014-data-warehouse-300-pb]]
