---
type: "source"
company: "Dropbox"
year: 2021
year_note: "Ngày đăng 2021-05-03 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://dropbox.tech/infrastructure/boosting-dropbox-upload-speed"
tags: "TCP, Packet reordering, NIC, Windows, RACK-TLP, Wireshark, Congestion window"
concepts: ["transport-protocol", "su-co-va-postmortem"]
fulltext: true
---
# Upload chậm chỉ trên Windows: NIC đảo thứ tự packet (Dropbox, 2021)

**[[dropbox]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://dropbox.tech/infrastructure/boosting-dropbox-upload-speed)

> Theo Dropbox, 2021.

## Bối cảnh
Một khách hàng upload file rất lớn chỉ được vài trăm Mbps mỗi máy. Dropbox đã nối network trực tiếp với họ, latency tốt hơn hẳn mà tốc độ vẫn vậy. macOS và Linux chạy hết đường truyền, chỉ **Windows** chậm.

## Lần ra nguyên nhân
1. **Application** trên Windows không thiếu dữ liệu để gửi; nó đang chờ kernel.
2. **Wireshark** cho thấy chỉ khoảng 200 KB đang bay, dù bên nhận còn chỗ. Vậy congestion window không lớn lên được.
3. **Microsoft** đọc trace và thấy dấu hiệu packet tới sai thứ tự.
4. **Dropbox** so traffic ở từng chặng: việc đảo xảy ra giữa load balancer L4 và L7, cứ 1–10 giây một lần với mỗi kết nối.
5. **NIC Intel** trên server edge là thủ phạm. Tính năng ATR đưa packet về core đang xử lý kết nối đó; khi bảng của nó tràn và bị xoá, packet bị đảo.

## Vì sao chút đảo thứ tự lại làm chậm nhiều
Theo cách cũ, packet lệch từ ba vị trí trở lên bị TCP coi là **mất**. CUBIC thấy mất packet thì thu cửa sổ lại. Để đạt 10 Gbps với RTT 100 ms, CUBIC chỉ chịu được tỉ lệ mất dưới 0,000003%, nên vài packet lệch là đủ kìm tốc độ.

## Cách sửa
| Phương án | Quyết định |
|---|---|
| Ghim thread của proxy vào từng core | Đúng nhất, nhưng tốn công; để sau |
| Tăng bộ nhớ cho bảng của NIC | Driver mới không còn tham số này |
| Tắt ATR | **Chọn**, vì không có gì dựa vào nó |

Tắt ở một PoP trước rồi ra toàn edge, upload trên Windows lên ngang macOS. Về lâu dài, Microsoft thêm RACK-TLP đầy đủ vào Windows 10 (từ build 21332): chờ một khoảng ngắn rồi mới kết luận packet mất. Bật lại ATR với bản này thì không còn chậm.

Sau vụ này, Dropbox theo dõi tốc độ upload và download theo **từng hệ điều hành**.

## Bài học cho SWE
- Khi lỗi chỉ có ở một hệ điều hành thì đừng vội kết luận lỗi nằm ở đó (vì ở đây server gây ra, còn hệ kia chỉ kém chịu đựng hơn).
- Khi tốc độ không lên dù bên nhận còn chỗ thì nhìn congestion window và thứ tự packet (vì đảo thứ tự trông giống mất packet).
- Khi có metric hiệu năng thì chia theo nền tảng của client (vì số trung bình che mất một nhóm bị chậm).

## Liên quan
- [[transport-protocol]]
- [[su-co-va-postmortem]]
- [[github-2019-network-stalls-kubernetes]] (cũng lần từng lớp xuống tận NIC và kernel) · [[dropbox-2019-bbrv2-edge]]
