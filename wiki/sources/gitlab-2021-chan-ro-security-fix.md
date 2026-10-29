---
type: "source"
company: "GitLab"
year: 2021
year_note: "Ngày đăng 2021-01-04 (`datePublished`, hiện trên trang). Log trong bài cho thấy lỗi phụ xảy ra tháng 9/2020."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://about.gitlab.com/blog/how-we-prevented-security-fixes-leaking-into-our-public-repositories/"
tags: "Push mirror, Security fork, Gitaly, git fetch vs ls-remote, Feature flag, Experiment, Race condition, Security release"
concepts: ["bao-mat-ha-tang-va-secret", "deploy-va-release-an-toan"]
fulltext: true
---
# How we prevented security fixes leaking into our public repositories

**[[gitlab]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://about.gitlab.com/blog/how-we-prevented-security-fixes-leaking-into-our-public-repositories/)

## Bối cảnh
- GitLab làm việc "công khai mặc định", trừ bản vá bảo mật (làm công khai là lộ lỗ hổng trước khi có bản vá). Mỗi project công khai có một **fork Security riêng tư**; repo công khai (Canonical) được **push mirror** sang fork đó để người sửa lỗi luôn làm trên code mới nhất. Mirroring do Gitaly (server xử lý mọi lời gọi Git) thực hiện.
- Để biết object nào bên đích còn thiếu, GitLab **`fetch` remote** rồi mới push. Hệ quả: mọi object của repo Security được lưu trên đĩa của repo **công khai**. Ai biết SHA của commit vá lỗi là xem được nó trong repo công khai.
- SHA khó đoán, nhưng trang Help của GitLab.com **hiện SHA đang chạy**, và GitLab luôn deploy bản vá lên GitLab.com trước để kiểm. Trong lúc làm security release, bất kỳ user đăng nhập nào cũng bấm vào SHA đó và xem toàn bộ cây mã, kể cả bản vá.

## Thay đổi chính
- **Tạm thời:** dừng mirroring ngay khi bản vá được merge, bật lại khi release xong. Hết rò, nhưng "dừng thế giới": fork Security tụt lại, dễ xung đột giữa tính năng mới và bản vá. Phương án ẩn SHA khỏi trang Help bị loại vì chỉ là che giấu.
- **Nguyên nhân gốc:** một staff engineer nhận ra branch dùng `fetch` còn tag thì dùng `ls-remote` (chỉ liệt kê ref, không tải object). Dùng `ls-remote` cho cả branch thì commit của mirror không còn nằm trên đĩa repo công khai.
- **Đổi thận trọng vì mirroring là critical path:**
  1. *Thí nghiệm:* giữ nguyên hành vi cũ, khi bật feature flag thì **lấy thêm** thông tin bằng `ls-remote`, so với kết quả cũ, log khác biệt. Chạy trên GitLab.com khoảng một tháng, không có khác biệt lớn.
  2. *Tách hai đường theo flag:* tắt là đường cũ, bật là đường mới; bật và theo dõi hai tuần.
  3. Bản self-managed phát hành với flag **bật mặc định** (dễ lùi nếu hỏng), rồi xoá flag và đường cũ.
- **Lỗi phụ sau khi đổi:** email báo push mirror hỏng nhưng kiểm lại thì bình thường, kéo dài khoảng hai tháng; thành vấn đề thật khi một công cụ mới dựa vào trạng thái mirror. Thêm log thì thấy repo **nhận** (Security) có vẻ **đi trước** repo nguồn: với số branch/tag rất lớn, `ls-remote` chạy lâu tới mức trong lúc đó repo nguồn đã nhận push mới, làm danh sách ref local (lấy trước) lỗi thời. Sửa bằng cách **đảo thứ tự**: lấy ref remote trước, local sau.

## Vì sao
- Theo GitLab, đổi một chức năng găng như mirroring cần bằng chứng từ traffic thật (chạy song song, so sánh) trước khi thay, và cần đường lùi ở từng bước.

## Bài học cho SWE
- Một thao tác "chỉ để so sánh" (`fetch`) có thể có tác dụng phụ bảo mật: dữ liệu riêng tư bị kéo sang nơi công khai.
- Khi so hai ảnh chụp trạng thái lấy ở hai thời điểm, thứ tự lấy quyết định có race hay không: lấy cái chậm hoặc cái ít đổi trước.
- Mẫu đổi hành vi an toàn: shadow run và so (shadow) → flag tách đường → bật mặc định có đường lùi → xoá code cũ.

## Liên quan
- [[gitlab-2019-tyranny-of-the-clock]] · [[stripe-2026-test-microservice-bang-spark-phan-2]] (so bản cũ và mới trên dữ liệu thật) · [[rust-2026-miri-cache-lo-secret]] (rò qua hạ tầng phụ)
- [[bao-mat-ha-tang-va-secret]] · [[deploy-va-release-an-toan]]
