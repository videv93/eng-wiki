---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-05-26 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 68)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2026/05/26/ml-applications/silvertorch-index-as-model-new-retrieval-paradigm-recommendation-systems/"
tags: "SilverTorch, Retrieval, Recommendation, ANN, Bloom filter, Int8, PyTorch, GPU, TorchRec, Streaming update"
concepts: ["vector-search-va-index-ann", "nen-tang-ml", "monolith-va-microservices"]
fulltext: true
---
# SilverTorch: Index as Model — A New Retrieval Paradigm for Recommendation Systems (2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/05/26/ml-applications/silvertorch-index-as-model-new-retrieval-paradigm-recommendation-systems/) · paper SIGIR 2026: [arXiv 2511.14881](https://arxiv.org/abs/2511.14881)

> Số liệu là theo Meta, năm 2026.

## Bối cảnh
- Retrieval của hệ recommendation phải lọc từ hàng triệu item (reels, ảnh) xuống vài nghìn cho ranking trong dưới 100 ms.
- Kiến trúc cũ là một mesh microservice: orchestrator gọi service user tower (tính user embedding), service retrieval (ANN bằng FAISS và lọc eligibility bằng inverted index, phần lớn C++) và service scoring, rồi gộp kết quả.
- Cách đó chạm trần vì ba lý do. Mỗi hop tốn network round trip và serialization ngay trong budget 100 ms. User model, item index và luật lọc deploy theo nhịp riêng, nên có lúc embedding user v2 được so với index v1. ML engineer viết PyTorch còn infra engineer viết C++, mỗi ý tưởng phải dịch qua hai môi trường mất nhiều tuần. Tăng tốc từng service (như Faiss-GPU) không gỡ được trần này.

## Thay đổi chính
- **Index as Model**: mọi thành phần retrieval (index, filter, scoring, user tower) thành tensor hoặc `nn.Module` trong một model PyTorch duy nhất; một artifact để deploy, một forward pass mỗi request.
  1. **Model** nhận request khi user mở app và tính user embedding.
  2. **Bloom index filter** kiểm eligibility (ngôn ngữ, quốc gia, policy) bằng phép bit trên chữ ký gắn cho item lúc đăng.
  3. **Fused Int8 ANN** chọn các cluster hứa hẹn rồi chỉ tìm trong item đã qua filter.
  4. **Neural reranking** và **multi-task scoring** chấm nhiều hành vi (like, share, comment) thành một composite score.
  5. **Model** trả danh sách candidate cho ranking.
- **Viết lại, không bọc lại**: inverted index chạy kém trên GPU vì posting list dài ngắn khác nhau gây warp divergence, nên được thay bằng Bloom index; ANN lưu embedding Int8 (khoảng một nửa memory so với 16 bit) và chạy bằng một fused kernel.
- **Scale**: tận dụng memory hierarchy của một GPU trước, rồi nhiều GPU trong host, rồi document sharding giữa host; embedding table lớn shard bằng TorchRec.
- **Freshness**: model đầy đủ publish theo chu kỳ; giữa hai lần, một streaming service sửa tại chỗ các tensor (item mới, feature, eligibility) mà không dừng serving.

## Vì sao
- Khi filter, ANN và scoring cùng nằm trong một graph và chia memory GPU, có thể co-design kiểu "probe cluster trước, lọc trong cluster, chỉ chấm item còn lại"; theo bài, riêng bước này giảm compute của filter thêm 30 lần, điều mà các service tách rời không làm được.
- Bỏ data movement giữa service để dành budget latency cho compute, nên retrieval trả được nhiều candidate hơn một đến hai bậc độ lớn và chạy được reranking bằng neural network sớm trong pipeline.
- Một codebase PyTorch nên hưởng luôn các tối ưu như `torch.compile`; theo bài, thời gian đưa một cải tiến ra production giảm từ vài tuần xuống vài ngày.
- Kết quả trên workload 80 triệu item, replay traffic thật cùng budget latency: so với baseline FAISS-CPU, compute cost efficiency 20,9 lần (13,35 lần khi bật reranking), FAISS-GPU chỉ 5,9 lần; throughput gấp 23,7 lần một baseline nhiều service cùng kiến trúc model. Int8 ANN không mất recall đo được ở 64 probe và top-2048.
- Bài không nêu cái giá vận hành: blast radius khi một model gánh mọi bước, chi phí GPU so với CPU, hay cách rollback khi streaming update làm hỏng tensor.

## Bài học cho SWE
- Khi các bước của một pipeline latency thấp luôn chạy cùng nhau và trao nhau dữ liệu lớn, gộp chúng vào một process hoặc một graph, vì mỗi ranh giới service tốn round trip và chặn tối ưu xuyên bước.
- Khi chuyển một thuật toán CPU sang GPU, thiết kế lại theo memory layout và kiểu song song của GPU, vì cấu trúc dữ liệu tốt trên CPU (như posting list độ dài lệch nhau) có thể làm GPU chạy không đều.
- Khi index nằm trong artifact deploy, tách đường cập nhật freshness (streaming vào tensor) khỏi chu kỳ publish model, vì chờ publish đầy đủ sẽ làm nội dung mới chậm xuất hiện.

## Liên quan
- [[vector-search-va-index-ann]] · [[nen-tang-ml]] · [[monolith-va-microservices]]
- [[meta-2026-adaptive-ranking-model]] · [[meta-2025-instagram-1000-models]]
