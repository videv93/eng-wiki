---
type: "source"
company: "Shopify"
year: 2020
year_note: "Ngày đăng 2020-07-21 (`datePublished`)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://shopify.engineering/solving-data-discovery-challenges-shopify"
tags: "Data discovery, Elasticsearch, Graph database, GraphQL, Lineage"
concepts: ["data-quality-va-catalog", "chi-phi-ha-tang"]
fulltext: true
---
# Tự xây catalog, và chọn cách pull vì các team đang bận (Shopify, 2020)

**[[shopify]] · 2020 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://shopify.engineering/solving-data-discovery-challenges-shopify)

> Số liệu là theo Shopify, 2020; khảo sát nội bộ.

## Bối cảnh
Muốn biết đã có bảng nào dùng được chưa, người ở Shopify phải hỏi trên Slack, đọc code, lục log. 80% team dữ liệu nói việc đó cản công việc của họ. Chỉ **16%** thấy mình hiểu một thay đổi sẽ ảnh hưởng tới ai.

## Thay đổi chính
Artifact ra mắt đầu 2020, là chỗ tìm bảng, báo cáo, dashboard kèm chủ sở hữu, lượt dùng và lineage.

1. Job định kỳ kéo metadata từ các hệ dữ liệu.
2. Nó đổi về một model chung và dựng dependency graph.
3. Elasticsearch lo tìm kiếm, graph database lo lineage.
4. Giao diện đọc qua GraphQL.

Trang đầu xếp sẵn theo lượt dùng, để người chưa biết tìm gì cũng có chỗ bắt đầu.

## Ba quyết định
| Câu hỏi | Chọn | Vì sao |
|---|---|---|
| Mua hay xây | Xây | Công cụ có sẵn quản được một phần loại dữ liệu, thiếu lượt dùng và quy trình thay đổi; mua về vẫn phải sửa nhiều |
| Push hay pull | Pull | Tốt nhất là mỗi hệ tự mở API metadata, nhưng các team đã kín việc; pull thì ra mắt được ngay |
| Làm loại nào trước | Bảng query được, kèm báo cáo phía sau | Dùng nhiều, có ích rõ, dễ nối |

## Kết quả
| Khảo sát team dữ liệu | Trước | Sau |
|---|---|---|
| Việc tìm dữ liệu cản công việc | 80% | 41% |
| Hiểu thay đổi của mình ảnh hưởng ai | 16% | 46% |

Hơn 30% team dữ liệu dùng mỗi tuần, so với mục tiêu 20%.

## Cái giá
Pull là tạm: Shopify dự tính sau này mỗi hệ sẽ có API metadata. Nhiều loại dữ liệu chưa có trong bản đầu, và chưa báo được cho người phía sau khi có thay đổi. Sau khi có công cụ, vẫn hơn một nửa chưa thấy mình hiểu ảnh hưởng của thay đổi.

## Bài học cho SWE
- Khi cách tốt nhất cần mọi team khác làm thêm việc thì chọn cách tự mình làm được trước (vì có bản chạy được mới có lý do để xin API).
- Khi làm công cụ nội bộ thì khảo sát trước và sau bằng cùng câu hỏi (vì lượt dùng không cho biết vấn đề đã bớt chưa).

## Liên quan
- [[data-quality-va-catalog]]
- [[chi-phi-ha-tang]]
- [[spotify-2020-data-discovery]] · [[linkedin-2020-metadata-architectures]] (xếp Artifact vào thế hệ đầu, kéo bằng crawler)
