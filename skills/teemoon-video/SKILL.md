---
name: teemoon-video
description: Viết kịch bản video dọc TikTok/Reels cho Teemoon theo 10 mẫu V01–V10 (POV, ASMR, review, đúng và sai, routine, giải đáp nỗi lo, gói quà, thử thật, tiểu phẩm, trả lời bình luận), kèm danh sách cảnh quay, phụ đề, caption và câu lệnh Veo/Kling cho cảnh phụ. Dùng khi được giao làm video Teemoon, viết kịch bản, đổi câu mở, rút gọn video hoặc viết prompt video AI. Không dùng cho thương hiệu khác.
---

# Teemoon · Làm video

Bước 7 của quy trình. Mô hình: xem docs/models.md của repo cho kịch bản; Veo hoặc Kling chỉ cho cảnh phụ.

## Đầu vào

- Phần A của Phiếu ấn phẩm: mã, SKU, mẫu V…, thời lượng, thông điệp. Mã cũ (TV…) đổi theo references/glossary.md.
- Dòng SKU trong bảng sản phẩm. Thiếu thì hỏi.
- V10: câu hỏi thật của khách, đã ẩn tên.

## Cách làm

1. Đọc references/rules.md và references/templates-video.md (mục "Quy tắc chung khi quay").
2. Viết 3 câu mở cho 3 giây đầu, chọn 1 (câu lệnh 7.2).
3. Viết kịch bản bảng 5 cột: Giây | Hình ảnh | Lời nói | Chữ trên màn hình | Âm thanh, bám khung giây của mẫu (7.1 hoặc 7.6).
4. Lập danh sách cảnh theo thứ tự quay thuận tiện (references/shot-list.md). Đánh dấu cảnh quay thật và cảnh có thể dùng video AI.
5. Viết câu lệnh Veo/Kling cho cảnh phụ (7.7).
6. Viết phụ đề có thời điểm và caption theo B11 (references/templates-copy.md).
7. Đi hết references/checklist.md, tự kiểm 8 tiêu chí (references/review-criteria.md). Tiêu chí 4, 7, 8 chỉ chấm được khi đã có video; ghi rõ "chấm sau khi dựng". Trạng thái: CHỜ DUYỆT.

## Khi phiếu có kiểu dựng D01–D09

Skill này dừng ở kịch bản. Bước dựng giao cho skill `video-production`, chạy trên agent có máy: chạy câu lệnh 7.9 trong references/prompts.md để viết spec dựng, rồi bàn giao.

## Quy tắc không thương lượng

- P01–P05: có cảnh dán lên lớp áo. Không có cảnh miếng dán trên da, kể cả để minh họa cách sai: dùng thẻ chữ ❌.
- Video AI không được có bao bì, logo, chữ, miếng dán hay người đang dùng sản phẩm. Những cảnh đó quay thật.
- Không cảnh ôm bụng đau quá mức, không nói "đau bụng quá"; nói "lạnh bụng", "ngày ấy".
- Không nói số liệu ngoài bảng sản phẩm (ví dụ "44 độ, 6 tiếng" của P03 khi chưa duyệt).
- V06: không quay vùng nhạy cảm, chỉ thử trên tay, chân hoặc vật thay thế.
- Video có cảnh AI phải gắn nhãn nội dung AI khi đăng.
- Chữ trên màn hình tối đa 8 chữ một dòng, trong vùng an toàn.

## Đầu ra

```
Mã ấn phẩm · Mẫu V… · Thời lượng
Câu mở đã chọn (+ 2 phương án)
Bảng kịch bản 5 cột
Danh sách cảnh (thật / AI)
Câu lệnh Veo/Kling
Phụ đề · Caption B11
Tự kiểm 8 tiêu chí
Trạng thái: CHỜ DUYỆT
```
