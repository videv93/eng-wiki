---
type: "source"
company: "Stack Overflow"
year: 2025
year_note: "URL ghi 2025-12-24 (bản đăng lại cuối năm); bản gốc đăng 2025-07-16 (link trong bài phần 1 cloud). Sự kiện tháo máy ngày 2025-07-02. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "4. Điều chỉnh"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://stackoverflow.blog/2025/12/24/the-great-unracking-saying-goodbye-to-the-servers-at-our-physical-datacenter/"
tags: "Data center decommission, Cloud migration, DR, Pets vs cattle, Hardware disposal, PII"
concepts: ["do-tin-cay-va-multi-region", "migration-khong-downtime"]
fulltext: true
---
# The Great Unracking: Saying goodbye to the servers at our physical datacenter

**[[stack-overflow]] · 2025 · 4. Điều chỉnh · Độ khó: Dễ** — [bài gốc](https://stackoverflow.blog/2025/12/24/the-great-unracking-saying-goodbye-to-the-servers-at-our-physical-datacenter/)

> Bài ngắn, chủ yếu là ảnh; khép lại câu chuyện phần cứng trong [[stackoverflow-2016-hardware]]. Phần kỹ thuật của việc chuyển: [[stackoverflow-2025-site-public-len-cloud]].

## Bối cảnh
- Từ 10/2010, mọi site Stack Exchange chạy trên phần cứng vật lý ở data center "New York" (thực ra New Jersey). Suốt 16 năm, đội SRE tự lo toàn bộ vận hành vật lý: lắp máy, đi dây, thay đĩa hỏng.
- Đầu 2024, nhà cung cấp data center ở New Jersey quyết định đóng cửa, Stack Overflow phải rời đi trước 7/2025. Site public chuyển lên Google Cloud; Teams đã lên Azure từ 2023.

## Thay đổi chính
- **2/7/2025:** tháo toàn bộ khoảng **50 server** ở New Jersey.
- Mỗi máy có từ 8 sợi cáp trở lên: 1 cáp network quản lý 1G, 1 cáp KVM, 2 cáp 10G (thêm 2 cáp 10G cho máy cần bandwidth như SQL), 2 cáp nguồn ở hai mạch điện khác nhau.
- Không giữ máy nào: vì bảo mật và PII của user, **mọi thứ bị nghiền hoặc tiêu huỷ**.
- **Data center Colorado** (chủ yếu dùng cho DR) đã ngừng từ 6/2025, vì không còn cần nữa.
- Từ đó Stack Overflow không còn data center hay văn phòng vật lý nào; theo bài, server giờ là "cattle, not pets".

## Vì sao
Theo bài, chuyển lên cloud đã được lên kế hoạch nhiều năm; việc data center đóng cửa đặt ra hạn chót cứng. DR ở data center thứ hai không còn cần khi đã chạy trên cloud.

## Bài học cho SWE
- Phần cứng chứa dữ liệu user không được tái sử dụng hay bán lại; tiêu huỷ là một bước của việc ngừng data center.
- Từ năm 2016 tới 2025, cùng một network site đi từ "mọi thứ đều có cặp ở rack bên cạnh và một data center DR" sang dư thừa nhờ multi-zone của cloud.

## Liên quan
- [[do-tin-cay-va-multi-region]]
- [[migration-khong-downtime]]
