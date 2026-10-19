---
type: "company"
name: "Dagger"
years: "2024–2024"
sources: 1
---
# Dagger

## Mạch tiến hoá
Nguồn duy nhất của Dagger (công cụ CI) trong wiki (2024): runner CI cho chính repo của họ được sinh theo từng phiên bản engine bằng Argo CD, node do Karpenter bật theo hàng đợi, mỗi node một engine dùng chung cache cho nhiều runner; người dùng tự chọn phiên bản thay vì nâng cấp tại chỗ, chi phí EC2 giảm 80% theo Dagger [[dagger-2024-engine-eks-karpenter]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2024 | 2. Tăng trưởng | Runner + engine + node pool sinh theo release bằng Argo CD ApplicationSet; Karpenter, NVMe; chọn phiên bản qua runs-on; EC2 −80%. | [[dagger-2024-engine-eks-karpenter]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
