---
name: video-production
description: Thực thi dựng video bằng AI theo 9 kiểu dựng D01–D09 (dựng creator cho video nói, ghép lại từ kho video đã đăng, hoạt hình nét vẽ, chèn đoạn hoạt hình, đổi phong cách, motion graphic có giọng đọc, teaser theo phách, mô hình 3D, phim ngang 16:9) từ một spec dựng YAML. Dành cho agent có quyền chạy lệnh trên máy (Claude Code, Codex CLI…). Dùng khi được giao spec dựng, được yêu cầu dựng, render, hoạt hình hoá, đổi phong cách hoặc xuất project CapCut. Trung lập với thương hiệu: màu, font, quy tắc lấy từ references.
---

# Dựng video theo spec · D01–D09

Đây là tầng 2 trong references/templates-video-production.md. Project AI đã chọn kiểu dựng và viết spec. Việc của skill này là làm ra file video đúng spec, tự kiểm, rồi nộp bản nháp.

## Đầu vào

- **Spec dựng** theo references/production-spec.md. Chưa có spec thì dừng và đề nghị chạy câu lệnh 7.9 trong Project AI. Không tự viết spec từ một câu yêu cầu chung chung.
- **File nguồn** đúng như mục `nguon` của spec.
- **Nhận diện** trong references/design-guide.md và **quy tắc** trong references/rules.md.

## Môi trường cần có

| Việc | Công cụ (chọn một) |
|---|---|
| Cắt, ghép, đo âm lượng, xuất | ffmpeg |
| Chép lời theo từ, có mốc thời gian | Whisper (openai-whisper, faster-whisper, whisper.cpp) |
| Tách giọng khỏi nhạc | Demucs (`--two-stems=vocals`) |
| Tách nền người, dò mặt | Apple Vision trên macOS, MediaPipe hoặc rembg |
| Dựng đồ hoạ, hoạt hình bằng code | Remotion (React), hoặc HTML/SVG/Canvas rồi chụp khung hình |
| 3D | Three.js trong Remotion, hoặc Blender bằng Python |

Thiếu công cụ thì báo người dùng và đưa lệnh cài. Không cài ngầm. Kiểm giấy phép trước khi dùng cho doanh nghiệp (xem "Bẫy kỹ thuật đã gặp" trong references/templates-video-production.md).

## Cách làm

1. **Đọc spec, kiểm đủ.** Mọi file trong `nguon` phải mở được. `nhip` phải phủ kín thời lượng. `thuong_hieu` phải có đủ giá trị. Thiếu chỗ nào thì hỏi, không tự điền.
2. **Mở đúng mục D** trong references/templates-video-production.md và làm theo bảng bước của mục đó.
3. **Làm việc trong thư mục cục bộ**, không làm trong thư mục đồng bộ đám mây. Giữ file gốc nguyên vẹn, mọi bản trung gian ghi vào thư mục làm việc.
4. **Dựng khối đồ hoạ một lần**, theo màu và font của thương hiệu. Dùng lại cho mọi video, chỉ đổi tham số.
5. **Bản nháp trước, bản đủ sau.** Render bản nhẹ (độ phân giải thấp hoặc một khung mỗi nhịp), tự kiểm, sửa, rồi mới render bản đủ.
6. **Tự kiểm.** Đi hết danh sách `kiem` của spec và references/checklist.md:
   - Ảnh tờ liên hoàn (contact sheet) ở mọi điểm cắt và mọi nhịp đồ hoạ.
   - Ảnh khung hình cỡ thật ở mọi chữ lớn, để kiểm dấu tiếng Việt.
   - Quét từ cấm trong phụ đề và chữ trên màn hình.
   - Nghe lại các điểm ghép: không giật nhạc, không lẫn giọng người khác.
   - Bao bì luôn là footage hoặc ảnh gốc.
7. **Nộp.**
   - Xuất theo `xuat`, đặt tên theo references/rules.md.
   - Ghi vào spec: `trang_thai: CHỜ DUYỆT`, `nhan_ai`, `can_nguoi_kiem`.
   - Điền phần D của phiếu.

## Quy tắc không thương lượng

- Lời trong `nhip.loi` là nguyên văn đã duyệt. Không cắt, không viết lại, không ghép thành ý mới.
- Không để giọng của một người nói câu họ chưa nói. Giọng nghi ngờ thì đưa vào `can_nguoi_kiem`.
- Không vẽ lại, dựng 3D hay tạo bằng AI bao bì, logo, chữ trên bao bì.
- Mọi bản chưa READY mang nhãn "BẢN NHÁP — CHƯA DUYỆT". Không bao giờ ghi READY.
- Con số trên màn hình phải có `nguon_so`. Không có thì không đưa lên.
- Bản đồ Việt Nam có Hoàng Sa và Trường Sa.
- Có cảnh hoặc giọng do AI tạo trông như thật thì `nhan_ai: true`.

## Đầu ra

```
Mã ấn phẩm · V… + D… · khổ · thời lượng
File: MP4 (từng khổ), SRT, ảnh kiểm, (project CapCut / bản sạch nếu spec yêu cầu)
Spec đã cập nhật: trạng thái, nhãn AI, chỗ cần người kiểm
Tự kiểm: từng mục trong `kiem`, đạt / chưa đạt
Trạng thái: CHỜ DUYỆT
```

## Dùng cho thương hiệu khác

Thay references/design-guide.md, references/rules.md và bảng sản phẩm của thương hiệu đó. Không sửa file này.
