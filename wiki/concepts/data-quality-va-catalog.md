---
type: concept
name: Data quality và data catalog
sources: [linkedin-2019-datahub, spotify-2020-data-discovery, slack-2021-data-lineage, linkedin-2019-data-pipeline-monitoring, netflix-2019-data-lineage, lyft-2019-amundsen, shopify-2020-data-discovery, uber-2020-data-quality-monitor, meta-2020-nemo, linkedin-2020-metadata-architectures, uber-2021-data-quality-platform, linkedin-2022-data-health-monitor, meta-2022-static-analysis-sql-queries, notion-2024-lich-su-data-catalog, meta-2025-data-lineage-privacy-flows, grab-2026-data-mesh-certification, grab-2026-data-mesh-dpi]
---
# Data quality và data catalog

## Bài toán
Service hỏng thì có lỗi 500. Dữ liệu hỏng thì không có gì cả: job vẫn xanh, dashboard vẫn hiện số, chỉ là số sai. Người phát hiện thường là người dùng, sau vài ngày.

Ba câu hỏi đi cùng nhau:

- **Bảng này có tin được không?** (data quality)
- **Nó từ đâu ra, ai đang dùng nó?** (lineage)
- **Có bảng nào đúng thứ tôi cần không?** (catalog)

## Diễn tiến theo thời gian
- **2016→2019 · LinkedIn:** WhereHows viết lại thành DataHub: nguồn tự đẩy metadata, mọi thay đổi phát event. [[linkedin-2019-datahub]]
- **2017→2020 · Spotify:** Lexikon đã có 75% data scientist dùng mà tìm dữ liệu vẫn khó; xếp theo lượt dùng và chỉ ra người rành. [[spotify-2020-data-discovery]]
- **2018→2021 · Slack:** lineage tới mức cột, rút từ câu SQL của task Airflow đã chạy xong. [[slack-2021-data-lineage]]
- **2019 · LinkedIn:** job báo thành công mà dữ liệu ngừng tiến 1,5 ngày; chuyển sang đo lag và mất dữ liệu theo dataset. [[linkedin-2019-data-pipeline-monitoring]]
- **2019 · Netflix:** gom lineage từ log của từng engine, bù chỗ hổng bằng access log của S3. [[netflix-2019-data-lineage]]
- **2019 · Lyft:** Amundsen xếp bảng theo số lần được query; ai cũng thấy bảng tồn tại, chỉ người có quyền thấy nội dung. [[lyft-2019-amundsen]]
- **2020 · Shopify:** tự xây Artifact, kéo metadata vì các team chưa rảnh làm API. [[shopify-2020-data-discovery]]
- **2020 · Uber:** gộp hàng trăm số đo của một bảng thành một điểm bất thường mỗi ngày. [[uber-2020-data-quality-monitor]]
- **2020 · Facebook:** Nemo thêm điểm tin cậy cho từng bảng, tính từ lượt dùng và độ mới. [[meta-2020-nemo]]
- **2020 · LinkedIn:** chia catalog thành ba thế hệ: crawler, push API, rồi changelog. [[linkedin-2020-metadata-architectures]]
- **2021 · Uber:** bốn loại test chuẩn sinh tự động; incident tự đóng khi test pass lại. [[uber-2021-data-quality-platform]]
- **2021→2022 · LinkedIn:** đoán nhịp của mọi dataset từ metadata, người dùng tự đặt ngưỡng báo. [[linkedin-2022-data-health-monitor]]
- **2022 · Meta:** phân tích mọi câu SQL bằng một cây chung để dựng lineage từ cột sang cột. [[meta-2022-static-analysis-sql-queries]]
- **2024 · Notion:** catalog ít người dùng vì dữ liệu nguồn không có schema; bắt khai kiểu ngay lúc tạo event. [[notion-2024-lich-su-data-catalog]]
- **2025 · Meta:** lineage cho dữ liệu nhạy cảm, ghép phân tích code với đo lúc chạy. [[meta-2025-data-lineage-privacy-flows]]
- **2026 · Grab:** trạng thái chứng nhận của bảng được tính lại từ event, không gán tay. [[grab-2026-data-mesh-certification]]
- **2026 · Grab:** chỉ vi phạm hợp đồng dữ liệu mới thành incident; 86,9% tự giải quyết. [[grab-2026-data-mesh-dpi]]

## Các lựa chọn và đánh đổi
**Bắt dữ liệu hỏng bằng gì?**

| Cách | Bắt được | Bỏ sót hoặc tốn | Nguồn |
|---|---|---|---|
| Nhìn metadata (giờ tới, số dòng, schema) | Trễ, thiếu, đổi schema, trên mọi bảng | Giá trị sai | [[linkedin-2022-data-health-monitor]] |
| Test theo chuẩn có ngưỡng | Trễ, thiếu, trùng, lệch giữa hai datacenter | Cần metadata đúng, như primary key | [[uber-2021-data-quality-platform]] |
| So với lịch sử của chính bảng | Điều chưa ai nghĩ ra để viết test | Chưa nói nguyên nhân; cần đủ lịch sử | [[uber-2020-data-quality-monitor]] |
| Hợp đồng giữa bên tạo và bên dùng | Đúng thứ bên dùng cần | Phải có người viết hợp đồng | [[grab-2026-data-mesh-dpi]] [[grab-2026-data-mesh-certification]] |

**Lineage lấy từ đâu?**

| Nguồn | Được | Mất | Ai dùng |
|---|---|---|---|
| Phân tích câu SQL | Tới mức cột, tự động | Không thấy job không viết bằng SQL | [[slack-2021-data-lineage]] [[meta-2022-static-analysis-sql-queries]] |
| Plan và log của engine | Không cần sửa job | Hỏng khi engine lên phiên bản | [[netflix-2019-data-lineage]] |
| Access log của storage | Thấy quan hệ mà nguồn khác bỏ sót | Nguồn không nêu mức chi tiết | [[netflix-2019-data-lineage]] |
| Đo lúc chạy, so giá trị ở hai đầu | Thấy cả trong code ứng dụng | Chỉ là mẫu, có nhiễu, cần người duyệt | [[meta-2025-data-lineage-privacy-flows]] |

**Metadata vào catalog bằng cách nào?**

| Cách | Được | Mất | Nguồn |
|---|---|---|---|
| Pull, crawler định kỳ | Một team làm được, ra mắt nhanh | Cũ, dễ gãy, dồn tải lên nguồn | [[shopify-2020-data-discovery]] [[linkedin-2020-metadata-architectures]] |
| Push từ nguồn | Mới, có hợp đồng rõ | Mọi team nguồn phải làm thêm việc | [[linkedin-2019-datahub]] |
| Push kèm changelog | Dựng lại được index, hệ khác phản ứng theo | Nhiều thành phần để vận hành | [[linkedin-2020-metadata-architectures]] [[grab-2026-data-mesh-certification]] |

## Quy tắc rút ra
1. **Job xanh không có nghĩa là dữ liệu đúng.** Đo trên dataset: tới lúc nào, đủ không. [[linkedin-2019-data-pipeline-monitoring]]
2. **Phủ rộng bằng thứ tự động trước, viết test riêng sau.** [[linkedin-2022-data-health-monitor]] [[uber-2021-data-quality-platform]]
3. **Một nguyên nhân, một alert.** Trễ thì chặn alert thiếu; nhiều số đo thì gộp lại. [[uber-2021-data-quality-platform]] [[uber-2020-data-quality-monitor]]
4. **Ngưỡng thuộc về người dùng dữ liệu.** [[linkedin-2022-data-health-monitor]] [[grab-2026-data-mesh-dpi]]
5. **Nối kết quả test vào chỗ dữ liệu đi qua.** Alert chỉ báo cho người; ETL manager dừng được pipeline trước khi dữ liệu xấu lan đi. [[uber-2021-data-quality-platform]]
6. **Metadata tốt nhất là thứ không ai phải viết.** Lượt dùng, query thật, SQL đã chạy. [[spotify-2020-data-discovery]] [[lyft-2019-amundsen]] [[slack-2021-data-lineage]]
7. **Chủ sở hữu và schema phải có từ lúc tạo dữ liệu.** Catalog không bù được cho nguồn trống. [[notion-2024-lich-su-data-catalog]]

## Câu hỏi mở
- Bao nhiêu lỗi dữ liệu bị bỏ sót? Uber 2021 nói bắt được khoảng 90%, LinkedIn 2022 nói hơn 98% alert là đúng. Hai số đo hai việc khác nhau: số đầu là recall, số sau là precision.
- Push hay pull? LinkedIn 2019 nói push tốt hơn, Shopify 2020 chọn pull để ra mắt nhanh, Netflix 2019 dùng pull là chính. Chưa có nguồn kể chi phí của việc chuyển từ pull sang push.
- Test nên dừng pipeline hay chỉ báo? Uber có cả hai, nhưng chưa nguồn nào nêu cái giá khi dừng nhầm.
- Xếp bảng theo lượt dùng có làm bảng cũ mãi đứng đầu không? Chưa nguồn nào đo.
- Liên hệ: [[pipeline-du-lieu-va-analytics]], [[olap-va-query-engine]], [[observability-va-monitoring]], [[cdc-va-lakehouse]], [[data-retention-va-xoa-du-lieu]], [[ha-tang-tim-kiem]].
