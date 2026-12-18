# Ảnh theo dạng bài B01–B10

Dùng ở bước 6. Phiếu ghi dạng bài (B…) ở phần A; người làm ảnh tra bảng này để chọn format trong kit (T01–T12), bố cục và câu lệnh nền.

Bảng lấy ý từ cột "Hướng dẫn thiết kế ảnh" và "Prompt AI tạo ảnh" của bộ mẫu bài trên Drive, sửa 3 chỗ:

1. **Màu:** bộ Drive dùng kem `#FAF3EE`, đỏ rượu `#4A2535`, hồng đất `#C87D6B`, chữ serif. Brand guideline là cam `#F36E26`, navy `#192A56`, kem `#FFF6EE`, font Be Vietnam Pro. Theo thứ tự nguồn trong QUY_TAC_CHUNG, **brand guideline thắng**. Đỏ rượu và hồng đất chỉ dùng làm màu phụ cho bối cảnh (vải, ruy băng, đạo cụ), không dùng cho chữ chính và logo.
2. **Chữ trong câu lệnh:** câu lệnh Drive bắt AI vẽ luôn tiêu đề và chữ "Teemoon". Kit design cấm AI vẽ chữ, logo, bao bì. Câu lệnh mới chỉ tạo **nền và bối cảnh**; chữ, logo và ảnh bao bì gốc ghép sau.
3. **Kích thước:** bộ Drive để 1:1. Quy trình ưu tiên 1080×1350 cho feed Facebook; 1080×1080 khi cần vuông; 1080×1920 cho story.

## Bảng tra

| Dạng bài | Format kit | Kích thước | Bố cục |
|---|---|---|---|
| B01 Minigame | T07 Community | 1080×1350 | Flat-lay sản phẩm và đạo cụ ấm (trà gừng, khăn len). Tiêu đề 1/3 trên. Không nhồi thể lệ lên ảnh |
| B02 Chọn A hay B | T07 Community | 1080×1080 | Chia đôi 2 cột, mỗi cột 1 sản phẩm, nhãn tròn A và B màu cam. Câu hỏi ở trên |
| B03 Hướng dẫn | T04 How-to | 1080×1350 hoặc carousel | Ảnh tay dán lên lớp áo hoặc 3 ô bước. Dải kem dưới có câu "Dán lên lớp áo" |
| B04 Lời nhắn | T09 Quiet Ritual, T02 | 1080×1350 | Ảnh bối cảnh ấm, mờ nhẹ; câu trích 2 dòng ở 1/3 trên. Không giá |
| B05 Thành phần | T01 Product Hero, T03 | 1080×1350 | Ảnh bao bì gốc cạnh nguyên liệu (gừng, ngải cứu). Tiêu đề góc trên trái. Giá trong nhãn tròn |
| B06 Checklist | T05 Checklist, T12 | Carousel 1080×1350 | Ảnh bìa xếp 3–4 sản phẩm thẳng hàng trên nền kem; mỗi slide sau 1 mục ✓ |
| B07 Review | T02 Lifestyle | 1080×1350 | Trái 55% ảnh sản phẩm, phải 45% thẻ trích dẫn có dấu ngoặc kép cam |
| B08 Quà tặng | T06 Gifting, T11 | 1080×1350 | Hộp quà thật mở nắp, ruy băng, thiệp. Đúng một cấu hình hộp |
| B09 Combo | T08 Shopping | 1080×1080 | 2 túi đứng cạnh nhau trên bục, nhãn "COMBO" và giá rõ |
| B10 Đúng hay sai | T03, T07 | 1080×1080 | Thẻ câu hỏi ở giữa trên, 2 nút ĐÚNG / SAI, sản phẩm nhỏ góc dưới |

## Câu lệnh nền (dán vào ChatGPT Astra 6.3)

Viết bằng tiếng Anh vì mô hình ảnh hiểu tốt hơn. Thay phần trong `[ ]`. Câu cuối luôn giữ nguyên.

**Đuôi chung cho mọi câu lệnh:**
```
Leave clean empty space for text. No text, no letters, no logo, no product packaging, no brand names in the image. Warm, soft natural light. Palette: cream #FFF6EE background, accents of orange #F36E26 and navy #192A56. Vertical 4:5 (1080x1350).
```

| Dạng bài | Câu lệnh nền |
|---|---|
| B01 | `Overhead flat-lay on warm cream linen, a cup of steaming ginger tea, a folded knit scarf, dried chamomile, empty space in the center for a product photo and upper third for a headline.` |
| B02 | `Split composition, left half soft cream, right half pale peach, minimal desk props on each side (eye pillow on the left, knit scarf on the right), empty center line.` |
| B03 | `Eye-level close-up of a young Vietnamese woman's hands near the hem of a light cotton T-shirt by a sunlit window, wearing a beige knit cardigan, cozy winter morning. Hands do not touch bare skin.` |
| B04 | `Soft-focus cozy room at dusk, warm lamp, blanket on a sofa, a mug on a side table, rain on the window, calm and quiet mood, empty upper third.` |
| B05 | `45-degree close-up on pale travertine stone, fresh ginger root slices, dried mugwort leaves, soft studio light, empty area in the middle for a product photo.` |
| B06 | `Overhead knolling layout on a warm cream surface with a white cotton towel and small sprigs, four empty evenly spaced spots for products, bright daylight.` |
| B07 | `Cream ceramic tray on a light wooden table, soft window light, small towel and plant leaf, empty right side for a quote card.` |
| B08 | `Low-angle tabletop scene on an oak desk under warm golden lamp light, an open empty cream gift box with tissue paper, a satin ribbon in deep red, a blank handwritten-style card, festive but calm.` |
| B09 | `Clean studio scene, pale stone pedestal against a warm cream wall with soft leaf shadows, empty pedestal top for two product pouches.` |
| B10 | `Minimal flat background in warm cream with very soft paper texture and a small plant in the lower corner, lots of empty space.` |

Sau khi có nền: ghép ảnh bao bì gốc theo `Asset_Index.csv`, đặt chữ phần B và logo theo [kit](kit_design_v2.0/INSTRUCTION.md) và [BO_SUNG_INSTRUCTION.md](BO_SUNG_INSTRUCTION.md). Ghi câu lệnh đã dùng vào phần C của phiếu.
