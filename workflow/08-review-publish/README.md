# Bước 8, 9 · Kiểm duyệt và đăng bài

**Người làm:** chuyên viên kiểm duyệt (không phải người đã làm ấn phẩm)
**Công cụ:** Claude (model theo [docs/models.md](../../docs/models.md)), Project "Teemoon · Duyệt & đăng"; Meta Business Suite, TikTok Studio, Shopee Seller Centre
**Nhận từ:** phiếu ấn phẩm ở trạng thái CHỜ DUYỆT (bước 5, 6, 7)
**Giao cho:** khách hàng trên kênh; trưởng nhóm (báo cáo, bình luận cần xử lý)

AI kiểm trước và chỉ ra lỗi. Người duyệt xem lại và quyết. Người duyệt là người duy nhất được ghi READY.

## Cài đặt một lần

1. Tạo Project tên **Teemoon · Duyệt & đăng** (Claude hoặc ChatGPT), model theo [docs/models.md](../../docs/models.md).
2. Tải [dist/projects/08-review-publish.zip](../../dist/projects/08-review-publish.zip), giải nén. Chép `INSTRUCTIONS.txt` vào Instructions của Project, tải các file còn lại lên kho tài liệu, tải thêm file từ Drive theo `README.md` trong gói. Gói gồm những file nào: [dist/README.md](../../dist/README.md).

File gốc của Instructions là [instruction.md](instruction.md). Sửa ở đó, không sửa trong gói.

---

## Bước 8 · Kiểm tra, duyệt và góp ý

### Đầu vào
Phiếu ấn phẩm có phần B (và C hoặc D), file bài, ảnh, video trong `30_BanNhap/`. Với ảnh: kèm ảnh sản phẩm gốc để so.

### Các thao tác
1. **Kiểm bằng AI.** Chạy câu lệnh 8.1 trong [prompts.md](prompts.md). Ảnh thì upload ảnh hoàn chỉnh và ảnh gốc.
2. **Kiểm bằng mắt.** AI không thay được bước này:
   - Xem ảnh ở kích thước thật và trên điện thoại.
   - Đọc to bài viết.
   - Xem video với tiếng tắt, rồi bật tiếng.
   - So bao bì trong ảnh với ảnh gốc.
3. **Quyết định.**
   - Đạt đủ [8 tiêu chí](../../docs/review-criteria.md): ghi READY ở phần E, chuyển file sang `40_DaDuyet/`.
   - Chưa đạt: gửi phản hồi chia "bắt buộc sửa" và "nên sửa" (câu lệnh 8.2), tối đa 8 dòng. Trạng thái về NHÁP.
4. **Duyệt thêm khi cần.** Bài có công dụng sức khỏe hoặc khuyến mại: gửi trưởng nhóm duyệt thêm trước khi ghi READY.
5. **Giới hạn vòng.** Tối đa 2 vòng sửa. Vòng 3 thì trưởng nhóm quyết: duyệt, sửa trực tiếp, hoặc bỏ ấn phẩm.
6. Cập nhật trạng thái trong [bảng theo dõi](../../templates/forms/tracking-sheet.csv).

### Thời hạn
Duyệt trong 1 ngày làm việc kể từ khi nhận.

### Xong khi
Đạt 8 tiêu chí, phần E đã ký, file ở `40_DaDuyet/`.

---

## Bước 9 · Đăng và theo dõi 48 giờ đầu

### Đầu vào
Bản READY trong `40_DaDuyet/`, lịch đăng.

### Các thao tác
1. **Rà lần cuối** (câu lệnh 9.1): link Shopee Mall teemoon.vn, giá khớp bảng sản phẩm ngày đăng, đúng kích thước, đúng caption.
2. **Bật nhãn "nội dung AI"** nếu ảnh AI trông như ảnh thật (phần C của phiếu ghi ảnh nào do AI tạo).
3. **Đặt lịch.** Facebook qua Meta Business Suite, TikTok qua TikTok Studio, Shopee qua Seller Centre.
4. **Khi bài lên:** mở bài, bấm thử link, dán link vào phiếu (phần F) và bảng theo dõi. Trạng thái ĐÃ ĐĂNG.
5. **Trực bình luận 48 giờ.** Mỗi 4 giờ làm việc xem một lần. Phân loại và trả lời theo [comment-replies.md](../../templates/forms/comment-replies.md) (câu lệnh 9.2).
6. **Báo ngay trưởng nhóm** khi có: phản ánh bỏng, kích ứng, dị ứng; khiếu nại chất lượng; bình luận có dấu hiệu lan rộng; câu hỏi không có trong bảng sản phẩm.
7. **Sau 7 ngày:** ghi view, tương tác vào bảng theo dõi.

### Xong khi
Bài lên đúng lịch; câu hỏi được trả lời trong 4 giờ làm việc; phản ánh an toàn đã chuyển trưởng nhóm.

## Lỗi hay gặp
- Tin hoàn toàn vào bảng kiểm của AI, không mở ảnh ở kích thước thật.
- Phản hồi chung chung ("chưa ổn", "sửa lại cho hay hơn"). Mỗi dòng phải ghi vị trí và sửa thành gì.
- Sửa thẳng vào file của người làm. Người duyệt ghi phản hồi, người làm sửa.
- Tranh luận hoặc phủ nhận dưới bình luận chê. Ghi nhận và mời nhắn riêng.
- Xóa bình luận tiêu cực. Chỉ ẩn spam và bình luận vi phạm chính sách nền tảng.

## Bảng theo dõi ấn phẩm

Mở [tracking-sheet.csv](../../templates/forms/tracking-sheet.csv) bằng Google Sheets, lưu ở `20_ChienLuoc/`. Một dòng một ấn phẩm, cả nhóm dùng chung.

| Ai điền | Cột |
|---|---|
| Trưởng nhóm (bước 4) | Mã, ngày, kênh, SKU, định dạng, template, người làm, link phiếu; trạng thái NHÁP |
| Người làm (bước 5–7) | Link file; trạng thái CHỜ DUYỆT |
| Người duyệt (bước 8) | Vòng sửa, người duyệt; trạng thái READY hoặc về NHÁP |
| Người đăng (bước 9) | Link bài đăng; trạng thái ĐÃ ĐĂNG; view, tương tác sau 7 ngày |

Tỷ lệ tương tác = tương tác ÷ view. Trong Google Sheets dùng `=IF(O2=0,"",P2/O2)`.

So sánh kết quả trong cùng kênh, cùng định dạng. Không suy ra doanh số từ tương tác.

Dòng 2 là dòng mẫu, tên người là ví dụ.
