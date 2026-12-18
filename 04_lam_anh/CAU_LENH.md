# Câu lệnh bước 6 · ChatGPT Astra 6.3

Chạy trong Project "Teemoon Social Content + Design". Điền vào chỗ `[...]`.

## 6.1 Lập bố cục

```
Dùng $teemoon-social-design. Đây là Phiếu ấn phẩm [mã], đã có phần A và phần B:
---
[dán phần A và phần B]
---
Format: [T01–T12]. Kích thước: [1080x1350 / 1080x1920 / 1080x1080]. Số slide: [N].

Với từng slide, cho tôi:
1. Chữ đặt ở đâu (lấy nguyên văn phần B), cỡ chữ tương đối, thứ tự đọc.
2. Sản phẩm đặt ở đâu, dùng ảnh gốc nào trong Asset_Index.csv (ghi đường dẫn).
3. Nền và bối cảnh: màu (mã HEX), ánh sáng, đạo cụ.
4. Logo bản nào (standard / navy / white), đặt góc nào, vì sao hợp với nền.
5. Vùng cần chừa trống.

Nếu chữ ở phần B quá dài cho bố cục, đề xuất bản rút gọn và ghi "chờ người viết đồng ý". Chưa tạo ảnh.
```

## 6.2 Tạo nền

Câu lệnh tạo ảnh viết bằng tiếng Anh để kết quả sát hơn.

```
[Upload ảnh sản phẩm gốc để làm tham chiếu kích thước và ánh sáng]

Create a [1080x1350] background image for a Teemoon social post, format [T0x].
Scene: [bối cảnh từ bố cục 6.1].
Colours: [mã HEX].
Lighting: [ánh sáng].
Leave empty space for: product at [vị trí], headline at [vị trí], logo at [vị trí].
Do not draw any product, packaging, logo, text, numbers or watermark. Do not show heat patches on bare skin.
Style: warm, caring, everyday self-care, at most three small sparkles.
```

## 6.3 Sửa một điểm

```
Keep everything exactly the same, only change: [một điểm cần sửa].
```

## 6.4 Ghép thành ảnh hoàn chỉnh

Dùng khi ghép trong ChatGPT thay vì Canva, Figma.

```
Ghép slide [số] theo bố cục đã chốt:
- Nền: ảnh vừa tạo.
- Sản phẩm: ảnh gốc [đường dẫn], giữ nguyên bao bì, màu, chữ, tỷ lệ. Không vẽ lại.
- Logo: file [logo_standard / logo_navy / logo_white].png, không đổi màu, không kéo giãn.
- Chữ (lớp chữ thật, font Be Vietnam Pro, đúng dấu tiếng Việt):
  Headline: "[nguyên văn]"
  Subline: "[nguyên văn]"
  CTA: "[nguyên văn]"
Xuất PNG [kích thước]. Sau khi xuất, tự kiểm theo checklist trong AGENTS.md và liệt kê chỗ nào chưa đạt.
```

## 6.5 Sửa theo phản hồi người duyệt

```
Đây là phản hồi của người duyệt cho ấn phẩm [mã], vòng [1/2]:
---
[dán phần E]
---
Chỉ sửa đúng các dòng trong phản hồi, giữ nguyên mọi thứ khác. Xuất lại với số phiên bản tăng lên. Liệt kê từng dòng đã sửa.
```

## 6.6 Điền phần C của phiếu

```
Điền phần C của Phiếu ấn phẩm [mã] cho bộ ảnh vừa xuất: format, kích thước, bố cục từng slide, ảnh gốc đã dùng, logo dùng và lý do, câu lệnh nền, alt text cho từng ảnh (dưới 125 ký tự, mô tả đúng những gì có trong ảnh), tên file. Trạng thái: CHỜ DUYỆT.
```
