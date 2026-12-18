# Bước 7 · Làm video

**Người làm:** chuyên viên content phụ trách video
**Công cụ:** Claude (model theo [docs/models.md](../../docs/models.md)) (kịch bản), điện thoại (quay), CapCut hoặc phần mềm dựng tương đương
**Nhận từ:** phiếu ấn phẩm có phần A (bước 4)
**Giao cho:** người duyệt (bước 8)

AI viết kịch bản, danh sách cảnh, phụ đề và caption. Người làm quay bằng sản phẩm thật và dựng. Không dùng AI tạo cảnh có sản phẩm, vì bao bì và cách dán phải đúng như thật.

## Cài đặt một lần

1. Tạo Project tên **Teemoon · Video** (Claude hoặc ChatGPT), model theo [docs/models.md](../../docs/models.md).
2. Tải [dist/projects/07-video.zip](../../dist/projects/07-video.zip), giải nén. Chép `INSTRUCTIONS.txt` vào Instructions của Project, tải các file còn lại lên kho tài liệu, tải thêm file từ Drive theo `README.md` trong gói. Gói gồm những file nào: [dist/README.md](../../dist/README.md).
3. Cài skill `teemoon-video`: [dist/skills/teemoon-video.zip](../../dist/skills/teemoon-video.zip) (cách cài ở [skills/README.md](../../skills/README.md)).
4. Chuẩn bị đạo cụ cố định: sản phẩm thật của các SKU đang chạy, áo thun lớp trong để quay cảnh dán, nền kem, đèn.

File gốc của Instructions là [instruction.md](instruction.md). Sửa ở đó, không sửa trong gói.

## Quy trình làm một video

### Đầu vào
- Phiếu ấn phẩm, phần A: template V01–V10, thời lượng, sản phẩm, thông điệp.
- Nếu phần B đã có caption thì dùng; nếu chưa, video tự viết caption theo B11 và người viết xem lại khi duyệt.

### Các thao tác
1. **Đọc phần A.** Kiểm template, thời lượng, sản phẩm.
2. **Lấy kịch bản.** Chạy câu lệnh 7.1 trong [prompts.md](prompts.md). Claude đưa 3 câu mở, kịch bản theo giây, danh sách cảnh, phụ đề, caption.
3. **Duyệt nhanh kịch bản.** Với video có lời nói về công dụng hoặc có giá, gửi kịch bản cho trưởng nhóm xem trước khi quay. Video khác thì quay luôn.
4. **Chuẩn bị quay.** In hoặc mở [shot-list.md](../../templates/forms/shot-list.md), đánh dấu từng cảnh khi quay xong.
5. **Quay.** Quay dọc 9:16, 1080×1920, ánh sáng đủ. Mỗi cảnh quay 2–3 lần. Cảnh dán miếng nhiệt luôn dán lên áo, quay cận tay.
6. **Dựng.** Cắt theo kịch bản, gắn phụ đề, chữ trên màn hình. Chừa vùng giao diện phía trên khoảng 250px và phía dưới khoảng 340px.
7. **Tự kiểm.** Xem lại trên điện thoại với âm thanh tắt (phần lớn người xem không bật tiếng), đi hết [checklist.md](checklist.md).
8. **Nộp.** Xuất MP4, lưu `30_BanNhap/video/` cùng file phụ đề. Điền phần D của phiếu, đổi trạng thái CHỜ DUYỆT, báo người duyệt.

### Đầu ra
- File video MP4 9:16, file phụ đề, caption, phiếu ấn phẩm có phần D.

### Xong khi
- Đúng khung giây của template, đúng thời lượng.
- Sản phẩm giữ nhiệt có cảnh dán lên lớp áo và câu lưu ý trên màn hình.
- Xem không cần tiếng vẫn hiểu.
- Đạt checklist, trạng thái CHỜ DUYỆT.

### Khi bị trả lại
Sửa đúng các dòng "bắt buộc sửa". Nếu phải quay lại cảnh, chỉ quay cảnh đó. Tăng số phiên bản.

## Lỗi hay gặp
- 3 giây đầu là logo hoặc lời chào. Mở bằng câu hỏi hoặc tình huống.
- Dùng lại video cũ trên YouTube có cảnh dán miếng nhiệt lên da.
- Lời nói dài, đọc như văn viết. Câu nói dưới 12 chữ.
- Quay cảnh nhăn nhó vì đau.
- Nhạc có bản quyền không dùng được trên kênh doanh nghiệp. Dùng thư viện nhạc thương mại của nền tảng.
