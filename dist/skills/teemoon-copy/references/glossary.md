<!-- Tự sinh bởi scripts/build.py từ docs/glossary.md. Không sửa file này; sửa file gốc rồi chạy lại script. -->

# Bảng mã và thuật ngữ

Một chỗ duy nhất định nghĩa mọi mã dùng trong repo. Người và AI gặp mã lạ thì tra ở đây trước.

## Mã template

| Tiền tố | Loại | Phạm vi | File |
|---|---|---|---|
| **B** | Bài viết (chữ) | B01–B12 | [templates/copy.md](templates-copy.md) |
| **T** | Ảnh | T01–T12 | [templates/image.md](https://github.com/viethahong/workflow-content/blob/main/templates/image.md) |
| **V** | Video | V01–V10 | [templates/video.md](https://github.com/viethahong/workflow-content/blob/main/templates/video.md) |

Ghép mã theo [templates/combos.md](https://github.com/viethahong/workflow-content/blob/main/templates/combos.md). Cách ghi: `B04 + T09`, `B11 + V01`.

### Mã cũ → mã mới

| Mã cũ | Ở đâu | Mã mới |
|---|---|---|
| TB1, TB2, TB3, TB4, TB5, TB6 | Bản Excel/Docs đầu tiên | B05, B04, B08, B06, B11, B12 |
| TV1, TV2, TV3, TV4, TV5 | Bản Excel/Docs đầu tiên | V04, V01, V03, V07, V10 |
| T01–T10 (mẫu **bài**) | Thư mục Drive "Teemoon_10 Template Bài đăng Social" | B01–B10 |
| T01–T12 (format **ảnh**) | Kit "Nhân viên design" v2.0 | Giữ nguyên T01–T12 |

## Mã khác

| Mã | Nghĩa | Ví dụ |
|---|---|---|
| P01–P16 | SKU sản phẩm, theo [brand/product-claims.xlsx](https://github.com/viethahong/workflow-content/blob/main/brand/product-claims.xlsx). P01–P05 là sản phẩm giữ nhiệt | P01 miếng dán bụng kinh |
| MIX | Ấn phẩm có nhiều SKU | |
| `[CHIẾN DỊCH]-NN` | Mã ấn phẩm trong lịch đăng | TET27-08, BNML-04 |
| FB, IG, TT, SP, WEB | Kênh: Facebook, Instagram, TikTok, Shopee, website | |
| Bước 1–9 | Bước trong quy trình, xem [README](https://github.com/viethahong/workflow-content/blob/main/README.md#sơ-đồ) | |
| Phần A–F | Phần của [phiếu ấn phẩm](phieu-an-pham.md): A brief, B chữ, C ảnh, D video, E duyệt, F đăng | |
| Câu lệnh 6.1, 7.2… | Số bước + số thứ tự câu lệnh trong `workflow/*/prompts.md` | 6.1 = bước 6, câu lệnh 1 |

## Trạng thái ấn phẩm

`NHÁP` → `CHỜ DUYỆT` → `READY` → `ĐÃ ĐĂNG`. Định nghĩa và ai được đổi ở [rules.md](rules.md#4-trạng-thái-ấn-phẩm). AI không bao giờ ghi READY.

Nhãn trong nội dung:

| Nhãn | Dùng khi |
|---|---|
| `[cần xác minh]` | Thông tin chưa có trong bảng sản phẩm hoặc hai nguồn mâu thuẫn |
| `[CHỜ DUYỆT]` | Số liệu có trong bảng nhưng claim chưa được duyệt |
| `GIẢ ĐỊNH – CHỜ DUYỆT` | Giá, ưu đãi giả định đặt trên ảnh |
| `CONCEPT` | Ảnh thử phong cách, không phải bản nháp để duyệt |
| `CHƯA THIẾT KẾ` | AI chỉ trả bố cục và câu lệnh, chưa xuất ảnh |

## Thư mục Drive

`10_DuLieuSach`, `20_ChienLuoc`, `30_BanNhap`, `40_DaDuyet`, `Nhân viên design`. Xem [rules.md](rules.md#5-thư-mục-drive). Đây là thư mục làm việc trên Google Drive, khác với thư mục trong repo này.

## Tên file ấn phẩm

`YYYYMMDD_Kenh_SKU_MaAnPham_v01`, ảnh thêm `_Kichthuoc_SoSlide`. Xem [rules.md](rules.md#6-đặt-tên-file). Quy tắc này áp dụng cho file ấn phẩm trên Drive. File trong repo đặt tên chữ thường, nối bằng gạch ngang (xem [AGENTS.md](https://github.com/viethahong/workflow-content/blob/main/AGENTS.md)).
