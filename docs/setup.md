# Chuẩn bị ban đầu

Làm một lần trước chiến dịch đầu tiên. Trưởng nhóm phụ trách. Mất khoảng nửa ngày.

## 1. Phân vai

| Vai trò | Bước | Cần giỏi | Đo bằng |
|---|---|---|---|
| Chuyên viên dữ liệu | 1 | Bảng tính, đối chiếu số, cẩn thận | Mỗi loại dữ liệu một nguồn chuẩn; 0 lỗi giá trên bài đăng |
| Trưởng nhóm nội dung | 2, 3, 4 | Research, ra quyết định, viết brief | Chiến lược chốt trước ngày sản xuất; 100% ấn phẩm có phiếu |
| Chuyên viên content (viết) | 5 | Viết ngắn, tự nhiên | Đúng hạn; từ 70% ấn phẩm được duyệt ngay vòng 1 |
| Chuyên viên content (ảnh) | 6 | Bố cục, màu, công cụ thiết kế | Đúng hạn; 0 lỗi bao bì, logo |
| Chuyên viên content (video) | 7 | Quay dựng bằng điện thoại | Đúng hạn; tỷ lệ xem 3 giây đầu |
| Chuyên viên kiểm duyệt | 8, 9 | Tỉ mỉ, chắc chính tả, nắm luật nền tảng | 0 bài bị gỡ; duyệt trong 1 ngày làm việc; đăng đúng lịch |

- Nhóm 4 người: một người content làm cả viết, ảnh, video.
- Thiếu người: một người kiêm Dữ liệu và Chiến lược.
- Người làm và người duyệt luôn là hai người khác nhau.

## 2. Tạo 6 Project AI

Model cho từng Project lấy theo [models.md](models.md). Mỗi Project tải đúng một file `.zip` trong [dist/](../dist/README.md); trong gói có `README.md` hướng dẫn dán gì, tải gì.

| Project | Ai dùng | Instructions | Gói tải lên |
|---|---|---|---|
| Teemoon · Dữ liệu | Dữ liệu | [workflow/01-data/instruction.md](../workflow/01-data/instruction.md) | [01-data.zip](../dist/projects/01-data.zip) |
| Teemoon · Chiến lược | Trưởng nhóm | [workflow/02-strategy/instruction.md](../workflow/02-strategy/instruction.md) | [02-strategy.zip](../dist/projects/02-strategy.zip) |
| Teemoon · Viết bài | Content (viết) | [workflow/05-copy/instruction.md](../workflow/05-copy/instruction.md) | [05-copy.zip](../dist/projects/05-copy.zip) |
| Teemoon · Làm ảnh | Content (ảnh) | [workflow/06-image/instruction.md](../workflow/06-image/instruction.md) | [06-image.zip](../dist/projects/06-image.zip) |
| Teemoon · Video | Content (video) | [workflow/07-video/instruction.md](../workflow/07-video/instruction.md) | [07-video.zip](../dist/projects/07-video.zip) |
| Teemoon · Duyệt & đăng | Kiểm duyệt | [workflow/08-review-publish/instruction.md](../workflow/08-review-publish/instruction.md) | [08-review-publish.zip](../dist/projects/08-review-publish.zip) |

Tách Project theo vai trò để mỗi AI chỉ đọc tài liệu và quy tắc của việc mình, câu lệnh ngắn hơn và ít nhầm hơn. Danh sách tài liệu cần tải vào từng Project nằm ở mục "Cài đặt một lần" trong README của từng thư mục.

Cả 6 Project đều tải [docs/rules.md](rules.md) và bảng sản phẩm chuẩn. Khi bảng sản phẩm đổi, người làm dữ liệu thay file trong cả 6 Project.

## 3. Tạo thư mục Drive

```
Teemoon Content/
├── 10_DuLieuSach/
├── 20_ChienLuoc/
├── 30_BanNhap/
│   ├── bai/
│   ├── anh/
│   └── video/
│       └── raw/
├── 40_DaDuyet/
└── Nhân viên design/      (ảnh gốc, brand guideline PDF, ảnh mẫu; đã có sẵn)
```

Quyền:
- Cả nhóm xem được tất cả.
- Mỗi người chỉ ghi vào thư mục của bước mình (xem bảng ở [docs/rules.md](rules.md)).
- `40_DaDuyet` chỉ người duyệt ghi được.

## 4. Thống nhất cách đặt tên file và trạng thái

Theo mục 4 và 6 của [docs/rules.md](rules.md). In ra dán cạnh bàn làm việc trong 2 tuần đầu.

## 5. Chạy thử một ấn phẩm

Trước khi vào chiến dịch, cả nhóm chạy một ấn phẩm đi hết 9 bước, dùng [content-ticket.md](../templates/forms/content-ticket.md). Ghi lại chỗ vướng, sửa quy trình trước khi làm thật.
