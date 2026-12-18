# Bảng theo dõi ấn phẩm

Mở [bang-theo-doi.csv](../../templates/forms/bang-theo-doi.csv) bằng Google Sheets, lưu ở `20_ChienLuoc/`. Một dòng một ấn phẩm, cả nhóm dùng chung.

| Ai điền | Cột |
|---|---|
| Trưởng nhóm (bước 4) | Mã, ngày, kênh, SKU, định dạng, template, người làm, link phiếu; trạng thái NHÁP |
| Người làm (bước 5–7) | Link file; trạng thái CHỜ DUYỆT |
| Người duyệt (bước 8) | Vòng sửa, người duyệt; trạng thái READY hoặc về NHÁP |
| Người đăng (bước 9) | Link bài đăng; trạng thái ĐÃ ĐĂNG; view, tương tác sau 7 ngày |

Tỷ lệ tương tác = tương tác ÷ view. Trong Google Sheets dùng `=IF(O2=0,"",P2/O2)`.

So sánh kết quả trong cùng kênh, cùng định dạng. Không suy ra doanh số từ tương tác.

Dòng 2 là dòng mẫu, tên người là ví dụ.
