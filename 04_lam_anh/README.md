# Bước 6 · Làm ảnh với ChatGPT

**Người làm:** chuyên viên content phụ trách ảnh (nhân viên design)
**Công cụ:** ChatGPT Astra 6.3, Project "Teemoon Social Content + Design", skill `$teemoon-social-design`
**Nhận từ:** phiếu ấn phẩm đã có phần A (bước 4) và phần B (bước 5)
**Giao cho:** người duyệt (bước 8)

Phần này ghép bộ kit có sẵn của nhân viên design (`kit_design_v2.0/`) vào quy trình 9 bước. Kit giữ nguyên, không sửa. Những chỗ quy trình 9 bước làm khác kit được ghi trong [BO_SUNG_INSTRUCTION.md](BO_SUNG_INSTRUCTION.md) và dán thêm vào sau Instructions của kit.

## Kit gồm những gì

| File trong kit | Dùng để |
|---|---|
| `INSTRUCTION.md` | Dán vào Project Instructions của ChatGPT |
| `AGENTS.md` | Quy tắc bắt buộc, thứ tự nguồn, checklist trước bàn giao. Tải vào kho tài liệu của Project |
| `08_Skill/teemoon-social-design/` | Skill thiết kế: cách chọn concept, chế tác ảnh, kiểm tra, bàn giao. Cài vào ChatGPT |
| `05_Templates/Template_Catalog.md` | 12 format ảnh T01–T12 |
| `05_Templates/Post_Brief.md` | Mẫu bàn giao một bài. Trong quy trình này đã gộp vào [PHIEU_AN_PHAM.md](../PHIEU_AN_PHAM.md) |
| `04_Assets/Asset_Index.csv` | Danh sách ảnh sản phẩm gốc theo SKU |
| `01_Brand/Logo_Approved_Variants/` | 3 logo chuẩn: standard, navy, white |
| `02_Product/Product_Claims.xlsx` | Bảng giá, quy cách, giới hạn truyền thông P01–P16 |
| `06_Output/OUTPUT_STATUS.md` | Trạng thái 45 ảnh mẫu. Không ảnh nào là READY |
| `07_Campaign/` | Brief Tết Dương lịch 2027, bản giả định |

Ảnh sản phẩm gốc (`04_Assets/Teemoon_website_product/`), ảnh nền AI, ảnh tham chiếu `Visual_References` và 45 ảnh mẫu nằm trong thư mục "Nhân viên design" trên Drive, không có trong GitHub.

## Cài đặt một lần

1. Tạo Project trong ChatGPT tên **Teemoon Social Content + Design**.
2. Dán toàn bộ `kit_design_v2.0/INSTRUCTION.md` vào Project Instructions, sau đó dán tiếp nội dung [BO_SUNG_INSTRUCTION.md](BO_SUNG_INSTRUCTION.md) vào cuối.
3. Tải vào kho tài liệu của Project, theo thứ tự ưu tiên:
   - `AGENTS.md`, [QUY_TAC_CHUNG.md](../QUY_TAC_CHUNG.md)
   - `01_Brand/Teemoon_brand_guideline_deck.pdf`, 3 file logo PNG
   - `02_Product/Product_Claims.xlsx` (bản mới nhất từ người làm dữ liệu)
   - `04_Assets/Asset_Index.csv` và ảnh gốc của các SKU đang chạy chiến dịch
   - `05_Templates/Template_Catalog.md`
   - brief chiến dịch đang chạy
4. Cài skill `teemoon-social-design` từ `08_Skill/`. Nếu chưa cài được, tải `SKILL.md` và 2 file trong `references/` vào kho tài liệu.
5. Không tải `06_Output` làm dữ liệu nguồn. Đó là thư viện ảnh mẫu.

Mỗi khi người làm dữ liệu cập nhật bảng sản phẩm, thay `Product_Claims.xlsx` trong Project bằng bản mới.

## Quy trình làm một ấn phẩm

### Đầu vào

- Phiếu ấn phẩm có phần A (brief) và phần B (chữ trên ảnh, caption) đã xong.
- Ảnh gốc của SKU, tra trong `Asset_Index.csv`.

Nếu phần B chưa có, chưa làm. Báo người viết. Ngoại lệ: brief ghi "chỉ làm concept" thì được làm với chữ tạm và ghi CONCEPT trên ảnh.

### Các thao tác

1. **Đọc phiếu.** Kiểm SKU, kênh, kích thước, số slide, template. Thiếu gì thì hỏi trưởng nhóm trước khi làm.
2. **Chọn format.** Lấy format T01–T12 ghi trong brief. Brief để trống thì chọn theo bảng "Chọn format theo mục tiêu" bên dưới. Concept T09–T12 có kích thước không chuẩn, khi làm thật dựng lại theo 1080×1350, 1080×1920 hoặc 1080×1080.
3. **Lấy tài sản thật.** Mở ảnh gốc đúng SKU và logo đúng nền. Ghi đường dẫn vào phần C của phiếu.
4. **Lập bố cục.** Chạy câu lệnh 6.1 trong [CAU_LENH.md](CAU_LENH.md) để ChatGPT đưa bố cục từng slide. Đọc, sửa, chốt.
5. **Tạo nền.** Chạy câu lệnh 6.2: chỉ tạo nền, bối cảnh, đạo cụ, chừa trống vùng chữ và vùng sản phẩm. Không cho AI vẽ bao bì, logo, chữ.
6. **Ghép.** Đặt ảnh sản phẩm gốc, logo, chữ tiếng Việt (lấy nguyên văn từ phần B) lên nền bằng công cụ thiết kế (Canva, Figma, Photoshop) hoặc nhờ ChatGPT ghép với lớp chữ thật. Font Be Vietnam Pro.
7. **Sửa từng điểm.** Mỗi lần chỉ sửa một điểm (câu lệnh 6.3). Nếu AI làm đổi logo hay bao bì, xóa vùng đó và đặt lại file gốc, không bảo AI vẽ lại.
8. **Tự kiểm.** Đi hết [CHECKLIST.md](CHECKLIST.md). Mở từng ảnh ở kích thước thật và xem thử trên điện thoại.
9. **Xuất và nộp.** Xuất từng PNG riêng, đúng kích thước, đúng thứ tự, đặt tên theo [QUY_TAC_CHUNG.md](../QUY_TAC_CHUNG.md). Lưu vào `30_BanNhap/anh/`. Điền phần C, đổi trạng thái CHỜ DUYỆT, báo người duyệt.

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

## Chọn format theo mục tiêu

| Mục tiêu trong brief | Format nên dùng | Kích thước |
|---|---|---|
| Giới thiệu một sản phẩm, có giá | T01 Product Hero | 1080×1350 |
| Cảm xúc, khoảnh khắc đời thường | T02 Lifestyle, T09 Quiet Ritual | 1080×1350 |
| Giải thích, giáo dục | T03 Education | 1080×1920 |
| Hướng dẫn dùng | T04 How-to | 1080×1080 |
| Story, checklist lưu lại | T05 Self-care Checklist, T12 Cozy Diary | 1080×1920 |
| Quà tặng | T06 Gifting, T11 Midnight Celebration | 1080×1350 |
| Hỏi đáp, tương tác | T07 Community | 1080×1350 |
| Bán combo, giá | T08 Shopping | 1080×1080 |
| Key visual chiến dịch năm mới | T10 New Year Pop | theo vị trí đăng |

## Phân công chữ giữa bước 5 và bước 6

Kit design được viết cho một người làm cả chữ lẫn ảnh. Trong quy trình 9 bước, chữ do người viết (bước 5) chịu trách nhiệm để mọi câu chữ của chiến dịch đi qua một người và một bộ template:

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
