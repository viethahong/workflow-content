<!-- Tự sinh bởi scripts/build.py từ docs/rules.md. Không sửa file này; sửa file gốc rồi chạy lại script. -->

# Quy tắc chung

Áp dụng cho mọi vai trò và mọi công cụ AI. Tải file này vào kho tài liệu của cả 6 Project AI.

## 1. Thứ tự nguồn khi thông tin mâu thuẫn

1. Phiếu ấn phẩm và brief đã duyệt: quyết định làm gì, cho kênh nào, bao nhiêu.
2. Bảng sản phẩm chuẩn (`10_DuLieuSach/Bang_San_Pham.xlsx`, bản sao trong repo là `brand/product-claims.xlsx`): quyết định giá, quy cách, thông số, cách dùng.
3. Ảnh bao bì gốc: quyết định sản phẩm trông như thế nào.
4. Brand guideline: quyết định màu, font, logo, giọng văn.
5. Bài tham khảo, đối thủ, website: chỉ để lấy ý tưởng, không lấy làm căn cứ.

Khi hai nguồn ghi khác nhau, dừng phần đó, ghi `[cần xác minh]` và hỏi trưởng nhóm. Không tự chọn.

## 2. Câu chữ

**Không dùng:** chữa, điều trị, hết đau, dứt điểm, 100%, an toàn tuyệt đối, hàng đầu, số 1, tốt nhất.

**Không đưa lên bài:** doanh số, lượt bán, doanh thu, số liệu đối thủ, KPI. Những số này chỉ dùng nội bộ.

**Không tự đặt:** giá, khuyến mại, quà tặng, combo, thời hạn ưu đãi, review, chứng nhận, công dụng. Thiếu thì ghi `[cần xác minh]`.

**Sản phẩm giữ nhiệt (P01–P05):** luôn có câu "Dán lên lớp áo, không dán trực tiếp lên da." Ảnh và video không bao giờ cho thấy miếng dán trên da trần.

**Giọng văn:** ấm áp như một người chị hỏi han, thực tế (nói rõ nhiệt độ, thời gian, cách dùng), kín đáo với chuyện tế nhị, tươi vui và gọn. Không hù dọa về cơn đau, không tạo áp lực ngoại hình.

**Tết Dương lịch:** không dùng hoa mai, hoa đào, bao lì xì, câu đối (hình ảnh của Tết Nguyên đán).

## 3. Link và kênh

- Link mua hàng chỉ về Shopee Mall teemoon.vn hoặc website teemoon.vn.
- Facebook đăng qua Meta Business Suite, TikTok qua TikTok Studio, Shopee qua Seller Centre.
- Ảnh do AI tạo mà trông như ảnh thật thì bật nhãn "nội dung AI" khi đăng.

## 4. Trạng thái ấn phẩm

Dùng đúng 4 trạng thái, ghi ở phiếu ấn phẩm và bảng theo dõi:

| Trạng thái | Nghĩa | Ai đổi |
|---|---|---|
| NHÁP | Đang làm, chưa nộp | Người làm |
| CHỜ DUYỆT | Đã tự kiểm, nộp cho người duyệt | Người làm |
| READY | Đạt 8 tiêu chí, người duyệt đã ký | Người duyệt |
| ĐÃ ĐĂNG | Đã lên kênh, có link | Người đăng |

Không ai tự ghi READY cho bài của chính mình. AI không bao giờ được ghi READY.

## 5. Thư mục Drive

| Thư mục | Chứa | Ai ghi vào |
|---|---|---|
| `10_DuLieuSach` | Bảng sản phẩm chuẩn, báo cáo đối chiếu | Dữ liệu |
| `20_ChienLuoc` | Research, chiến lược chốt, campaign brief, lịch đăng, phiếu ấn phẩm | Chiến lược |
| `30_BanNhap` | Bài, ảnh, video đang làm và chờ duyệt (chia thư mục con `bai`, `anh`, `video`) | Content |
| `40_DaDuyet` | Bản READY, dùng để đăng | Người duyệt |
| `Nhân viên design` | Kit design v2.0: brand, ảnh gốc, template ảnh, ảnh mẫu | Không ai ghi đè; chỉ trưởng nhóm cập nhật |

## 6. Đặt tên file

```
YYYYMMDD_Kenh_SKU_MaAnPham_v01
```

- `YYYYMMDD`: ngày đăng dự kiến.
- `Kenh`: FB, IG, TT (TikTok), SP (Shopee), WEB.
- `SKU`: mã sản phẩm P01–P16, nhiều sản phẩm thì ghi `MIX`.
- `MaAnPham`: mã trong lịch đăng, ví dụ `TET27-08`.
- Ảnh thêm kích thước trước số phiên bản; carousel thêm số thứ tự slide.

Ví dụ:

- `20261228_TT_P01_TET27-08_v02.mp4`: video TikTok, bản thứ hai.
- `20261226_FB_P01_TET27-03_1080x1350_01_v01.png`: slide 1 của carousel Facebook.
- `20261226_FB_P01_TET27-03_v01.docx`: bài viết đi kèm.

Bộ quy tắc này thay cho cách đặt tên `TM_TT_P01_261228_v2` dùng trong bản Excel và Docs trước đó, và thay cho cách đặt tên trong INSTRUCTION của kit design v2.0 cũ.

## 7. Dữ liệu cá nhân

Không dán tên, số điện thoại, ảnh đại diện của khách vào AI. Bình luận và đánh giá phải xóa tên người viết trước khi dán.
