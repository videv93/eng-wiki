---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-06-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://engineering.fb.com/2024/06/12/data-infrastructure/training-large-language-models-at-scale-meta/"
tags: "LLM training, GenAI, GPU, Grand Teton, HBM3, Air cooling, RoCE, InfiniBand, Collective, Recursive doubling, Load balancing, Hardware failure, Checkpoint, Llama 3"
concepts: ["nen-tang-ml", "do-tin-cay-va-multi-region"]
fulltext: true
---
# How Meta trains large language models at scale (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/06/12/data-infrastructure/training-large-language-models-at-scale-meta/)

> Theo Meta, năm 2024. Bài không nêu tỉ lệ lỗi phần cứng hay thời gian khôi phục đo được.

## Bối cảnh
- Trước GenAI, Meta train rất nhiều model recommendation, mỗi model cần tương đối ít GPU. GenAI đảo lại: ít job hơn nhưng mỗi job cực lớn.
- Job càng nhiều GPU càng dễ bị phần cứng hỏng làm gián đoạn, và vài GPU trao đổi chậm kéo cả job chậm theo.

## Thay đổi chính
1. **Phần cứng**: không kịp thiết kế mới, Meta sửa Grand Teton với H100: TDP GPU 700 W, HBM3, vẫn làm mát bằng khí vì không kịp đổi hạ tầng làm mát, nên phải sửa thiết kế nhiệt và validate lại.
2. **Data hall**: dời service phụ như reader ra ngoài để nhồi tối đa rack GPU trong giới hạn điện và network.
3. **Độ tin cậy**: giữ capacity dự phòng để restart job ngay; theo dõi lỗi hay gặp: GPU rơi khỏi PCIe, UCE của DRAM và SRAM (RMA khi vượt ngưỡng vendor), cáp network.
4. **Network**: hai cluster 24.000 GPU, một RoCE tối ưu cho thời gian dựng, một InfiniBand tối ưu cho full-bisection bandwidth.
5. **Giao tiếp**: gán từng kiểu parallelism (model, data, pipeline) vào một tầng topology; collective theo topology bằng recursive doubling hoặc halving thay vì ring; thêm load balancing cho các fat flow.

## Vì sao
- Cluster RoCE cũ lớn nhất chỉ 4.000 GPU; cluster InfiniBand có 16.000 GPU nhưng là cluster nghiên cứu, không gắn vào production. Không bên nào rõ ràng thắng, nên Meta dựng cả hai để học từ vận hành. Sau khi tinh chỉnh, hai bên cho hiệu năng tương đương; model lớn nhất của Llama 3 train trên RoCE.
- Số lỗi tăng theo kích thước cluster, và job trải hết cluster thì một máy hỏng làm dừng tất cả.
- Cái giá theo bài: mọi thay đổi phần cứng phải nằm trong ràng buộc sẵn có với lịch gấp; điện và làm mát không đổi nhanh được.

## Bài học cho SWE
- Khi một job trải trên toàn cluster, giữ sẵn capacity dự phòng và theo dõi lỗi theo từng máy, vì một máy hỏng là dừng cả job.
- Khi hai lựa chọn hạ tầng đều có rủi ro chưa biết, dựng cả hai và đo trong vận hành thật, vì kinh nghiệm ở quy mô nhỏ hơn không trả lời được.

## Liên quan
- [[nen-tang-ml]] · [[do-tin-cay-va-multi-region]]
- [[meta-2024-genai-infrastructure]] · [[meta-2025-do-tin-cay-phan-cung-ai]] · [[meta-2020-hardware-remediation]]
