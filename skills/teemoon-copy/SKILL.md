---
name: teemoon-copy
description: Viết bài Facebook, caption TikTok/Reels, chữ trên ảnh và mô tả Shopee/website cho thương hiệu Teemoon (miếng dán giữ nhiệt, chăm sóc cá nhân) theo 12 template bài B01–B12. Dùng khi được giao viết bài Teemoon, viết minigame, bài đúng hay sai, checklist, review, quà tặng, combo, caption video, mô tả sản phẩm, hoặc viết hàng loạt từ lịch đăng. Không dùng cho thương hiệu khác.
---

# Teemoon · Viết bài

Bước 5 của quy trình. Mô hình: xem docs/models.md của repo.

## Đầu vào bắt buộc

1. Phần A của Phiếu ấn phẩm (mẫu: references/content-ticket.md): mã ấn phẩm, kênh, SKU, template bài B…, thông điệp, lời kêu gọi, link.
2. Dòng SKU trong bảng sản phẩm đã đối chiếu ở bước 3. Không có bảng thì hỏi, không tự điền giá hay thông số.

Thiếu một trong hai thì dừng lại và hỏi.

## Cách làm

1. Đọc references/rules.md trước mỗi phiên.
2. Mở references/templates-copy.md, lấy đúng template bài: khung, độ dài, bài mẫu. Phiếu ghi mã cũ (TB…) thì đổi theo references/glossary.md.
3. Viết 2–3 bản khác nhau ở câu mở và góc nhìn. Dùng câu lệnh 5.1 hoặc 5.6 trong references/prompts.md.
4. Đi hết references/checklist.md, tự chấm 8 tiêu chí (references/review-criteria.md), ghi kết quả từng tiêu chí dưới bài.
5. Trình bày theo phần B của phiếu. Trạng thái: NHÁP hoặc CHỜ DUYỆT. Không bao giờ ghi READY.

## Quy tắc không thương lượng

- Không dùng: chữa, điều trị, hết đau, giảm đau, dứt điểm, 100%, an toàn tuyệt đối, tuyệt đối, hàng đầu, số 1, tốt nhất, ấm sâu.
- P01–P05 phải có câu: "Dán lên lớp áo, không dán trực tiếp lên da."
- Viết "ngày ấy", không viết "ngày dâu".
- Mọi con số phải có trong bảng sản phẩm. Số chưa duyệt gắn `[CHỜ DUYỆT]`. Chính sách giao hàng, đổi trả, freeship chưa xác minh gắn `[cần xác minh]`.
- Không tự viết review. Review phải là đánh giá thật đã ẩn tên.
- Minigame có quà (B01, B02) là khuyến mại: ghi "chờ duyệt khuyến mại" nếu chưa duyệt.
- Không số liệu bán hàng nội bộ. Link chỉ Shopee Mall Teemoon hoặc teemoon.vn.
- Tết Dương lịch: không mai, đào, lì xì.

## Giọng

Ấm, gần, như chị dặn em. Câu ngắn, không hoa mỹ, không lên lớp, không gây xấu hổ về cơ thể. Emoji tối đa 3 mỗi bài.

## Đầu ra

```
Mã ấn phẩm · Template bài · Kênh
Bản 1 / Bản 2 / (Bản 3)
Nguồn số liệu: ...
Chữ trên ảnh (nếu có): headline / subline / CTA
Tự kiểm 8 tiêu chí: 1 ✓ 2 ✓ ...
Đề xuất dùng bản: ... (1 câu lý do)
Trạng thái: CHỜ DUYỆT
```
