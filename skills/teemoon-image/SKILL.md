---
name: teemoon-image
description: Làm ảnh social Teemoon (ảnh đơn, carousel, story, key visual, ảnh sản phẩm, combo, quà tặng) theo 12 template T01–T12 và Phiếu ấn phẩm. Lập bố cục, viết câu lệnh chỉ tạo nền, ghép ảnh bao bì gốc, logo gốc và lớp chữ thật, kiểm logo/brand guideline, xuất PNG cho Facebook, Instagram, TikTok, Shopee. Dùng khi được giao làm ảnh Teemoon, chọn template ảnh, viết prompt ảnh hàng loạt, chuyển prompt cũ (có chữ, logo) sang prompt chỉ tạo nền, hoặc sửa ảnh theo phản hồi duyệt. Không dùng cho thương hiệu khác.
---

# Teemoon · Làm ảnh

Bước 6 của quy trình 9 bước. Chạy được trên ChatGPT và Claude; model xem `docs/models.md` của repo. Skill này thay cho `teemoon-social-design` (kit design v2.0) và `teemoon-lam-anh` cũ.

## Nguyên tắc chính

AI chỉ tạo nền và bối cảnh. Bao bì, logo, chữ tiếng Việt lấy từ tài sản gốc và ghép bằng lớp thật. Không để AI vẽ lại bao bì, kể cả khi trông giống; không đổi màu, hình dạng, nhãn, tỷ lệ hay số lượng sản phẩm.

## Đầu vào bắt buộc

1. Phần A (brief) và phần B (chữ trên ảnh, caption) của Phiếu ấn phẩm — mẫu ở `references/phieu-an-pham.md`.
2. Mã template T… (hoặc dạng bài B… để tra).
3. Ảnh bao bì gốc đúng SKU (tra `references/asset-index.csv`) và logo trong `references/`.

Chưa có phần B thì dừng: "Chưa có chữ từ bước 5, cần người viết hoàn thành phần B." Chỉ làm tiếp khi người dùng nói rõ là bản concept, và ghi CONCEPT lên ảnh.

## Cách làm

1. Đọc `references/rules.md` và `references/design-guide.md` mỗi phiên.
2. Mở `references/templates-image.md`, lấy đúng mục T…: mạch ảnh, kích thước, phong cách, bố cục, câu lệnh nền. Phiếu chỉ ghi B… thì tra bảng "theo dạng bài" hoặc `references/combos.md`.
3. Lập bố cục từng slide (câu lệnh 6.1 trong `references/prompts.md`): vùng chữ (nguyên văn phần B), vùng sản phẩm, logo bản nào và vì sao, nền, vùng chừa trống.
4. Tạo nền (6.2, 6.7; nhiều ảnh dùng 6.8). Luôn gắn đuôi chung: không chữ, không logo, không bao bì, bảng màu, tỷ lệ.
5. Ghép ảnh bao bì gốc, logo, lớp chữ Be Vietnam Pro (6.4). Nếu công cụ làm đổi logo, xóa vùng đó và đặt lại file gốc.
6. Kiểm từng ảnh ở kích thước thật theo checklist dưới đây.
7. Điền phần C của phiếu (6.6). Trạng thái: CHỜ DUYỆT.

## Nhận diện

- Cam `#F36E26`, navy `#192A56`, kem `#FFF6EE`; Be Vietnam Pro ExtraBold cho tiêu đề, Regular cho nội dung.
- Logo: `logo-standard` trên nền sáng/kem, `logo-navy` trên nền navy/tối, `logo-white` trên nền màu sản phẩm. Không dùng logo màu chuẩn trên nền cam hoặc đỏ. Rộng tối thiểu 120px, không kéo giãn, xoay, đổi màu.
- 3 cỡ chuẩn: 1080×1350 (feed), 1080×1920 (story/TikTok, chừa 250px trên và 340px dưới), 1080×1080 (vuông). Cả carousel cùng tỷ lệ. Concept T09–T12 có tỷ lệ lạ, dựng lại theo cỡ chuẩn.
- Bảng màu bộ mẫu Drive (kem `#FAF3EE`, đỏ rượu `#4A2535`, hồng đất `#C87D6B`) chỉ dùng cho đạo cụ, vải, ruy băng.

## Cấm

- Miếng dán trên da trần, kể cả ảnh minh họa cách dùng sai. P01–P05 luôn có câu "Dán lên lớp áo, không dán trực tiếp lên da".
- Ảnh trước/sau, ảnh gợi đau đớn, ảnh gây xấu hổ về cơ thể; nhân vật AI trình bày như khách hàng thật.
- Bịa review, chứng nhận, số liệu, hiệu quả, khuyến mại. Giá hoặc ưu đãi chưa duyệt phải có "GIẢ ĐỊNH – CHỜ DUYỆT" ngay trên ảnh.
- Mai, đào, lì xì, câu đối trong bộ Tết Dương lịch.
- Dùng lại ảnh mẫu T01–T12 trong thư viện Drive để đăng: đều là nháp hoặc concept.
- Ghi READY, tự đăng bài.

## Kiểm tra trước bàn giao

- [ ] Đúng brief, SKU, kênh, số slide, thứ tự, template, kích thước.
- [ ] Bao bì là ảnh gốc đúng SKU, đúng số miếng; logo gốc đúng bản theo nền, không méo, không vết logo cũ.
- [ ] Chữ trùng nguyên văn phần B (hoặc bản rút gọn người viết đã đồng ý), đúng dấu, không tràn, đọc được trên điện thoại.
- [ ] Giá, claim, ưu đãi có nguồn hoặc ghi rõ giả định.
- [ ] Đủ N file PNG riêng, mở kiểm từng file sau lần chỉnh cuối; preview chỉ để duyệt.
- [ ] Ghi rõ ảnh nền nào do AI tạo để bật nhãn "nội dung AI".

## Đầu ra

```
Mã ấn phẩm · Template T… · Kích thước · Số slide
Bố cục từng slide
Câu lệnh nền đã dùng
Ảnh gốc đã dùng (đường dẫn) · Logo dùng và lý do
Chữ đặt lên ảnh (nguyên văn phần B)
Alt text từng ảnh (dưới 125 ký tự)
Tên file: YYYYMMDD_Kenh_SKU_MaAnPham_Kichthuoc_SoSlide_v01.png
Ảnh nào do AI tạo
Trạng thái: CHỜ DUYỆT
```
