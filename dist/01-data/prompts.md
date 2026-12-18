<!-- Tự sinh bởi scripts/build.py từ workflow/01-data/prompts.md. Không sửa file này; sửa file gốc rồi chạy lại script. -->

# Câu lệnh bước 1

Chạy trong Project "Teemoon · Dữ liệu".

## 1.1 Kiểm kê và lọc trùng

```
Đọc toàn bộ thư mục Drive [link thư mục].
1. Kiểm kê: mỗi file ghi tên, nội dung chính trong 1 câu, ngày cập nhật.
2. Lọc trùng: với từng loại dữ liệu (danh mục sản phẩm, giá, thông số, số liệu bán, ảnh, đánh giá, link), cho biết đang nằm ở những file nào, file nào trùng hẳn nhau, nên chọn file nào làm chuẩn và vì sao.
3. File nào mới hoặc thay đổi từ ngày [ngày kiểm lần trước].
Trình bày bằng bảng. File nào không đọc được thì nói rõ.
```

## 1.2 Đối chiếu theo SKU

```
Với từng sản phẩm P01–P16, so các nguồn về: tên trên bao bì, quy cách (số miếng, số đôi, khối lượng), giá niêm yết, nhiệt độ, thời gian, thành phần, cách dùng, cảnh báo.
Lập bảng: SKU, trường thông tin, nguồn A ghi gì, nguồn B ghi gì, đề xuất dùng giá trị nào, lý do.
Chỉ liệt kê những trường có chênh lệch. Thêm mục cảnh báo: nội dung trái hướng dẫn an toàn, câu chữ chưa có căn cứ, link không chính hãng.
```

## 1.3 Viết báo cáo đối chiếu

```
Tôi đã quyết như sau cho các chỗ lệch: [dán quyết định].
Viết báo cáo theo bao-cao-doi-chieu.md: tóm tắt thay đổi, danh sách chỗ đã xử lý, chỗ còn cần xác minh (ai xác minh, hạn), ấn phẩm nào đang làm bị ảnh hưởng.
```

## 1.4 Kiểm giá hằng tuần

```
Đây là giá đang hiển thị trên Shopee Mall teemoon.vn hôm nay [ngày] cho các SKU: [dán hoặc upload ảnh chụp].
So với bảng sản phẩm chuẩn. Liệt kê SKU lệch giá, ghi rõ giá niêm yết hay giá khuyến mại tạm thời. Đối chiếu với lịch đăng tuần này: ấn phẩm nào có ghi giá của SKU bị lệch.
```

## 1.5 Gom đánh giá khách hàng

```
Đọc file đánh giá Shopee [tên file]. Xóa tên người viết. 
1. Đếm số đánh giá theo SKU và theo số sao.
2. Nhóm nội dung đánh giá thành 6–8 chủ đề (khen gì, chê gì, hỏi gì), mỗi chủ đề có số lượng và 2 câu trích nguyên văn.
3. Đánh giá nào nhắc tới bỏng, kích ứng, dị ứng: liệt kê riêng.
Kết quả lưu làm tài liệu cho bước 2 và bước 7.
```
