<!-- Tự sinh bởi scripts/build.py từ templates/forms/bang-san-pham-cot.md. Không sửa file này; sửa file gốc rồi chạy lại script. -->

# Cột của bảng sản phẩm chuẩn

File: `10_DuLieuSach/Bang_San_Pham.xlsx`. Một dòng một SKU (P01–P16). Bản đầu lấy từ `brand/product-claims.xlsx` và thêm các cột còn thiếu.

| Cột | Ví dụ (P01) | Ghi chú |
|---|---|---|
| Mã | P01 | Không đổi mã khi đổi bao bì |
| Tên trên bao bì | Miếng dán giữ nhiệt bụng kinh | Đúng chữ in trên bao bì |
| Quy cách | 7 miếng/túi | |
| Giá niêm yết | 106.000đ | Không ghi giá khuyến mại ở đây |
| Ngày kiểm giá | 2026-12-17 | |
| Thông số được nói | khoảng 55°C; đến 8 tiếng | Chỉ những số có căn cứ |
| Thành phần được nói | gừng, ngải cứu, ích mẫu | |
| Cách dùng | Dán lên lớp áo, không dán trực tiếp lên da | Theo bao bì |
| Cảnh báo bắt buộc | Dán lên lớp áo, không dán trực tiếp lên da | Câu này phải có trên mọi ấn phẩm của SKU |
| Câu không được dùng | giảm đau tạm thời; chữa đau bụng kinh | |
| Trạng thái claim | CHỜ DUYỆT / ĐÃ DUYỆT | Theo `product-claims.xlsx` hiện tất cả CHỜ DUYỆT |
| Người duyệt claim | | |
| Link Shopee Mall | | |
| Ảnh gốc | đường dẫn trong `asset-index.csv` | |
| Nguồn | tên file, mục | |
| Ghi chú | | |

Ô chưa chắc ghi `[cần xác minh]`, không để trống.
