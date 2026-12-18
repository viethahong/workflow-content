# Bảng mã và thuật ngữ

Một chỗ duy nhất định nghĩa mọi mã dùng trong repo. Người và AI gặp mã lạ thì tra ở đây trước.

## Mã template

| Tiền tố | Loại | Phạm vi | File |
|---|---|---|---|
| **B** | Bài viết (chữ) | B01–B12 | [templates/copy.md](../templates/copy.md) |
| **T** | Ảnh | T01–T12 | [templates/image.md](../templates/image.md) |
| **V** | Video | V01–V10 | [templates/video.md](../templates/video.md) |
| **D** | Kiểu dựng video bằng AI | D01–D09 | [templates/video-production.md](../templates/video-production.md) |

Ghép mã theo [templates/combos.md](../templates/combos.md). Cách ghi: `B04 + T09`, `B11 + V01`, `B11 + V10 + D01`.

Mã **D01–D09** là cách làm ra video, ghi ở trường `kieu_dung` của phiếu. Đừng nhầm với **phần D** của phiếu (phần video): kiểu dựng được điền trong phần D.

### Mã cũ → mã mới

| Mã cũ | Ở đâu | Mã mới |
|---|---|---|
| TB1, TB2, TB3, TB4, TB5, TB6 | Bản Excel/Docs đầu tiên | B05, B04, B08, B06, B11, B12 |
| TV1, TV2, TV3, TV4, TV5 | Bản Excel/Docs đầu tiên | V04, V01, V03, V07, V10 |
| T01–T10 (mẫu **bài**) | Thư mục Drive "Teemoon_10 Template Bài đăng Social" | B01–B10 |
| T01–T12 (format **ảnh**) | Kit "Nhân viên design" v2.0 | Giữ nguyên mã, nay gọi là template ảnh T01–T12 |

## Mã khác

| Mã | Nghĩa | Ví dụ |
|---|---|---|
| P01–P16 | SKU sản phẩm, theo [brand/product-claims.xlsx](../brand/product-claims.xlsx). P01–P05 là sản phẩm giữ nhiệt | P01 miếng dán bụng kinh |
| MIX | Ấn phẩm có nhiều SKU | |
| `[CHIẾN DỊCH]-NN` | Mã ấn phẩm trong lịch đăng | TET27-08, BNML-04 |
| FB, IG, TT, SP, WEB | Kênh: Facebook, Instagram, TikTok, Shopee, website | |
| Bước 1–9 | Bước trong quy trình, xem [README](../README.md#sơ-đồ). Thư mục `workflow/` đánh số theo bước đầu tiên: `06-image` là bước 6, `08-review-publish` là bước 8–9 | |
| Phần A–F | Phần của [phiếu ấn phẩm](../templates/forms/content-ticket.md): A brief, B chữ, C ảnh, D video, E duyệt, F đăng | |
| Tầng 1, 2, 3 | Ai làm phần nào khi dựng video bằng AI: Project AI lên kế hoạch, agent có máy thực thi, người quay và duyệt. Xem [video-production.md](../templates/video-production.md#ai-làm-phần-nào) | |
| Spec dựng | Tờ YAML bàn giao từ tầng 1 sang tầng 2: [forms/production-spec.md](../templates/forms/production-spec.md) | `20261224_TT_P01_BNML-02_spec.yaml` |
| Khối đồ hoạ | Thành phần đồ hoạ dùng lại khi dựng: `MapRoute`, `ProcessSteps`, `KeyStat`… Xem [video-production.md](../templates/video-production.md#khối-đồ-hoạ-dùng-chung) | |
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
| `BẢN NHÁP — CHƯA DUYỆT` | Nhãn góc trên video dựng bằng AI (D01–D09) khi chưa READY |

## Thư mục Drive

`10_DuLieuSach`, `20_ChienLuoc`, `30_BanNhap`, `40_DaDuyet`, `Nhân viên design`. Xem [rules.md](rules.md#5-thư-mục-drive). Đây là thư mục làm việc trên Google Drive, khác với thư mục trong repo này.

## Tên file ấn phẩm

`YYYYMMDD_Kenh_SKU_MaAnPham_v01`, ảnh thêm `_Kichthuoc_SoSlide`. Xem [rules.md](rules.md#6-đặt-tên-file). Quy tắc này áp dụng cho file ấn phẩm trên Drive. File trong repo đặt tên chữ thường, nối bằng gạch ngang (xem [AGENTS.md](../AGENTS.md)).
