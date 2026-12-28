---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-11-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hạ tầng phát triển"
url: "https://engineering.fb.com/2026/11/13/android/cuttlefish-on-mac/"
tags: "Cuttlefish, Android, QEMU, vhost-user, HVF, Emulator"
concepts: ["ci-va-build-quy-mo-lon", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Chạy Cuttlefish native trên Mac Apple silicon (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/11/13/android/cuttlefish-on-mac/)

> Theo Meta, 2026. Bài không nêu số đo.

## Bối cảnh
Reality Labs test trên virtual device. Cuttlefish giống hardware thật nhưng chỉ chạy Linux, còn developer dùng Mac, nên phải nuôi song song Goldfish (chạy mọi nơi, kém trung thực).

## Thay đổi chính
- Hồi sinh hỗ trợ QEMU của Cuttlefish làm VMM.
- Gỡ ràng buộc chỉ-Linux của vhost-user để device backend build trên macOS.
- Tăng số slot theo dõi memory region của backend Hypervisor.framework.
- Dùng display Cocoa native thay WebRTC; thêm build arm64, signing, notarization.

## Vì sao
Hai nền tảng nghĩa là mọi tool hỗ trợ hai lần, và lỗi do emulator khác thiết bị thật bị giấu tới muộn. Sau khi gộp, developer và CI chạy cùng một virtual device; agent cũng chạy được trong môi trường cô lập và reset tức thì.

## Cái giá
Meta duy trì fork QEMU và bộ patch Cuttlefish cho tới khi đưa được lên upstream.

## Bài học cho SWE
- Khi máy dev và CI dùng hai emulator thì gộp về một cái trung thực hơn (vì khác biệt che bug và nhân đôi công bảo trì).

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[kiem-thu-do-tin-cay]]
- [[meta-2016-mobile-device-lab]]
