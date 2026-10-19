---
type: "source"
company: "Stack Overflow"
year: 2021
year_note: "Ngày đăng 2021-01-19 (trong URL); bản hiện tại là bản đăng lại cuối 2021 trong loạt bài hay nhất năm."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://stackoverflow.blog/2021/01/19/fulfilling-the-promise-of-ci-cd/"
tags: "Continuous deployment, Lead time, Feedback loop, Observability-driven development, Batching deploy, Feature flag"
concepts: ["deploy-va-release-an-toan", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Fulfilling the promise of CI/CD

**[[stack-overflow]] · 2021 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://stackoverflow.blog/2021/01/19/fulfilling-the-promise-of-ci-cd/)

> Bài quan điểm đăng trên blog của Stack Overflow, không mô tả hệ thống của Stack Overflow. Mọi nhận định dưới đây là **theo tác giả bài**.

## Bối cảnh
- Theo tác giả, ai cũng nói "CI/CD" nhưng thực ra chỉ làm CI; gần như không ai thực hành **continuous deployment**. Mục đích của CI vốn là dọn đường cho CD.

## Thay đổi chính (luận điểm)
- **Định nghĩa:** CI/CD là mọi thay đổi merge vào main được test và deploy **tự động**, sau mỗi diff, không cổng duyệt bằng tay. Mốc: khoảng **15 phút** từ merge tới production là tốt, dưới một giờ là tạm ổn; độ dự đoán được quan trọng ngang độ dài, nên cổng người duyệt bị loại.
- **Vòng xoáy đi xuống:** lead time dài → diff lớn → review chậm → đổi ngữ cảnh nhiều. Deploy bằng tay, theo chu kỳ bất định, do người khác chạy và **gom thay đổi của nhiều người** làm engineer mất liên hệ với hệ quả code của mình: không biết code khi nào lên, không biết ai chịu trách nhiệm cho thay đổi hành vi. Kết quả là phải thuê thêm người và vai trò chuyên biệt (SRE, QA, build engineer) để chữa từng triệu chứng.
- **Cách chữa:** đo, tự động hoá và dành người thật để rút ngắn khoảng "viết dòng code → code chạy ở production". Viết code kèm instrument, merge, vài phút sau xem production qua instrument đó; theo tác giả, đội làm được nhịp này bắt hơn 80% bug ngay lúc đó.
- **Với hệ cũ:** đưa app đang release hàng tháng lên mười lần mỗi ngày là khó, nhưng giữ một repo mới ở CD từ đầu thì dễ; bắt đầu từ service mới. CD còn ép các thói quen tốt: diff nhỏ, review nhanh, feature flag, tách deploy khỏi release, tương thích ngược giữa các phiên bản.

## Vì sao
- Theo tác giả, đây trông như vấn đề con người nên bị xử lý bằng công cụ quản lý (thêm headcount), và khó thuyết phục cấp trên vì phải chấp nhận chậm roadmap ngắn hạn, đi ngược bản năng "chậm lại cho an toàn" ([[deploy-va-release-an-toan]]).

## Bài học cho SWE
- Đo lead time từ merge tới production như một chỉ số chính, không chỉ thời gian build CI ([[ci-va-build-quy-mo-lon]]).
- Gom nhiều thay đổi vào một lần deploy phá trách nhiệm theo thay đổi; deploy từng thay đổi giữ được người viết ở cạnh hệ quả.
- Nhận định "80% bug bắt được ngay" là của tác giả, không có số liệu đi kèm.

## Liên quan
- [[monzo-2022-deploy-100-lan-ngay]] (một đội làm được nhịp deploy liên tục) · [[airbnb-2020-test-pipeline-soa]] (đẩy test sâu sang CD)
- [[deploy-va-release-an-toan]] · [[ci-va-build-quy-mo-lon]]
