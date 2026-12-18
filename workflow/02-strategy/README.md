# Bước 2, 3, 4 · Chiến lược nội dung

**Người làm:** trưởng nhóm nội dung (chủ quy trình)
**Công cụ:** Claude (model theo [docs/models.md](../../docs/models.md)), bật tìm kiếm web ở bước 2, Project "Teemoon · Chiến lược"
**Nhận từ:** dữ liệu sạch trong `10_DuLieuSach` (bước 1), mục tiêu kinh doanh của chiến dịch
**Giao cho:** nhóm content (bước 5, 6, 7) qua phiếu ấn phẩm

Trưởng nhóm làm 3 bước liền nhau: research, chốt chiến lược, viết brief. Ngoài ra trưởng nhóm là người duyệt thêm ở bước 8 cho bài có công dụng sức khỏe hoặc khuyến mại, và là người quyết khi bài bị trả quá 2 vòng.

## Cài đặt một lần

Cách nhanh: tải thư mục [dist/02-strategy](../../dist/02-strategy/README.md) lên Project, làm theo `README.md` trong đó. Làm tay thì theo các bước dưới.

1. Tạo Project trong Claude tên **Teemoon · Chiến lược**, chọn model theo [docs/models.md](../../docs/models.md).
2. Dán [instruction.md](instruction.md) vào Project Instructions.
3. Tải vào kho tài liệu: [docs/rules.md](../../docs/rules.md), [phieu-an-pham.md](../../templates/forms/phieu-an-pham.md), các mẫu trong [templates/forms/](../../templates/forms/), bảng sản phẩm chuẩn, brand guideline, hồ sơ thương hiệu V3, đánh giá khách hàng Shopee (đã xóa tên), số liệu đối thủ, danh mục template ([B01–B12](../../templates/copy.md), [T01–T12](../../templates/image.md), bảng ghép [combos.md](../../templates/combos.md), [V01–V10](../../templates/video.md)).
4. Brief chiến dịch cũ để tham khảo khung: `cases/2027-01-tet-duong-lich-gia-dinh/campaign-brief.md`.

---

## Bước 2 · Research

### Đầu vào
- Dữ liệu sạch (bước 1), câu hỏi chiến dịch: bán gì, cho ai, dịp nào, bao lâu.

### Các thao tác
1. Viết câu hỏi chiến dịch thành 3 dòng, dán vào câu lệnh 2.1 trong [prompts.md](prompts.md). Bật tìm kiếm web.
2. Đọc kết quả. Mở link của 3–5 con số quan trọng nhất để kiểm.
3. Bỏ nhận định không có nguồn. Đánh dấu rõ chỗ nào là dữ liệu, chỗ nào là giả thuyết.
4. Rút gọn thành bản research khoảng 2 trang theo [research.md](../../templates/forms/research.md).

### Đầu ra
`20_ChienLuoc/Research_[ten-chien-dich].docx`

### Xong khi
Mỗi nhận định có nguồn; có 5 cơ hội nội dung; dữ liệu và giả thuyết tách riêng.

---

## Bước 3 · Đề xuất và chốt chiến lược

### Đầu vào
- Bản research, brand guideline, mục tiêu kinh doanh, nguồn lực (số người, số ngày, ngân sách nếu có).

### Các thao tác
1. Chạy câu lệnh 3.1: Claude đề xuất 3 phương án và bảng so sánh.
2. Hỏi lại chỗ chưa rõ. Chọn 1 phương án, ghi chỗ cần chỉnh.
3. Chạy câu lệnh 3.2 để có bản chốt 1 trang theo [chien-luoc-1-trang.md](../../templates/forms/chien-luoc-1-trang.md).
4. Trình người có thẩm quyền duyệt nếu chiến dịch có khuyến mại, ngân sách quảng cáo hoặc thông điệp về công dụng sức khỏe.

### Đầu ra
`20_ChienLuoc/ChienLuoc_[ten-chien-dich].docx`

### Xong khi
Có mục tiêu đo bằng con số; mỗi luận điểm truy ngược được về research; đã được duyệt (nếu cần).

---

## Bước 4 · Viết brief và phiếu ấn phẩm

### Đầu vào
- Bản chiến lược chốt.

### Các thao tác
1. Chạy câu lệnh 4.1: Claude viết campaign brief theo [campaign-brief.md](../../templates/forms/campaign-brief.md) và lịch đăng theo [lich-dang.csv](../../templates/forms/lich-dang.csv).
2. Kiểm lịch: hạn nộp duyệt sớm hơn ngày đăng ít nhất 2 ngày; mỗi người không quá số ấn phẩm làm được trong ngày (gợi ý: 3 bài, hoặc 2 bộ ảnh, hoặc 1 video).
3. Chạy câu lệnh 4.2 để tạo phần A của [phiếu ấn phẩm](../../templates/forms/phieu-an-pham.md) cho từng ấn phẩm.
4. Đọc từng phiếu, gán người viết, người làm ảnh, người làm video.
5. Chép lịch vào [bảng theo dõi](../../templates/forms/bang-theo-doi.csv), trạng thái NHÁP.
6. Gửi phiếu cho nhóm content. Ấn phẩm có khuyến mại ghi "chờ duyệt khuyến mại" cho đến khi có duyệt.

### Đầu ra
`20_ChienLuoc/`: campaign brief, lịch đăng, các phiếu ấn phẩm (đã có phần A).

### Xong khi
Ấn phẩm nào cũng có phiếu, mã template, người làm, hạn nộp.

---

## Việc hằng tuần

- Thứ Hai: xem bảng theo dõi, chạy câu lệnh 4.3 để tổng hợp tuần trước (bài nào tốt, bài nào kém, vì sao).
- Đổi một biến mỗi lần khi thử nghiệm (câu mở, ảnh, lời kêu gọi), không đổi nhiều thứ cùng lúc.
- Không suy ra doanh số từ lượt tương tác.

## Lỗi hay gặp
- Lấy số liệu Claude tìm trên web mà không mở link kiểm.
- Chiến lược có 6–7 tuyến nội dung, nhóm 4 người không làm nổi. Giữ 4–5 tuyến.
- Brief thiếu mã template nên content phải đoán.
- Đặt ngày đăng ngay sau hạn nộp, không còn thời gian cho vòng sửa.
