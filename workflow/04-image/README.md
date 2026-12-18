# Bước 6 · Làm ảnh

**Người làm:** chuyên viên content phụ trách ảnh (nhân viên design)
**Công cụ:** ChatGPT hoặc Claude (model theo [docs/models.md](../../docs/models.md)), Project "Teemoon · Làm ảnh", skill `teemoon-image`
**Nhận từ:** phiếu ấn phẩm đã có phần A (bước 4) và phần B (bước 5)
**Giao cho:** người duyệt (bước 8)

Bước này dùng lại bộ kit của nhân viên design (v2.0). Nội dung kit đã được gộp vào repo: template ở [templates/image.md](../../templates/image.md), nhận diện ở [brand/design-guide.md](../../brand/design-guide.md), instructions ở [instruction.md](instruction.md), skill ở [skills/teemoon-image](../../skills/teemoon-image/SKILL.md). Ảnh gốc, brand guideline PDF và 45 ảnh mẫu vẫn ở Drive (xem [brand/README.md](../../brand/README.md)).

## Cài đặt một lần

Cách nhanh: tải thư mục [dist/04-image](../../dist/04-image/README.md) lên Project, làm theo `README.md` trong đó.

Làm tay:

1. Tạo Project trong ChatGPT (hoặc Claude) tên **Teemoon · Làm ảnh**. Model theo [docs/models.md](../../docs/models.md).
2. Dán khối trong [instruction.md](instruction.md) vào Project Instructions.
3. Tải vào kho tài liệu:
   - [docs/rules.md](../../docs/rules.md), [templates/image.md](../../templates/image.md), [templates/combos.md](../../templates/combos.md), [templates/forms/phieu-an-pham.md](../../templates/forms/phieu-an-pham.md)
   - [brand/design-guide.md](../../brand/design-guide.md), 3 logo trong [brand/logo/](../../brand/logo/README.md), brand guideline PDF (Drive)
   - [brand/product-claims.xlsx](../../brand/product-claims.xlsx) bản mới nhất từ người làm dữ liệu
   - [brand/assets/asset-index.csv](../../brand/assets/asset-index.csv) và ảnh gốc của các SKU đang chạy (Drive)
   - brief chiến dịch đang chạy
4. Cài skill `teemoon-image` từ [dist/skills](../../dist/skills/). Nếu công cụ chưa cài được skill, tải `SKILL.md` và thư mục `references/` của skill vào kho tài liệu.
5. Không tải thư viện ảnh mẫu (`06_Output` trên Drive) làm nguồn.

Mỗi khi người làm dữ liệu cập nhật bảng sản phẩm, thay `product-claims.xlsx` trong Project bằng bản mới.

## Quy trình làm một ấn phẩm

### Đầu vào

- Phiếu ấn phẩm có phần A (brief) và phần B (chữ trên ảnh, caption) đã xong.
- Ảnh gốc của SKU, tra trong [brand/assets/asset-index.csv](../../brand/assets/asset-index.csv).

Nếu phần B chưa có, chưa làm. Báo người viết. Ngoại lệ: brief ghi "chỉ làm concept" thì được làm với chữ tạm và ghi CONCEPT trên ảnh.

### Các thao tác

1. **Đọc phiếu.** Kiểm SKU, kênh, kích thước, số slide, template. Thiếu gì thì hỏi trưởng nhóm trước khi làm.
2. **Chọn template.** Lấy template T01–T12 ghi trong brief. Brief để trống thì chọn theo bảng chọn nhanh trong [templates/image.md](../../templates/image.md). Concept T09–T12 có kích thước không chuẩn, khi làm thật dựng lại theo 1080×1350, 1080×1920 hoặc 1080×1080.
3. **Lấy tài sản thật.** Mở ảnh gốc đúng SKU và logo đúng nền. Ghi đường dẫn vào phần C của phiếu.
4. **Lập bố cục.** Chạy câu lệnh 6.1 trong [prompts.md](prompts.md) để ChatGPT đưa bố cục từng slide. Đọc, sửa, chốt.
5. **Tạo nền.** Chạy câu lệnh 6.2: chỉ tạo nền, bối cảnh, đạo cụ, chừa trống vùng chữ và vùng sản phẩm. Không cho AI vẽ bao bì, logo, chữ.
6. **Ghép.** Đặt ảnh sản phẩm gốc, logo, chữ tiếng Việt (lấy nguyên văn từ phần B) lên nền bằng công cụ thiết kế (Canva, Figma, Photoshop) hoặc nhờ ChatGPT ghép với lớp chữ thật. Font Be Vietnam Pro.
7. **Sửa từng điểm.** Mỗi lần chỉ sửa một điểm (câu lệnh 6.3). Nếu AI làm đổi logo hay bao bì, xóa vùng đó và đặt lại file gốc, không bảo AI vẽ lại.
8. **Tự kiểm.** Đi hết [checklist.md](checklist.md). Mở từng ảnh ở kích thước thật và xem thử trên điện thoại.
9. **Xuất và nộp.** Xuất từng PNG riêng, đúng kích thước, đúng thứ tự, đặt tên theo [docs/rules.md](../../docs/rules.md). Lưu vào `30_BanNhap/anh/`. Điền phần C, đổi trạng thái CHỜ DUYỆT, báo người duyệt.

### Đầu ra

- N file PNG riêng (không gửi ảnh ghép tổng hợp thay cho ảnh riêng), kèm 1 ảnh preview nếu là carousel.
- Phiếu ấn phẩm có phần C đầy đủ.

### Xong khi

- Bao bì, logo là file gốc, đúng màu, không méo.
- Chữ trên ảnh trùng nguyên văn phần B, đúng dấu, đọc được trên điện thoại.
- Có câu "Dán lên lớp áo, không dán trực tiếp lên da" với P01–P05.
- Đạt checklist, trạng thái CHỜ DUYỆT.

### Khi bị trả lại

Người duyệt ghi "bắt buộc sửa" ở phần E. Sửa đúng những dòng đó, giữ nguyên phần còn lại, tăng số phiên bản (`_v02`), nộp lại. Tối đa 2 vòng; quá 2 vòng thì trưởng nhóm quyết.

## Chọn template

Xem bảng chọn nhanh trong [templates/image.md](../../templates/image.md) và bảng ghép B ↔ T trong [templates/combos.md](../../templates/combos.md).

## Phân công chữ giữa bước 5 và bước 6

Kit design gốc được viết cho một người làm cả chữ lẫn ảnh. Trong quy trình 9 bước, chữ do người viết (bước 5) chịu trách nhiệm để mọi câu chữ của chiến dịch đi qua một người và một bộ template:

| Việc | Ai làm |
|---|---|
| Headline, subline, CTA trên ảnh, chữ từng slide | Người viết (bước 5), ghi ở phần B |
| Caption, hashtag | Người viết (bước 5) |
| Chọn format, bố cục, màu, nền, ảnh gốc, logo | Người làm ảnh (bước 6) |
| Rút gọn chữ cho vừa bố cục | Người làm ảnh đề xuất, người viết đồng ý, ghi lý do ở phần C |
| Alt text | Người làm ảnh |

Nhóm chỉ có một người content thì người đó làm cả hai phần, vẫn điền đủ phần B trước phần C.

## Lỗi hay gặp

- Dùng lại ảnh T01–T08 hoặc T09–T12 trong `06_Output` để đăng. Đây là ảnh nháp và concept, chưa có ảnh nào READY.
- Để AI vẽ lại bao bì vì "trông giống". Bao bì luôn lấy từ ảnh gốc.
- Dùng logo màu chuẩn trên nền cam hoặc đỏ. Nền cam, đỏ dùng logo trắng.
- Crop từ storyboard nhỏ rồi phóng to.
- Đưa giá đề xuất hoặc combo giả định lên ảnh mà không ghi "GIẢ ĐỊNH – CHỜ DUYỆT".
- Quên vùng giao diện của TikTok, Story che chữ: chừa khoảng 250px phía trên và 340px phía dưới với ảnh 1080×1920.
