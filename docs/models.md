# Model AI cho từng bước

**Đây là chỗ duy nhất ghi tên model.** Các file khác trỏ về đây. Khi đổi model, chỉ sửa bảng này (và cập nhật Project tương ứng).

Cập nhật: 18/12/2026.

| Bước | Việc | Project | Công cụ | Model | Vì sao |
|---|---|---|---|---|---|
| 1 | Lọc dữ liệu | Teemoon · Dữ liệu | Claude + Google Drive | Claude Haiku 5.5 | Việc đối chiếu lặp lại, cần nhanh và rẻ |
| 2–4 | Research, chiến lược, brief | Teemoon · Chiến lược | Claude, bật tìm kiếm web | Claude Opus 5.5 | Cần suy luận dài, so sánh phương án |
| 5 | Viết bài | Teemoon · Viết bài | Claude | Claude Sonnet 5.5 | Viết tiếng Việt tự nhiên, cân bằng chất lượng và tốc độ |
| 6 | Làm ảnh | Teemoon · Làm ảnh | ChatGPT (tạo và ghép ảnh) | ChatGPT Astra 6.3 | Tạo nền ảnh trong cùng Project |
| 7 | Kịch bản video | Teemoon · Video | Claude; Veo hoặc Kling cho cảnh phụ | Claude Opus 5.5 | Kịch bản theo giây, nhiều ràng buộc an toàn |
| 7 | Dựng video D01–D09 (tầng 2) | Không dùng Project: agent chạy trên máy người làm video, cài skill `video-production` | Claude Code (hoặc Codex CLI) | Claude Opus 5.5 | Chạy lệnh, đọc ảnh khung hình để tự kiểm, nhiều bước nối nhau |
| 8–9 | Duyệt, đăng, trả lời bình luận | Teemoon · Duyệt & đăng | Claude | Claude Haiku 5.5 | Kiểm theo checklist cố định |

## Chạy chéo Claude và ChatGPT

Mọi Instructions, câu lệnh và skill trong repo viết trung lập: không phụ thuộc tính năng riêng của một hãng. Muốn đổi công cụ cho một bước (ví dụ làm ảnh bằng Claude, viết bài bằng ChatGPT):

1. Tạo Project ở công cụ mới, dán cùng file `workflow/<bước>/instruction.md`.
2. Tải cùng gói `dist/projects/<bước>.zip`.
3. Skill: cài file `.zip` trong `dist/skills/` (cách cài ở `skills/README.md`).
4. Ghi lại thay đổi vào bảng trên.

Hai công cụ trao đổi qua **phiếu ấn phẩm** (`templates/forms/content-ticket.md`): người làm bước trước dán phiếu đã điền vào Project của bước sau. Phần đầu YAML của phiếu (mã, SKU, template, trạng thái, phiên bản) là phần cả hai AI phải đọc và cập nhật giống nhau.
