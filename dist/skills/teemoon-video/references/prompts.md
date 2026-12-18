<!-- Tự sinh bởi scripts/build.py từ workflow/05-video/prompts.md. Không sửa file này; sửa file gốc rồi chạy lại script. -->

# Câu lệnh bước 7

Chạy trong Project "Teemoon · Video".

## 7.1 Kịch bản đầy đủ

```
Đây là phần A của Phiếu ấn phẩm [mã]:
---
[dán phần A]
---
Template: [V01–V10], dài [...] giây. Lấy khung và ví dụ trong templates/video.md.

1. Viết 3 câu mở cho 3 giây đầu và chọn câu tốt nhất.
2. Viết kịch bản dạng bảng gồm: giây, cảnh quay, lời nói, chữ trên màn hình, âm thanh. Bám đúng khung.
3. Liệt kê các cảnh cần quay theo thứ tự quay thuận tiện, kèm đạo cụ, theo mẫu DANH_SACH_CANH.
4. Viết phụ đề có thời điểm.
5. Viết caption theo template B11 (nếu phần B chưa có caption).

Nếu là sản phẩm giữ nhiệt, phải có cảnh dán lên lớp áo. Không quay cảnh đau đớn.
```

## 7.2 Đổi câu mở

```
Câu mở hiện tại: "[...]". Viết thêm 5 câu mở khác theo 5 kiểu: câu hỏi, tình huống POV, con số từ bảng sản phẩm, lời khách hỏi thật, thao tác bất ngờ. Mỗi câu dưới 10 chữ.
```

## 7.3 Rút gọn

```
Kịch bản đang dài [x] giây, cần còn [y] giây. Bỏ hoặc gộp cảnh, giữ câu mở, cảnh dán lên lớp áo (nếu có) và lời kêu gọi.
```

## 7.4 Câu hỏi khách cho V10

```
Từ file đánh giá khách hàng trong Project, liệt kê 10 câu hỏi hoặc băn khoăn hay gặp nhất về [SKU], kèm số lần xuất hiện. Đánh dấu câu nào trả lời được bằng thông tin trong bảng sản phẩm, câu nào cần xác minh.
```

## 7.5 Sửa theo phản hồi

```
Phản hồi của người duyệt cho video [mã], vòng [1/2]:
---
[dán phần E]
---
Liệt kê việc cần làm: cảnh nào quay lại, chữ nào đổi, phụ đề nào sửa. Giữ nguyên phần không bị nêu.
```

## 7.6 Kịch bản theo mẫu V01–V10

```
Mẫu: [V01–V10] trong templates/video.md, dài [..] giây.
Sản phẩm: [SKU, tên, giá theo bảng sản phẩm]
Bối cảnh: [văn phòng / nhà / soạn đồ về quê ...]
Lưu ý an toàn: Dán lên lớp áo, không dán trực tiếp lên da. (P01–P05)
Thông tin được nói: [dán dòng SKU]

Viết bảng 5 cột: Giây | Hình ảnh | Lời nói | Chữ trên màn hình | Âm thanh, bám khung giây của mẫu. Câu mở 3 giây đầu dưới 10 chữ. Không có cảnh miếng dán trên da, kể cả cảnh minh họa cách sai (dùng thẻ chữ). Không nói số liệu ngoài phần "Thông tin được nói". Cuối kịch bản ghi cảnh nào cần quay thật, cảnh nào có thể dùng video AI.
```

## 7.7 Cảnh phụ bằng Veo hoặc Kling

Chỉ dùng cho cảnh phụ không có sản phẩm: cốc trà bốc khói, cửa sổ mưa, tay quấn khăn, bàn làm việc. Cảnh có bao bì, miếng dán, người dùng sản phẩm phải quay thật.

```
Vertical 9:16, [số] seconds, [mô tả cảnh: chủ thể, hành động, bối cảnh], warm soft natural light, cozy winter mood, cream and warm orange tones, slow gentle camera movement, shallow depth of field.
No text, no logo, no product packaging, no brand names, no patch on bare skin, no medical or painful expressions.
```

Câu lệnh mẫu theo mẫu video (đã bỏ phần sản phẩm trong file Drive "02_Prompt_AI_Video_Veo_Kling"):

| Mẫu | Cảnh phụ |
|---|---|
| V01 | `young Vietnamese woman in a beige sweater at a sunlit office desk holding a warm mug of tea, relaxed expression` |
| V02 | `overhead close-up of steaming ginger tea and dried chamomile on cream linen, slow motion steam` |
| V03 | `minimalist office desk at lunch break, sunlight through blinds, a chair slightly pushed back` |
| V05 | `cozy bedroom at night, warm lamp light, a cream ceramic tray and folded towel on the bed` |
| V07 | `overhead view of an empty blush-cream gift box with tissue paper and a deep red silk ribbon on an oak desk, golden light` |
| V08 | `green tea poured into a glass, cucumber slices on a cream marble counter, morning light` |
| V09 | `two young Vietnamese female coworkers chatting and laughing at a wooden desk, cozy sunlit office, no products visible` |
| V10 | `softly lit cozy room with plants, empty chair, warm daylight, ready for a talking-head shot` |

Video AI phải gắn nhãn nội dung AI khi đăng (tiêu chí 8).
