# Quy trình làm nội dung trên mạng xã hội ứng dụng AI · Teemoon

Bài tập dự án: Phương tiện truyền thông & Công nghệ số. Cập nhật 18/12/2026.

Thư mục này chứa bộ quy trình đủ để một nhóm 4 vai trò triển khai thật: mỗi vai trò có hướng dẫn làm việc, đoạn Instructions dán vào công cụ AI, câu lệnh từng bước, mẫu bàn giao và checklist. Bản xem nhanh nằm ở [website/index.html](website/index.html).

## Sơ đồ

```mermaid
flowchart LR
  subgraph DL[Dữ liệu]
    B1[1. Lọc dữ liệu<br/>Haiku 5.5]
  end
  subgraph CL[Chiến lược]
    B2[2. Research<br/>Opus 5.5] --> B3[3. Chốt chiến lược<br/>Opus 5.5] --> B4[4. Viết brief<br/>Opus 5.5]
  end
  subgraph CT[Content]
    B5[5. Viết bài<br/>Sonnet 5.5]
    B6[6. Làm ảnh<br/>ChatGPT Astra 6.3]
    B7[7. Làm video<br/>Opus 5.5]
  end
  subgraph DD[Duyệt & đăng]
    B8[8. Kiểm & duyệt<br/>Haiku 5.5] --> B9[9. Đăng & theo dõi<br/>Haiku 5.5]
  end
  B1 -- Dữ liệu sạch --> B2
  B4 -- Phiếu ấn phẩm --> B5
  B4 -- Phiếu ấn phẩm --> B7
  B5 -- Chữ trên ảnh, caption --> B6
  B5 --> B8
  B6 --> B8
  B7 --> B8
  B8 -. Chưa đạt, tối đa 2 vòng .-> B5
```

Bước 5 và 7 chạy song song. Với ấn phẩm có ảnh, bước 5 viết chữ trên ảnh và caption trước, bước 6 dùng đúng chữ đó để thiết kế.

## Ai đọc gì

| Vai trò | Bước | Thư mục | Công cụ AI |
|---|---|---|---|
| Chuyên viên dữ liệu | 1 | [01_du_lieu](01_du_lieu/) | Claude Haiku 5.5 |
| Trưởng nhóm nội dung (chiến lược) | 2, 3, 4 | [02_chien_luoc](02_chien_luoc/) | Claude Opus 5.5 |
| Chuyên viên content, viết bài | 5 | [03_viet_bai](03_viet_bai/) | Claude Sonnet 5.5 |
| Chuyên viên content, làm ảnh | 6 | [04_lam_anh](04_lam_anh/) | ChatGPT Astra 6.3 + kit design v2.0 |
| Chuyên viên content, làm video | 7 | [05_lam_video](05_lam_video/) | Claude Opus 5.5 |
| Chuyên viên kiểm duyệt | 8, 9 | [06_duyet_dang](06_duyet_dang/) | Claude Haiku 5.5 |

Ba việc viết bài, làm ảnh, làm video có thể do một người làm hoặc chia cho 2–3 người. Người duyệt phải khác người làm.

## Mọi người đều đọc

1. [QUY_TAC_CHUNG.md](QUY_TAC_CHUNG.md): từ cấm, lưu ý an toàn, trạng thái NHÁP / CHỜ DUYỆT / READY, đặt tên file, thư mục Drive.
2. [PHIEU_AN_PHAM.md](PHIEU_AN_PHAM.md): một phiếu đi theo mỗi ấn phẩm từ bước 4 đến bước 9. Mỗi bước điền phần của mình.
3. [00_chuan_bi](00_chuan_bi/): việc làm một lần trước chiến dịch đầu tiên.

## Cấu trúc thư mục

```
00_chuan_bi/        Tạo 6 Project AI, thư mục Drive, phân vai
01_du_lieu/         Bước 1
02_chien_luoc/      Bước 2, 3, 4
03_viet_bai/        Bước 5 · 12 template bài viết B01–B12
04_lam_anh/         Bước 6 · ghép từ kit "Nhân viên design" v2.0, 12 format ảnh T01–T12, ảnh theo dạng bài
05_lam_video/       Bước 7 · 10 template video V01–V10
06_duyet_dang/      Bước 8, 9 · 8 tiêu chí, phiếu duyệt, xử lý bình luận
07_theo_doi/        Bảng theo dõi ấn phẩm
08_case_ben_nang_mua_lanh/  Case áp dụng
skills/             3 skill: viết bài, làm ảnh, làm video (kèm file zip)
website/            Trang web giới thiệu quy trình
```

Mỗi thư mục vai trò có cùng cấu trúc:

| File | Dùng để |
|---|---|
| `README.md` | Quy trình chi tiết cho người làm: đầu vào, từng thao tác, đầu ra, khi nào là xong, lỗi hay gặp |
| `INSTRUCTION.md` | Dán vào phần Instructions của Project AI của vai trò đó |
| `CAU_LENH.md` | Câu lệnh dùng ở từng bước, có chỗ `[...]` để điền |
| `CHECKLIST.md` | Tự kiểm trước khi bàn giao |
| `mau/` hoặc `TEMPLATE_*.md` | Mẫu đầu ra, template để AI và người làm điền theo |

## Không có trong thư mục này

Ảnh sản phẩm gốc, ảnh nháp T01–T12, ảnh tham chiếu và file brand guideline đầy đủ nằm trên Google Drive (thư mục "Nhân viên design" và `01_Brand`), không đưa lên GitHub vì dung lượng lớn và là tài sản thương hiệu. Xem [04_lam_anh/README.md](04_lam_anh/README.md) để biết cần tải file nào vào Project.

## Lưu ý về dữ liệu

- Giá, thông số và công dụng trong bộ này lấy từ dữ liệu trên Drive ngày 17–18/12/2026. `Product_Claims.xlsx` của kit design đánh dấu mọi claim là CHỜ DUYỆT, nên trước khi đăng thật phải có người có thẩm quyền xác nhận.
- Brief Tết Dương lịch 2027 là bản giả định, chưa duyệt.


## Case áp dụng

[08_case_ben_nang_mua_lanh](08_case_ben_nang_mua_lanh/): chạy quy trình cho chiến dịch "Bên nàng mùa lạnh" (22/12/2026 – 31/01/2027). Có brief đã chốt, lịch 17 ấn phẩm, phiếu từng ấn phẩm, bài và kịch bản đợt 1, kết quả rà duyệt mẫu, bảng theo dõi và khung báo cáo.

## Nhóm

Nhóm trưởng **Hạ Hồng Việt**: bao quát và chịu trách nhiệm chung.

| Team | Thành viên | Phụ trách |
|---|---|---|
| Team 1 · Xây dựng quy trình | Lê Thị Thắm, Hà Thị Thanh Huệ, Nguyễn Huy Hoàng | 9 bước, 4 vai trò, câu lệnh, mẫu, skill, quy tắc chung |
| Team 2 · Thử nghiệm và đối sánh | Hà Thị Diệu Linh, Chu Ngọc Quỳnh | Làm nội dung khi có và không có quy trình, đưa ra đối sánh |
| Team 3 · Kiểm thử và đánh giá | Nguyễn Tiến Anh, Phùng Thị Bích Hải, Phạm Hạnh Quyên | Kiểm thử quy trình theo nhiều hướng, đánh giá ưu nhược, giới hạn, rủi ro |

4 vai trò trong bảng "Ai đọc gì" ở trên là vai trò khi áp dụng quy trình thật, khác với cách chia team làm bài tập.
