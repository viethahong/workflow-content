<!-- Tự sinh bởi scripts/build.py từ templates/image.md. Không sửa file này; sửa file gốc rồi chạy lại script. -->

# 12 template ảnh T01–T12

Dùng ở bước 6 ([workflow/04-image](https://github.com/viethahong/workflow-content/blob/main/workflow/04-image/README.md)). Phiếu ấn phẩm ghi mã ảnh T… ở phần A; người làm ảnh mở đúng mục bên dưới để lấy mạch ảnh, kích thước, bố cục và câu lệnh nền.

Mỗi template gồm: dùng khi nào, mạch ảnh, kích thước, phong cách, dạng bài đi kèm, bố cục, câu lệnh nền và lưu ý. Cùng khuôn với [copy.md](https://github.com/viethahong/workflow-content/blob/main/templates/copy.md) (B01–B12) và [video.md](https://github.com/viethahong/workflow-content/blob/main/templates/video.md) (V01–V10). Bảng ghép B ↔ T ↔ V nằm ở [combos.md](combos.md).

**Nguồn gộp:** danh mục 12 format của kit "Nhân viên design" v2.0 (`Template_Catalog.md`, `formats-production.md`), bảng "Ảnh theo dạng bài" và câu lệnh ảnh của bộ mẫu bài trên Drive. Đã sửa 3 chỗ so với Drive:

1. **Màu:** bộ Drive dùng kem `#FAF3EE`, đỏ rượu `#4A2535`, hồng đất `#C87D6B`, chữ serif. Brand guideline là cam `#F36E26`, navy `#192A56`, kem `#FFF6EE`, font Be Vietnam Pro. Theo thứ tự nguồn trong [rules.md](rules.md), **brand guideline thắng**. Đỏ rượu và hồng đất chỉ dùng làm màu phụ cho bối cảnh (vải, ruy băng, đạo cụ).
2. **Chữ trong câu lệnh:** câu lệnh Drive bắt AI vẽ luôn tiêu đề và chữ "Teemoon". Câu lệnh ở đây chỉ tạo **nền và bối cảnh**; chữ, logo, ảnh bao bì gốc ghép sau.
3. **Kích thước:** bộ Drive để 1:1, concept T09–T12 có tỷ lệ lạ (1080×1728, 1080×2160…). Khi làm thật chỉ dùng 3 cỡ chuẩn dưới đây.

## Quy tắc chung cho mọi template

- **AI chỉ tạo nền.** Bao bì, logo, chữ tiếng Việt lấy từ tài sản gốc ([brand/](https://github.com/viethahong/workflow-content/blob/main/brand/README.md)) và ghép bằng lớp thật. Không cho AI vẽ lại bao bì "cho giống".
- **3 cỡ chuẩn:** feed 1080×1350 (4:5) · story/TikTok 1080×1920 (9:16) · vuông 1080×1080 (Shopee, feed). Cả carousel cùng một tỷ lệ.
- **Vùng an toàn 1080×1920:** chừa 250px phía trên, 340px phía dưới.
- **Logo theo nền:** nền sáng/kem → `logo-standard` · nền navy/tối → `logo-navy` · nền màu sản phẩm (cam, đỏ, hồng) → `logo-white`. Không dùng logo màu chuẩn trên nền cam hoặc đỏ.
- **Màu:** 1–2 màu chủ đạo + 1–2 màu phụ mỗi ảnh. Màu chiến dịch không thay màu logo.
- **P01–P05:** có câu "Dán lên lớp áo, không dán trực tiếp lên da"; không bao giờ có miếng dán trên da trần.
- **Giá hoặc ưu đãi chưa duyệt:** ghi "GIẢ ĐỊNH – CHỜ DUYỆT" ngay trên ảnh.

**Đuôi chung, gắn vào cuối mọi câu lệnh nền** (tiếng Anh vì mô hình ảnh hiểu tốt hơn; đổi tỷ lệ theo template):
```
Leave clean empty space for text. No text, no letters, no logo, no product packaging, no brand names in the image. Do not show heat patches on bare skin. Warm, soft natural light. Palette: cream #FFF6EE background, accents of orange #F36E26 and navy #192A56. [Vertical 4:5 (1080x1350) | Vertical 9:16 (1080x1920) | Square 1:1 (1080x1080)].
```

## Bảng chọn nhanh

| Mã | Tên | Dùng khi | Kích thước | Dạng bài đi kèm | Số slide gợi ý |
|---|---|---|---|---|---|
| T01 | Product Hero | Giới thiệu một sản phẩm, có giá | 1080×1350 | B05 | 1 hoặc 4 |
| T02 | Lifestyle | Cảm xúc, khoảnh khắc đời thường | 1080×1350 | B04, B07 | 1 hoặc 4 |
| T03 | Education | Giải thích, giáo dục | 1080×1920 | B05, B10 | 5 |
| T04 | How-to | Hướng dẫn dùng | 1080×1080 | B03 | 4 |
| T05 | Self-care Checklist | Checklist để lưu lại | 1080×1920 | B06 | 4 |
| T06 | Gifting | Quà tặng, hộp quà P16 | 1080×1350 | B08 | 4 |
| T07 | Community | Hỏi đáp, minigame, tương tác | 1080×1350 | B01, B02, B10 | 1 |
| T08 | Shopping | Combo, giá | 1080×1080 | B09 | 1 hoặc 4 |
| T09 | Quiet Ritual | Lời nhắn dịu, editorial | 1080×1350 | B04 | 3 |
| T10 | New Year Pop | Key visual chiến dịch năm mới | 1080×1350 hoặc 1080×1920 | B06, B09 | 3 |
| T11 | Midnight Celebration | Quà đầu năm sang trọng | 1080×1350 | B08 | 3 |
| T12 | Cozy Diary | Checklist, lời hẹn kiểu nhật ký | 1080×1920 | B06 | 3 |

T01–T08 là bộ format chính. T09–T12 là bốn hướng phong cách bổ sung, không bắt buộc số ảnh hay SKU cố định. Được tự sáng tạo hướng khác khi brief cần, nhưng không sao chép thiết kế đối thủ và không chỉ đổi màu một bố cục có sẵn.

---

## T01 · Product Hero

**Dùng khi:** giới thiệu một sản phẩm, có giá (đã duyệt).
**Mạch ảnh:** Hook cảm xúc → sản phẩm → điều hữu ích → giá/CTA.
**Kích thước:** 1080×1350.
**Phong cách:** đỏ cherry, vàng, kem; sản phẩm là trọng tâm, "trăng ấm" (hình tròn lớn) sau sản phẩm.
**Dạng bài đi kèm:** B05 Thành phần và cách hoạt động.
**Bố cục:** ảnh bao bì gốc ở giữa hoặc lệch phải, cạnh nguyên liệu (gừng, ngải cứu). Tiêu đề góc trên trái. Giá trong nhãn tròn.
**Câu lệnh nền:**
```
45-degree close-up on pale travertine stone, fresh ginger root slices, dried mugwort leaves, soft studio light, empty area in the middle for a product photo.
```
**Lưu ý:** chỉ đưa số liệu có trong bảng sản phẩm; giá chưa duyệt ghi "giá tham khảo".

---

## T02 · Lifestyle

**Dùng khi:** cảm xúc, khoảnh khắc đời thường, review.
**Mạch ảnh:** Khoảnh khắc thực → thói quen chăm mình → sản phẩm → gợi ý combo.
**Kích thước:** 1080×1350.
**Phong cách:** ảnh đời thường ấm, ánh sáng cửa sổ; hợp mặt nạ mắt và đồ chăm sóc tại nhà.
**Dạng bài đi kèm:** B04 Lời nhắn đồng cảm, B07 Review thật.
**Bố cục:** B04 — ảnh bối cảnh ấm, mờ nhẹ, câu trích 2 dòng ở 1/3 trên, không giá. B07 — trái 55% ảnh sản phẩm, phải 45% thẻ trích dẫn có dấu ngoặc kép cam.
**Câu lệnh nền:**
```
B04: Soft-focus cozy room at dusk, warm lamp, blanket on a sofa, a mug on a side table, rain on the window, calm and quiet mood, empty upper third.
B07: Cream ceramic tray on a light wooden table, soft window light, small towel and plant leaf, empty right side for a quote card.
```
**Lưu ý:** review phải là đánh giá thật đã ẩn tên. Nhân vật AI không được trình bày như khách hàng thật.

---

## T03 · Education

**Dùng khi:** giải thích, giáo dục, đúng hay sai.
**Mạch ảnh:** Câu hỏi rõ → tình huống → lời khuyên chăm sóc → sản phẩm → CTA.
**Kích thước:** 1080×1920 (TikTok Photo, Story).
**Phong cách:** nền kem, icon nét mảnh đồng độ dày, đầu bo tròn.
**Dạng bài đi kèm:** B05, B10 Đúng hay sai.
**Bố cục:** mỗi slide một ý, chữ lớn ở nửa trên; sản phẩm nhỏ ở slide 4. B10 — thẻ câu hỏi ở giữa trên, 2 nút ĐÚNG / SAI, sản phẩm nhỏ góc dưới.
**Câu lệnh nền:**
```
Minimal flat background in warm cream with very soft paper texture and a small plant in the lower corner, lots of empty space.
```
**Lưu ý:** đáp án đúng/sai theo hướng dẫn trên bao bì, không theo nguồn web.

---

## T04 · How-to

**Dùng khi:** hướng dẫn dùng an toàn.
**Mạch ảnh:** Mở đầu → từng bước (mỗi bước một hình khác nhau) → lưu ý an toàn.
**Kích thước:** 1080×1080 (hoặc carousel 1080×1350).
**Phong cách:** bố cục hướng dẫn, chữ to, số bước rõ.
**Dạng bài đi kèm:** B03 Hướng dẫn dùng an toàn.
**Bố cục:** ảnh tay dán lên lớp áo hoặc 3 ô bước. Dải kem phía dưới có câu "Dán lên lớp áo, không dán trực tiếp lên da".
**Câu lệnh nền:**
```
Eye-level close-up of a young Vietnamese woman's hands near the hem of a light cotton T-shirt by a sunlit window, wearing a beige knit cardigan, cozy winter morning. Hands do not touch bare skin.
```
**Lưu ý:** cảnh dán thật nên chụp thật bằng sản phẩm thật; nền AI chỉ dùng cho slide mở và slide lưu ý.

---

## T05 · Self-care Checklist

**Dùng khi:** checklist để người xem lưu lại, bán chéo 3–4 SKU.
**Mạch ảnh:** Cover → chăm cơ thể → thư giãn → gợi ý lưu lại.
**Kích thước:** 1080×1920 (hoặc carousel 1080×1350).
**Phong cách:** checklist, typography 2027.
**Dạng bài đi kèm:** B06 Checklist tự chăm sóc.
**Bố cục:** ảnh bìa xếp 3–4 sản phẩm thẳng hàng trên nền kem; mỗi slide sau 1 mục ✓.
**Câu lệnh nền:**
```
Overhead knolling layout on a warm cream surface with a white cotton towel and small sprigs, four empty evenly spaced spots for products, bright daylight.
```
**Lưu ý:** mỗi sản phẩm trong ảnh bìa phải là ảnh bao bì gốc đúng SKU.

---

## T06 · Gifting

**Dùng khi:** bán Hộp quà Yêu Thương (P16) hoặc quà tặng.
**Mạch ảnh:** Hook tặng quà → hộp thật → thành phần chính xác → giá/CTA.
**Kích thước:** 1080×1350.
**Phong cách:** ribbon, hộp quà thật, navy + cam.
**Dạng bài đi kèm:** B08 Quà tặng.
**Bố cục:** hộp quà thật mở nắp, ruy băng, thiệp. Đúng một cấu hình hộp.
**Câu lệnh nền:**
```
Low-angle tabletop scene on an oak desk under warm golden lamp light, an open empty cream gift box with tissue paper, a satin ribbon in deep red, a blank handwritten-style card, festive but calm.
```
**Lưu ý:** hộp quà có 2 cấu hình; nói và chụp đúng cấu hình ghi trong phiếu. Không bịa món bên trong.

---

## T07 · Community

**Dùng khi:** hỏi đáp, minigame, chọn A hay B, đúng hay sai.
**Mạch ảnh:** Câu hỏi → gợi ý → chọn mục tiêu → mời bình luận.
**Kích thước:** 1080×1350 (B02 dùng 1080×1080).
**Phong cách:** lifestyle, lời hẹn đầu năm, câu hỏi lớn.
**Dạng bài đi kèm:** B01 Minigame, B02 Chọn A hay B, B10.
**Bố cục:** B01 — flat-lay sản phẩm và đạo cụ ấm, tiêu đề 1/3 trên, không nhồi thể lệ lên ảnh. B02 — chia đôi 2 cột, mỗi cột 1 sản phẩm, nhãn tròn A và B màu cam, câu hỏi ở trên.
**Câu lệnh nền:**
```
B01: Overhead flat-lay on warm cream linen, a cup of steaming ginger tea, a folded knit scarf, dried chamomile, empty space in the center for a product photo and upper third for a headline.
B02: Split composition, left half soft cream, right half pale peach, minimal desk props on each side (eye pillow on the left, knit scarf on the right), empty center line.
```
**Lưu ý:** minigame có quà là khuyến mại, phiếu phải ghi trạng thái duyệt khuyến mại.

---

## T08 · Shopping

**Dùng khi:** bán combo, nêu giá.
**Mạch ảnh:** Combo → từng SKU và tổng giá → ưu đãi (đã duyệt hoặc giả định) → CTA.
**Kích thước:** 1080×1080.
**Phong cách:** giá và sản phẩm rõ, mảng đỏ/cam (dùng `logo-white`).
**Dạng bài đi kèm:** B09 Combo tiết kiệm.
**Bố cục:** 2 túi đứng cạnh nhau trên bục, nhãn "COMBO" và giá rõ.
**Câu lệnh nền:**
```
Clean studio scene, pale stone pedestal against a warm cream wall with soft leaf shadows, empty pedestal top for two product pouches.
```
**Lưu ý:** đối chiếu thành phần, số lượng, giá gốc và phép tính. Giá combo, freeship phải đúng ngày đăng.

---

## T09 · Quiet Ritual

**Dùng khi:** lời nhắn dịu, hình ảnh editorial, sản phẩm chăm mắt.
**Mạch ảnh:** Hook → khoảnh khắc chăm mình → sản phẩm.
**Kích thước:** 1080×1350 (concept gốc 1080×1728, không dùng khi đăng).
**Phong cách:** kem + sage + navy, ánh sáng tự nhiên, serif editorial kết hợp Be Vietnam Pro, travertine và linen; hero mặt nạ mắt.
**Dạng bài đi kèm:** B04 Lời nhắn đồng cảm.
**Bố cục:** ảnh tĩnh nhiều khoảng thở, câu trích ngắn ở 1/3 trên, sản phẩm nhỏ góc dưới.
**Câu lệnh nền:**
```
Still-life on pale travertine and soft linen, sage green and cream tones, morning window light, a ceramic cup and a folded towel, editorial calm mood, empty upper third and lower right corner.
```
**Lưu ý:** font serif chỉ làm điểm nhấn, không thay font chính.

---

## T10 · New Year Pop

**Dùng khi:** key visual chiến dịch năm mới, bộ 3 chăm sóc.
**Mạch ảnh:** Hook typography → sản phẩm → combo.
**Kích thước:** 1080×1350 cho feed, 1080×1920 cho story (concept gốc 1080×2160, không dùng khi đăng).
**Phong cách:** cam, navy, raspberry, sage tương phản; Be Vietnam Pro ExtraBold cỡ lớn, mảng màu động, bao bì thật cắt ghép.
**Dạng bài đi kèm:** B06, B09.
**Bố cục:** chữ lớn chiếm nửa trên, mảng màu khối, sản phẩm thật cắt nền đặt chéo.
**Câu lệnh nền:**
```
Bold color-block background with large flat shapes in orange, navy, raspberry and sage, playful New Year energy, subtle confetti, empty upper half for big typography and empty center for product cut-outs.
```
**Lưu ý:** Tết Dương lịch không dùng mai, đào, lì xì, câu đối.

---

## T11 · Midnight Celebration

**Dùng khi:** quà đầu năm sang trọng.
**Mạch ảnh:** Quà → mở hộp → giá tham khảo.
**Kích thước:** 1080×1350 (concept gốc 1080×1728, không dùng khi đăng).
**Phong cách:** navy, cherry, champagne; serif sang trọng kết hợp sans; nhung, ribbon, bục ánh kim. Nền navy dùng `logo-navy`.
**Dạng bài đi kèm:** B08 Quà tặng.
**Bố cục:** hộp quà thật trên bục ánh kim, nền tối, ánh sáng điểm.
**Câu lệnh nền:**
```
Dark navy velvet backdrop with a champagne-gold pedestal, cherry red satin ribbon draped beside it, soft spotlight from above, elegant midnight celebration mood, empty pedestal top for a real gift box.
```
**Lưu ý:** đuôi chung đổi palette thành navy #192A56, champagne, cherry. Vẫn giữ "no text, no logo, no packaging".

---

## T12 · Cozy Diary

**Dùng khi:** checklist, lời hẹn kiểu nhật ký.
**Mạch ảnh:** Lời hẹn → checklist → sản phẩm.
**Kích thước:** 1080×1920 (concept gốc 1080×2112, không dùng khi đăng).
**Phong cách:** kem, hồng pastel, sage, cam; Be Vietnam Pro bo tròn, chữ viết tay làm điểm nhấn; giấy texture, ảnh Polaroid.
**Dạng bài đi kèm:** B06 Checklist tự chăm sóc.
**Bố cục:** collage giấy, khung Polaroid trống để đặt ảnh sản phẩm gốc, ô checklist vẽ tay.
**Câu lệnh nền:**
```
Cozy diary collage on textured cream paper, washi tape, pastel pink and sage paper scraps, two empty polaroid frames, hand-drawn empty checkbox lines, soft daylight, lots of empty space.
```
**Lưu ý:** chữ viết tay chỉ cho lời chúc ngắn; nội dung checklist dùng lớp chữ thật.

---

## Bố cục và câu lệnh nền theo dạng bài B01–B10

Khi phiếu chỉ ghi dạng bài (B…) mà chưa ghi T…, tra bảng này. Câu lệnh nền chi tiết nằm trong mục T tương ứng ở trên.

| Dạng bài | Template ảnh | Kích thước | Bố cục |
|---|---|---|---|
| B01 Minigame | T07 | 1080×1350 | Flat-lay sản phẩm và đạo cụ ấm. Tiêu đề 1/3 trên. Không nhồi thể lệ lên ảnh |
| B02 Chọn A hay B | T07 | 1080×1080 | Chia đôi 2 cột, nhãn tròn A/B màu cam. Câu hỏi ở trên |
| B03 Hướng dẫn | T04 | 1080×1350 hoặc carousel | Tay dán lên lớp áo hoặc 3 ô bước. Dải kem dưới có câu "Dán lên lớp áo" |
| B04 Lời nhắn | T09, T02 | 1080×1350 | Bối cảnh ấm, mờ nhẹ; câu trích 2 dòng ở 1/3 trên. Không giá |
| B05 Thành phần | T01, T03 | 1080×1350 | Bao bì gốc cạnh nguyên liệu. Tiêu đề góc trên trái. Giá trong nhãn tròn |
| B06 Checklist | T05, T12 | Carousel 1080×1350 | Bìa xếp 3–4 sản phẩm thẳng hàng; mỗi slide sau 1 mục ✓ |
| B07 Review | T02 | 1080×1350 | Trái 55% ảnh sản phẩm, phải 45% thẻ trích dẫn |
| B08 Quà tặng | T06, T11 | 1080×1350 | Hộp quà thật mở nắp, ruy băng, thiệp. Đúng một cấu hình hộp |
| B09 Combo | T08 | 1080×1080 | 2 túi đứng cạnh nhau trên bục, nhãn "COMBO" và giá |
| B10 Đúng hay sai | T03, T07 | 1080×1080 | Thẻ câu hỏi giữa trên, 2 nút ĐÚNG / SAI, sản phẩm nhỏ góc dưới |

B11 (caption video) và B12 (mô tả Shopee) không có ảnh riêng.

Không dán nguyên văn câu lệnh ảnh trong file Drive "02_Prompt_Tao_Anh_Hang_Loat": các câu đó bắt AI vẽ tiêu đề và chữ "Teemoon".

## Thư viện ảnh mẫu

45 ảnh mẫu T01–T12 trên Drive đều là bản nháp hoặc concept, chưa ảnh nào READY. Xem [image-samples.md](https://github.com/viethahong/workflow-content/blob/main/templates/image-samples.md) trước khi mở.
