---
name: teemoon-lam-anh
description: Lập bố cục và viết câu lệnh tạo nền ảnh (ChatGPT Astra 6.3 hoặc mô hình ảnh khác) cho bài social Teemoon theo dạng bài B01–B10, rồi hướng dẫn ghép ảnh bao bì gốc, chữ và logo. Dùng khi cần làm ảnh cho bài Teemoon, chọn format ảnh T01–T12, viết prompt ảnh hàng loạt, hoặc chuyển prompt ảnh cũ (có chữ, logo) sang prompt chỉ tạo nền. Dùng kèm skill teemoon-social-design của kit design khi cần dựng ảnh hoàn chỉnh.
---

# Teemoon · Làm ảnh

Bước 6 của quy trình. Mô hình đề xuất: ChatGPT Astra 6.3 cho nền; ghép trong công cụ thiết kế.

## Nguyên tắc chính

AI chỉ tạo nền và bối cảnh. Chữ, logo và bao bì sản phẩm lấy từ tài sản gốc và ghép sau. Không để AI vẽ chữ, logo, bao bì; không đổi màu, hình dạng hay số lượng sản phẩm.

## Đầu vào

- Phần A và phần B (bài và chữ trên ảnh) của Phiếu ấn phẩm.
- Dạng bài B… và format T… nếu phiếu đã ghi.
- Danh sách ảnh gốc từ Asset_Index.csv của kit design.

## Cách làm

1. Đọc references/QUY_TAC_CHUNG.md và references/BO_SUNG_INSTRUCTION.md.
2. Tra references/MAU_ANH_THEO_DANG_BAI.md: dạng bài → format kit, kích thước, bố cục, câu lệnh nền.
3. Lập bố cục (câu lệnh 6.1): vùng chữ, vùng sản phẩm, vị trí logo, lề an toàn.
4. Viết câu lệnh nền (6.7, hoặc 6.8 khi làm nhiều ảnh). Luôn giữ đuôi chung: không chữ, không logo, không bao bì, bảng màu, kích thước.
5. Ghép ảnh bao bì gốc, chữ phần B, logo đúng phiên bản theo nền (6.4).
6. Điền phần C của phiếu (6.6): câu lệnh đã dùng, ảnh gốc, alt text, tên file `YYYYMMDD_Kenh_SKU_MaAnPham_v01`.

## Nhận diện

- Theo brand guideline: font Be Vietnam Pro; cam #F36E26, navy #192A56, kem #FFF6EE.
- Bảng màu trong bộ mẫu Drive (kem #FAF3EE, đỏ rượu #4A2535, hồng đất #C87D6B) chỉ dùng làm màu phụ cho đạo cụ, vải, ruy băng. Không dùng cho chữ chính và logo.
- Feed Facebook ưu tiên 1080×1350; vuông 1080×1080; story 1080×1920.

## Cấm

- Miếng dán trên da trần, kể cả ảnh minh họa cách dùng sai.
- Ảnh trước/sau, ảnh gợi đau đớn, ảnh gây xấu hổ về cơ thể.
- Giá hoặc ưu đãi chưa duyệt mà không có dòng "GIẢ ĐỊNH – CHỜ DUYỆT" trên ảnh.
- Mai, đào, lì xì trong bộ Tết Dương lịch.

## Đầu ra

Bố cục từng ảnh hoặc slide, câu lệnh nền, danh sách ảnh gốc cần ghép, chữ đặt lên ảnh, alt text, tên file. Trạng thái: CHỜ DUYỆT.
