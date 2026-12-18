---
# Phần đầu máy đọc được: Claude, ChatGPT và người duyệt cùng dựa vào đây. Cập nhật mỗi khi đổi trạng thái.
ma_an_pham: 
ngay_dang:        # YYYY-MM-DD
kenh:             # FB | IG | TT | SP | WEB
sku:              # P01–P16, nhiều sản phẩm ghi MIX
template_bai:     # B01–B12 (templates/copy.md)
template_anh:     # T01–T12 (templates/image.md), trống nếu không có ảnh
template_video:   # V01–V10 (templates/video.md), trống nếu không có video
kieu_dung:        # D01–D09 (templates/video-production.md), trống nếu người tự quay và dựng
trang_thai: NHÁP  # NHÁP | CHỜ DUYỆT | READY | ĐÃ ĐĂNG
phien_ban: v01
vong_duyet: 0     # 0, 1, 2
---

# Phiếu ấn phẩm

Mỗi ấn phẩm có một phiếu. Trưởng nhóm tạo phiếu ở bước 4, sau đó phiếu đi qua từng bước, mỗi người điền đúng phần của mình và không sửa phần của người khác. Lưu phiếu cùng thư mục với file ấn phẩm, tên `YYYYMMDD_Kenh_SKU_MaAnPham_phieu.md`.

Phiếu này gộp "brief ấn phẩm" của quy trình 9 bước và mẫu `Post_Brief.md` của kit design v2.0 cũ, để người viết, người làm ảnh, người làm video và người duyệt cùng nhìn một tờ.

---

## A. Brief (bước 4 · Trưởng nhóm)

- Mã ấn phẩm:
- Ngày đăng / kênh / giai đoạn chiến dịch:
- Định dạng: bài ảnh đơn / carousel / story / video / mô tả Shopee
- Template: B… (bài) · T… (ảnh) · V… (video) · D… (kiểu dựng, nếu AI dựng), chọn theo [combos.md](../combos.md)
- Mục tiêu (1 câu):
- Khách hàng / insight:
- Sản phẩm (SKU):
- Thông điệp chính (dưới 15 chữ):
- Tối đa 3 ý được nói (lấy từ bảng sản phẩm, ghi dòng):
- Lời kêu gọi và link:
- Bắt buộc có:
- Không được có:
- Khuyến mại: không có / chờ duyệt khuyến mại / đã duyệt (người duyệt, ngày)
- Người viết / người làm ảnh / người làm video:
- Hạn nộp duyệt (sớm hơn ngày đăng ít nhất 2 ngày):

## B. Chữ (bước 5 · Người viết)

- Headline trên ảnh / bìa video:
- Subline:
- CTA trên ảnh:
- Chữ từng slide (nếu carousel):
  - Slide 1:
  - Slide 2:
- Caption hoàn chỉnh:
- Hashtag:
- Nguồn của từng con số (file, dòng SKU):
- Trạng thái: NHÁP / CHỜ DUYỆT

## C. Ảnh (bước 6 · Người làm ảnh)

- Template ảnh (T01–T12) / kích thước / số slide:
- Bố cục từng slide (vị trí chữ, sản phẩm, logo, nền, lề):
- Ảnh gốc đã dùng (đường dẫn trong `asset-index.csv`):
- Logo dùng (standard / navy / white) và lý do theo màu nền:
- Câu lệnh nền đã dùng (không vẽ lại bao bì, logo, chữ):
- Alt text:
- File xuất:
- Chữ có thay đổi so với phần B không? Nếu có, ghi lý do và đã báo người viết:
- Trạng thái: NHÁP / CHỜ DUYỆT

## D. Video (bước 7 · Người làm video)

- Template / thời lượng:
- Kiểu dựng (D01–D09) và link spec dựng (nếu AI dựng):
- Khối đồ hoạ đã dùng:
- Chỗ agent đề nghị người kiểm lại (`can_nguoi_kiem` trong spec):
- Câu mở 3 giây đầu:
- Link kịch bản và danh sách cảnh:
- Cảnh dán lên lớp áo có ở giây thứ: (bắt buộc với P01–P05)
- File xuất / phụ đề:
- Caption (lấy từ phần B hoặc viết theo B11):
- Trạng thái: NHÁP / CHỜ DUYỆT

## E. Duyệt (bước 8 · Người duyệt)

- Vòng: 1 / 2
- Kết quả 8 tiêu chí: đạt / không đạt (ghi số tiêu chí)
- Bắt buộc sửa:
- Nên sửa:
- Cần trưởng nhóm duyệt thêm (công dụng sức khỏe, khuyến mại): có / không · người duyệt thêm:
- Kết luận: READY / trả lại sửa
- Người duyệt, ngày:

## F. Đăng (bước 9 · Người đăng)

- Giờ đăng thực tế:
- Link bài:
- Nhãn nội dung AI: đã bật / không cần
- Bình luận cần báo trưởng nhóm (48 giờ đầu):
- Trạng thái: ĐÃ ĐĂNG
