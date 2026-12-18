# Bước 1 · Gom, đối chiếu và lọc trùng dữ liệu

**Người làm:** chuyên viên dữ liệu
**Công cụ:** Claude (model theo [docs/models.md](../../docs/models.md)) kết nối Google Drive, Project "Teemoon · Dữ liệu"; Google Sheets
**Nhận từ:** các file gốc trên Drive
**Giao cho:** trưởng nhóm (bước 2) và mọi Project AI khác (bảng sản phẩm chuẩn)

Người làm dữ liệu giữ một thứ quan trọng nhất của cả quy trình: **bảng sản phẩm chuẩn**. Mọi giá, quy cách, thông số trên bài đăng đều lấy từ bảng này.

## Cài đặt một lần

1. Tạo Project tên **Teemoon · Dữ liệu** (Claude hoặc ChatGPT), model theo [docs/models.md](../../docs/models.md).
2. Tải [dist/projects/01-data.zip](../../dist/projects/01-data.zip), giải nén. Chép `INSTRUCTIONS.txt` vào Instructions của Project, tải các file còn lại lên kho tài liệu, tải thêm file từ Drive theo `README.md` trong gói. Gói gồm những file nào: [dist/README.md](../../dist/README.md).
3. Tạo `10_DuLieuSach/Bang_San_Pham.xlsx` theo cột trong [product-table-columns.md](../../templates/forms/product-table-columns.md). Lấy [brand/product-claims.xlsx](../../brand/product-claims.xlsx) làm bản đầu tiên (đã có P01–P16).
4. Kết nối Google Drive của nhóm vào Project.

File gốc của Instructions là [instruction.md](instruction.md). Sửa ở đó, không sửa trong gói.

## Quy trình

### Khi nào chạy
- Trước mỗi chiến dịch (bắt buộc).
- Mỗi thứ Hai trong lúc chiến dịch chạy: kiểm giá trên Shopee.
- Khi có file mới trên Drive hoặc sản phẩm đổi bao bì, giá.

### Đầu vào
Các file gốc: danh mục sản phẩm, giá, thông số, số liệu bán, ảnh, đánh giá khách hàng, link, tài liệu thương hiệu.

### Các thao tác
1. **Đưa dữ liệu mới vào Drive.** Chạy lại file cào Shopee nếu cần. Ghi ngày cào vào tên file.
2. **Kiểm kê và lọc trùng.** Chạy câu lệnh 1.1 trong [prompts.md](prompts.md). Claude liệt kê file, nội dung, file trùng, file nên làm chuẩn.
3. **Đối chiếu.** Chạy câu lệnh 1.2. Claude chỉ ra chỗ các nguồn ghi khác nhau cho từng SKU.
4. **Kiểm tay những chỗ lệch lớn.** Mở file gốc, mở trang Shopee Mall, xem bao bì thật. Claude chỉ đề xuất; người quyết.
5. **Cập nhật bảng sản phẩm chuẩn.** Mỗi ô đã sửa ghi nguồn và ngày. Ô chưa chắc ghi `[cần xác minh]`, không để trống.
6. **Viết báo cáo đối chiếu** theo [data-reconciliation-report.md](../../templates/forms/data-reconciliation-report.md) (câu lệnh 1.3).
7. **Phát hành bảng mới.**
   - Lưu bảng và báo cáo vào `10_DuLieuSach/`.
   - Thay file bảng sản phẩm trong cả 6 Project AI (Project design dùng tên `product-claims.xlsx`).
   - Báo trưởng nhóm: có gì đổi, ảnh hưởng ấn phẩm nào đang làm.

### Đầu ra
- `10_DuLieuSach/Bang_San_Pham.xlsx` (bản mới, có ngày)
- `10_DuLieuSach/DoiChieu_YYYYMMDD.md`

### Xong khi
- Mỗi loại dữ liệu có đúng một nguồn chuẩn.
- Chỗ lệch nào cũng có cách xử lý hoặc ghi `[cần xác minh]` kèm người sẽ xác minh.
- Bảng mới đã thay trong cả 6 Project.

## Kiểm nhanh hằng tuần (15 phút)
Chạy câu lệnh 1.4: so giá trong bảng với giá đang hiển thị trên Shopee Mall cho các SKU có bài đăng trong tuần. Lệch thì báo người duyệt trước giờ đăng.

## Lỗi hay gặp
- Lấy chữ trên listing Shopee hoặc tiêu đề website làm công dụng đã duyệt.
- Cập nhật bảng nhưng quên thay file trong các Project, nên AI vẫn dùng giá cũ.
- Gộp giá khuyến mại tạm thời vào cột giá niêm yết.
- Để trống ô thay vì ghi `[cần xác minh]`; AI sẽ tự điền.
