<!-- Tự sinh bởi scripts/build.py từ workflow/03-copy/prompts.md. Không sửa file này; sửa file gốc rồi chạy lại script. -->

# Câu lệnh bước 5

Chạy trong Project "Teemoon · Viết bài".

## 5.1 Viết 3 bản

```
Đây là phần A của Phiếu ấn phẩm [mã]:
---
[dán phần A]
---
Template: [B01–B12], lấy khung, độ dài và bài mẫu trong templates/copy.md.

Viết 3 bản khác nhau theo đúng khung và độ dài. Ba bản khác nhau ở câu mở và góc nhìn. Chỉ dùng giá và thông số có trong bảng sản phẩm. Dưới mỗi bản, ghi nguồn của từng con số. Cuối cùng cho biết nên dùng bản nào, vì sao, trong 1 câu.
```

## 5.2 Viết chữ trên ảnh

```
Tôi chọn bản [số], đã sửa thành:
---
[dán bài đã sửa]
---
Ấn phẩm có ảnh, format [T01–T12], [N] slide.
Viết chữ trên ảnh:
- Headline dưới 8 chữ
- Subline dưới 12 chữ
- CTA dưới 6 chữ
- Nếu carousel: chữ từng slide, mỗi slide 1 câu
Chữ trên ảnh phải khớp ý với caption, không thêm thông tin mới. Trình bày theo phần B của Phiếu ấn phẩm.
```

## 5.3 Tự kiểm

```
Kiểm bài và chữ trên ảnh vừa chốt theo docs/rules.md và 8 tiêu chí. Lập bảng: tiêu chí, đạt/không đạt, chỗ sai, cách sửa. Đối chiếu từng giá và thông số với bảng sản phẩm.
```

## 5.4 Sửa theo phản hồi

```
Phản hồi của người duyệt cho ấn phẩm [mã], vòng [1/2]:
---
[dán phần E]
---
Bài hiện tại:
---
[dán]
---
Sửa đúng các dòng trong phản hồi, giữ nguyên phần còn lại. Đánh dấu chỗ đã sửa. Nếu chữ trên ảnh thay đổi, ghi rõ dòng nào để báo người làm ảnh.
```

## 5.5 Mô tả Shopee, website (B12)

```
Viết mô tả sản phẩm [SKU] theo template B12. Dùng bảng sản phẩm cho quy cách, cách dùng, lưu ý. Phần "3 câu hỏi thường gặp" lấy từ đánh giá khách hàng trong Project: chọn 3 câu hỏi xuất hiện nhiều nhất, trả lời bằng thông tin có trong bảng sản phẩm. Tiêu đề dưới 120 ký tự.
```

## 5.6 Viết theo dạng bài B01–B10

Dùng khi phần A ghi một dạng bài cụ thể. Thay phần trong `[ ]` bằng dữ liệu thật từ bảng sản phẩm.

```
Dạng bài: [B01–B10], lấy khung, độ dài và bài mẫu trong templates/copy.md.
Sản phẩm: [SKU, tên] · Giá: [giá theo bảng sản phẩm]
Thông số được dùng: [dán dòng SKU từ bảng sản phẩm]
Thông điệp: [1 câu] · Lời kêu gọi: [...] · Link: [Shopee Mall hoặc teemoon.vn]
Nếu có quà hoặc ưu đãi: [nội dung], trạng thái duyệt: [đã duyệt / chờ duyệt]

Viết 2 bản theo đúng khung. Không thêm số liệu, chính sách hay review không có ở trên. Không dùng từ cấm trong QUY_TAC_CHUNG. Sản phẩm P01–P05 phải có câu "Dán lên lớp áo, không dán trực tiếp lên da." Thông tin còn chờ duyệt thì gắn [CHỜ DUYỆT]. Dưới mỗi bản ghi nguồn của từng con số.
```

Bổ sung theo dạng bài:

| Dạng | Thêm vào câu lệnh |
|---|---|
| B01, B02 | `Có thể lệ 3 bước, số giải, ngày công bố, cách chọn người thắng. Ghi "chờ duyệt khuyến mại" nếu chưa duyệt.` |
| B03, B10 | `Các bước và đáp án chỉ lấy từ hướng dẫn trên bao bì: [dán].` |
| B04 | `Không giá, không lời kêu gọi mua. Nhắc sản phẩm tối đa 1 câu.` |
| B07 | `Review thật đã ẩn tên: "[dán]". Giữ nguyên ý, chỉ cắt cho gọn.` |
| B08 | `Cấu hình hộp quà đang bán: [dán].` |
| B09 | `Giá combo [..], giá lẻ [..]. Tự tính lại số tiền tiết kiệm và ghi phép tính dưới bài.` |

## 5.7 Viết hàng loạt từ lịch đăng

```
Đây là [N] dòng trong lich-dang.csv:
---
[dán các dòng]
---
Với mỗi dòng, viết 1 bản theo dạng bài trong cột template. Trình bày lần lượt theo mã ấn phẩm, mỗi bài theo phần B của Phiếu ấn phẩm. Cuối cùng lập bảng: mã | dạng bài | số chữ | số liệu đã dùng và nguồn | chỗ gắn [CHỜ DUYỆT].
```
