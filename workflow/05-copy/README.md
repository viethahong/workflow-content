# Bước 5 · Viết bài

**Người làm:** chuyên viên content phụ trách chữ
**Công cụ:** Claude (model theo [docs/models.md](../../docs/models.md)), Project "Teemoon · Viết bài"
**Nhận từ:** phiếu ấn phẩm có phần A (bước 4)
**Giao cho:** người làm ảnh (bước 6) nếu ấn phẩm có ảnh; người duyệt (bước 8)

Người viết chịu trách nhiệm toàn bộ câu chữ của ấn phẩm: caption, hashtag, chữ trên ảnh, chữ từng slide, mô tả Shopee. Người làm ảnh và người làm video dùng nguyên văn phần này.

## Cài đặt một lần

1. Tạo Project tên **Teemoon · Viết bài** (Claude hoặc ChatGPT), model theo [docs/models.md](../../docs/models.md).
2. Tải [dist/projects/05-copy.zip](../../dist/projects/05-copy.zip), giải nén. Chép `INSTRUCTIONS.txt` vào Instructions của Project, tải các file còn lại lên kho tài liệu, tải thêm file từ Drive theo `README.md` trong gói. Gói gồm những file nào: [dist/README.md](../../dist/README.md).
3. Cài skill `teemoon-copy`: [dist/skills/teemoon-copy.zip](../../dist/skills/teemoon-copy.zip) (cách cài ở [skills/README.md](../../skills/README.md)).

File gốc của Instructions là [instruction.md](instruction.md). Sửa ở đó, không sửa trong gói.

## Quy trình làm một ấn phẩm

### Đầu vào
- Phiếu ấn phẩm, phần A đã xong: mã template B01–B12, sản phẩm, thông điệp, tối đa 3 ý, lời kêu gọi, link.

### Các thao tác
1. **Đọc phần A.** Kiểm template, sản phẩm, 3 ý được nói. Ý nào không có trong bảng sản phẩm thì hỏi trưởng nhóm, không tự thêm.
2. **Viết 3 bản.** Chạy câu lệnh 5.1 trong [prompts.md](prompts.md). Claude viết 3 bản theo đúng khung template.
3. **Chọn và sửa.** Chọn 1 bản. Đọc to một lượt, sửa chỗ nghe như máy viết: bỏ câu sáo, bỏ từ thừa, thay từ Hán Việt khó bằng từ thường dùng.
4. **Viết chữ trên ảnh.** Nếu ấn phẩm có ảnh, chạy câu lệnh 5.2 để có headline, subline, CTA, chữ từng slide. Headline dưới 8 chữ.
5. **Đối chiếu số.** Mỗi giá, thông số, quy cách phải trùng bảng sản phẩm. Ghi nguồn (dòng SKU) vào phần B.
6. **Tự kiểm.** Chạy câu lệnh 5.3 rồi đi hết [checklist.md](checklist.md).
7. **Nộp.** Lưu bài vào `30_BanNhap/bai/`, điền phần B của phiếu, đổi trạng thái CHỜ DUYỆT.
   - Ấn phẩm có ảnh: báo người làm ảnh để bắt đầu bước 6. Bài và ảnh được duyệt cùng nhau.
   - Ấn phẩm chỉ có chữ (mô tả Shopee, bài text): báo người duyệt.

### Đầu ra
- Bài hoàn chỉnh (file `.docx` hoặc Google Doc) và phần B của phiếu.

### Xong khi
- Đúng khung và độ dài của template.
- Mọi con số có nguồn.
- Sản phẩm giữ nhiệt có câu "Dán lên lớp áo, không dán trực tiếp lên da."
- Đạt checklist, trạng thái CHỜ DUYỆT.

### Khi bị trả lại
Sửa đúng các dòng "bắt buộc sửa" (câu lệnh 5.4). Nếu sửa chữ trên ảnh, báo người làm ảnh để cập nhật ảnh. Tăng số phiên bản.

## Lỗi hay gặp
- Claude tự thêm công dụng nghe hợp lý nhưng không có trong bảng ("lưu thông máu", "giảm stress"). Xóa.
- Câu mở chung chung kiểu "Bạn đã bao giờ…", "Trong cuộc sống bận rộn…". Thay bằng một khoảnh khắc cụ thể.
- Quá 3 emoji, hashtag dài.
- Giá trên bài khác giá trên Shopee vào ngày đăng. Kiểm lại vào ngày đăng.
- Nhắc lại câu chữ đã bị loại ở bước 1 ("giảm cổ rùa", "chống lão hóa").
