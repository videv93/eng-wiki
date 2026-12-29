---
type: "source"
company: "Airbnb"
year: 2025
year_note: "Ngày 11/8/2025 theo metadata của trang."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://airbnb.tech/infrastructure/seamless-istio-upgrades-at-scale/"
tags: "Istio, Canary, Mutating webhook, Kubernetes, VM"
concepts: ["service-mesh-va-load-balancing", "deploy-va-release-an-toan", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Nâng Istio 14 lần mà không nhờ team nào (Airbnb, 2025)

**[[airbnb]] · 2025 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://airbnb.tech/infrastructure/seamless-istio-upgrades-at-scale/)

> Số liệu là theo Airbnb, 2025.

## Bối cảnh
Airbnb chạy Istio từ 2019: hàng chục nghìn pod, hàng nghìn VM, đỉnh hàng chục triệu request mỗi giây. Một phiên bản Istio hết hỗ trợ rất nhanh, nên nâng cấp là việc lặp lại mãi.

Cách chuẩn của Istio là chạy hai control plane song song, rồi mỗi Deployment đổi nhãn `istio.io/rev` để sang bản mới. Với hàng nghìn workload, việc đó đòi mọi team sửa và deploy. Sẽ không bao giờ xong 100%, và cũng không rollback được cho tất cả.

## Thay đổi chính
Không team nào ghi phiên bản Istio trong code của mình. Một file `rollouts.yml` nói nhóm namespace nào chạy bản nào, theo phần trăm. Mỗi namespace được gán bằng consistent hashing nên kết quả ổn định.

1. Team mesh đưa control plane mới lên. Chưa workload nào nối vào, nên chưa có rủi ro.
2. Team mesh tăng phần trăm trong `rollouts.yml`.
3. Khi một team deploy, công cụ **Krispr** chèn nhãn phiên bản vào manifest ở bước CI.
4. Webhook của bản tương ứng gắn sidecar, kèm địa chỉ control plane cùng phiên bản.

Sidecar và control plane luôn **cùng phiên bản**, nên khỏi phải thử các tổ hợp chéo.

**Workload không ai deploy thì sao?** Pod nào thuộc Deployment cũ hơn hai tuần sẽ được Krispr sửa nhãn lại lúc khởi động. Node chỉ sống tối đa hai tuần, nên pod cũng vậy. Cộng lại, mọi thứ xong trong nhiều nhất bốn tuần.

**VM** không có pod thay mới. Một controller đổi tag trên VM, agent trên máy thấy tag thì cài bản mới tại chỗ. Controller chỉ nâng khi số VM không khoẻ còn dưới ngưỡng.

## Vì sao team vẫn an toàn
Nhãn được chèn lúc deploy, nên khi thấy lỗi, team rollback như mọi lần. Istio lùi theo mà không cần gọi team mesh.

## Cái giá
Cách này cần những thứ có sẵn: một abstraction sinh manifest, Krispr, và node bị thay định kỳ. Workload trên VM không tự rollback được. Cả production vẫn là một mesh duy nhất; họ định tách ra để giảm blast radius.

## Bài học cho SWE
- Khi hạ tầng chạy trong pod của người khác thì để platform chèn phiên bản (vì chờ từng team thì không bao giờ xong).
- Khi muốn nâng cấp chắc chắn kết thúc thì giới hạn tuổi của máy (vì phần không ai đụng tới sẽ tự được thay).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[deploy-va-release-an-toan]] · [[quan-ly-fleet-va-migrate-code]]
- [[achievers-2022-service-mesh-phan-1]] · [[airbnb-2026-sitar-agent-sidecar-config]]
