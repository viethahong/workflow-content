# 3 skill cho nhóm content

| Skill | Bước | Làm gì |
|---|---|---|
| [teemoon-copy](teemoon-copy/SKILL.md) | 5 | Bài, caption, chữ trên ảnh, mô tả Shopee theo B01–B12 |
| [teemoon-image](teemoon-image/SKILL.md) | 6 | Bố cục, câu lệnh chỉ tạo nền, ghép bao bì/logo/chữ gốc theo T01–T12 |
| [teemoon-video](teemoon-video/SKILL.md) | 7 | Kịch bản V01–V10, danh sách cảnh, câu lệnh Veo/Kling cho cảnh phụ |

Model cho từng bước: [docs/models.md](../docs/models.md).

`teemoon-image` thay cho hai skill cũ: `teemoon-social-design` (kit design v2.0) và `teemoon-lam-anh`. `teemoon-copy`, `teemoon-video` là tên mới của `teemoon-viet-bai`, `teemoon-lam-video`.

## Cài đặt

Bản để cài là file `.zip` trong [dist/skills/](../dist/README.md), đã kèm `references/`:

- **Claude** (claude.ai hoặc Claude Code): tải file `.zip` tương ứng lên phần Skills.
- **ChatGPT:** nếu tài khoản có phần Skills thì tải file `.zip`; `teemoon-image` có sẵn `agents/openai.yaml`. Nếu chưa có, dán nội dung `SKILL.md` vào Instructions của Project và tải các file trong `references/` lên làm tài liệu.

## Sửa skill

- Chỉ sửa `skills/<tên>/SKILL.md` ở thư mục này. File trong `references/` lấy từ file gốc trong `docs/`, `templates/`, `workflow/`, `brand/`; sửa ở file gốc.
- Danh sách file đưa vào `references/` của từng skill nằm trong `SKILLS` của [scripts/build.py](../scripts/build.py).
- Sửa xong chạy `python3 scripts/build.py` để sinh lại file `.zip`.
