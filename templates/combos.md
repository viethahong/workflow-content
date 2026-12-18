# Ghép template: bài B ↔ ảnh T ↔ video V

Trưởng nhóm dùng bảng này ở bước 4 khi ghi mã template vào phần A của phiếu ấn phẩm. Một ấn phẩm luôn có **một mã B** (chữ). Ấn phẩm có ảnh thêm **một mã T**, ấn phẩm video thêm **một mã V** và dùng B11 cho caption.

Cách ghi trong phiếu và lịch đăng: `B04 + T09`, `B11 + V01`.

## Bài có ảnh

| Template bài | Template ảnh nên dùng | Thay thế | Kích thước |
|---|---|---|---|
| B01 Minigame điền từ | T07 | — | 1080×1350 |
| B02 Chọn A hay B | T07 | — | 1080×1080 |
| B03 Hướng dẫn dùng an toàn | T04 | — | 1080×1080 hoặc carousel 1080×1350 |
| B04 Lời nhắn đồng cảm | T09 | T02 | 1080×1350 |
| B05 Thành phần và cách hoạt động | T01 | T03 | 1080×1350 |
| B06 Checklist tự chăm sóc | T05 | T12, T10 | Carousel 1080×1350 hoặc 1080×1920 |
| B07 Review thật và chính sách | T02 | — | 1080×1350 |
| B08 Quà tặng | T06 | T11 | 1080×1350 |
| B09 Combo tiết kiệm | T08 | T10 | 1080×1080 |
| B10 Đúng hay sai | T03 | T07 | 1080×1080 |
| B12 Mô tả Shopee, website | ảnh sản phẩm gốc | T01, T08 | 1080×1080 |

## Video

Mọi video V01–V10 dùng template bài **B11** cho caption. Ba video lấy ý từ template bài khác: V04 lấy đáp án theo B03, V07 theo B08, V09 theo B09. Sản phẩm hợp với từng video: bảng chọn nhanh trong [video.md](video.md).

## Video ↔ kiểu dựng

Ấn phẩm video có thể thêm một mã **D** khi AI dựng video ([video-production.md](video-production.md)). Không có mã D nghĩa là người làm tự quay và dựng như cũ. Cách ghi: `B11 + V10 + D01`.

| Video | Kiểu dựng nên dùng | Thay thế | Ghi chú |
|---|---|---|---|
| V01 POV một khoảnh khắc | D01 | D07 (bản teaser) | |
| V02 ASMR mở gói | (tự dựng) | D07 | ASMR cần tiếng thật, không chèn đồ hoạ |
| V03 2–3 món cho một hoàn cảnh | D01 | D02 | Dùng `ProductPop` cho từng món |
| V04 Đúng và sai | D06 | D03 | Cách sai bằng `CompareSplit`, không quay cảnh sai |
| V05 Routine buổi tối | D01 | D05 | Dùng `ProcessSteps` cho các bước |
| V06 Giải đáp nỗi lo tế nhị | D03 | D01 | Hoạt hình giúp nói chuyện tế nhị kín đáo hơn |
| V07 Gói quà, viết thiệp | D01 | D07 | |
| V08 Thử thật sản phẩm | D01 | D06, D08 | Cảnh thử phải là footage thật |
| V09 Tiểu phẩm 2 người | D01 | D05 (sitcom hoạt hình) | |
| V10 Trả lời bình luận | D01 | D03, D06 | Câu khách hỏi giữ nguyên văn, đã ẩn tên |
| (phim sự kiện, đối tác) | D09 | D08 | Không theo V |

Chi tiết từng mã: [copy.md](copy.md) · [image.md](image.md) · [video.md](video.md) · [video-production.md](video-production.md). Mã cũ (TB1–TB6, TV1–TV5, T01–T10 của bộ bài trên Drive) đổi theo [docs/glossary.md](../docs/glossary.md).
