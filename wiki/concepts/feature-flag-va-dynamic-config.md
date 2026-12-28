---
type: concept
name: Feature flag và dynamic config
sources: [meta-2010-outage-config-error, dropbox-2017-stormcrow-feature-gate, grab-2018-feature-toggle-sdk, uber-2021-flipr-dynamic-config, github-2021-feature-flag, gitlab-2021-haproxy-state-file, grab-2024-giam-ram-sdk-config, meta-2024-mobileconfig-meta-mixed-reality-mr, cloudflare-2025-outage-18-11-feature-file, cloudflare-2025-outage-5-12-killswitch, airbnb-2026-dynamic-config-an-toan, airbnb-2026-sitar-agent-sidecar-config, doordash-2026-don-feature-flag-bang-agent, uber-2020-piranha-xoa-flag]
---
# Feature flag và dynamic config

## Bài toán
Deploy mất từ vài phút tới vài giờ, còn đổi config mất vài giây. Vì thế flag và config động là cách nhanh nhất để tắt một tính năng hỏng. Cũng vì thế chúng là cách nhanh nhất để **làm hỏng mọi nơi cùng lúc**. Ba việc phải giải: giao config tới mọi process, giữ nó đọc được khi hệ config sập, và kiểm soát thay đổi như kiểm soát code.

## Diễn tiến theo thời gian
- **2010 · Facebook:** hệ tự sửa config coi giá trị gốc là sai, mọi client cùng hỏi database; site sập khoảng 2,5 giờ. [[meta-2010-outage-config-error]]
- **2017 · Dropbox:** Stormcrow đẩy file JSON tới mọi server thay cho query database; bài học là không làm I/O trong điều kiện của gate. [[dropbox-2017-stormcrow-feature-gate]]
- **2018 · Grab:** thay Redis dùng chung bằng SDK kéo config từ S3 và quyết định trong process. [[grab-2018-feature-toggle-sdk]]
- **2020 · Uber:** Piranha tìm flag không đổi khoảng 8 tuần, sinh diff xoá và giao cho người tạo flag. [[uber-2020-piranha-xoa-flag]]
- **2021 · Uber:** Flipr giao hơn 350.000 property qua gateway và host agent ghi xuống đĩa; rollout theo phạm vi vật lý, tự rollback. [[uber-2021-flipr-dynamic-config]]
- **2021 · GitHub:** chọn đối tượng để bật flag: user cho giao diện, repository cho dữ liệu. [[github-2021-feature-flag]]
- **2021 · GitLab:** file state của HAProxy ghi đè port mới trong config, không báo lỗi nào. [[gitlab-2021-haproxy-state-file]]
- **2024 · Grab:** một file config chung hơn 100 MB bắt mọi service decode lại khi có thay đổi; chia theo service và thêm changelog. [[grab-2024-giam-ram-sdk-config]]
- **2024 · Meta:** một service trên thiết bị lấy config cho mọi app, có thin client cho kính. [[meta-2024-mobileconfig-meta-mixed-reality-mr]]
- **2025 · Cloudflare:** file feature sinh tự động to gấp đôi, lan toàn network và làm proxy panic. [[cloudflare-2025-outage-18-11-feature-file]]
- **2025 · Cloudflare:** hai tuần sau, một killswitch đi qua config toàn cục chạm vào nhánh code chưa từng chạy. [[cloudflare-2025-outage-5-12-killswitch]]
- **2026 · Airbnb:** config là code với PR và schema; control plane quyết rollout, tách khỏi phần giao hàng. [[airbnb-2026-dynamic-config-an-toan]]
- **2026 · Airbnb:** sidecar khởi động từ snapshot S3 rồi chỉ kéo phần thay đổi. [[airbnb-2026-sitar-agent-sidecar-config]]
- **2026 · DoorDash:** hơn 60.000 flag, hơn một nghìn đã chết; agent dọn, người xác nhận giá trị đích. [[doordash-2026-don-feature-flag-bang-agent]]

## Các lựa chọn và đánh đổi
| Cách giao config | Được | Mất | Nguồn |
|---|---|---|---|
| Hỏi kho chung mỗi lần, có cache | Đơn giản | Kho chung thành single point of failure | [[grab-2018-feature-toggle-sdk]] |
| Đẩy file tới mọi server | Đọc cục bộ, không cần network | Cần một hệ push; lan nhanh cả bản sai | [[dropbox-2017-stormcrow-feature-gate]], [[cloudflare-2025-outage-18-11-feature-file]] |
| SDK tự kéo vào RAM | Không cần agent | Mỗi process trả RAM và CPU cho bản sao | [[grab-2024-giam-ram-sdk-config]] |
| Agent hay sidecar ghi ra đĩa | Chạy tiếp khi hệ config sập; nâng cấp tách khỏi app | Thêm một process trên mỗi host hay pod | [[uber-2021-flipr-dynamic-config]], [[airbnb-2026-sitar-agent-sidecar-config]] |

## Quy tắc rút ra
1. **Đọc từ bản cục bộ, giữ giá trị tốt gần nhất.** Hệ config sập không được kéo sản phẩm theo. [[uber-2021-flipr-dynamic-config]] [[airbnb-2026-dynamic-config-an-toan]]
2. **Config rollout theo bậc như code,** kể cả config do máy sinh và thay đổi trông vô hại. [[cloudflare-2025-outage-18-11-feature-file]] [[cloudflare-2025-outage-5-12-killswitch]]
3. **Nơi đọc phải kiểm config và biết làm gì khi nó hỏng.** Bỏ qua hay dùng bản cũ, đừng dừng process. [[cloudflare-2025-outage-5-12-killswitch]]
4. **Test cả đường tắt.** Killswitch chưa thử với một loại đối tượng thì chưa phải killswitch của nó. [[cloudflare-2025-outage-5-12-killswitch]]
5. **Bật flag theo chủ của dữ liệu.** [[github-2021-feature-flag]]
6. **Flag có ngày gỡ.** Không gỡ thì mỗi flag để lại một nhánh có thể bị bật nhầm. [[doordash-2026-don-feature-flag-bang-agent]]

## Câu hỏi mở
- Threat intelligence cần tới mọi server trong vài phút; chưa có nguồn nêu nhịp rollout nào vừa đủ nhanh vừa có canary.
- Chưa có nguồn đo tương tác giữa nhiều flag cùng bật.
- Liên hệ: [[deploy-va-release-an-toan]], [[thu-nghiem-ab-va-experimentation]], [[cell-based-va-blast-radius]].
- Liên hệ: [[deprecation-va-technical-debt]] (dọn flag hết hạn).
