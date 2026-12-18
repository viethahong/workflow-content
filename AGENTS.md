# AGENTS.md

Hướng dẫn cho mọi AI (Claude, ChatGPT/Codex, Cursor, Gemini…) khi đọc hoặc sửa repo này. Người đọc bắt đầu ở [README.md](README.md).

## Repo này là gì

Bộ quy trình làm nội dung mạng xã hội có ứng dụng AI cho thương hiệu **Teemoon** (chăm sóc cá nhân: miếng dán giữ nhiệt, mặt nạ mắt, quà tặng). 9 bước, 4 vai trò, 6 Project AI. Nội dung tiếng Việt. Bài tập dự án môn Phương tiện truyền thông & Công nghệ số.

## Bản đồ

| Đường dẫn | Chứa | Là nguồn gốc? |
|---|---|---|
| `docs/rules.md` | Quy tắc chung: từ cấm, an toàn, trạng thái, đặt tên file, Drive | ✅ Nguồn cao nhất về quy tắc |
| `docs/review-criteria.md` | 8 tiêu chí duyệt | ✅ |
| `docs/glossary.md` | Mọi mã: B/T/V, P01–P16, trạng thái, nhãn, mã cũ → mới | ✅ |
| `docs/models.md` | Model cho từng bước | ✅ Chỗ duy nhất ghi tên model |
| `docs/setup.md` | Việc làm một lần: phân vai, tạo Project, Drive | ✅ |
| `workflow/NN-<bước>/` | Mỗi bước 4 file cùng tên: `README.md` (cho người), `instruction.md` (dán vào Project), `prompts.md` (câu lệnh), `checklist.md` (`07-tracking` chỉ có `README.md`) | ✅ |
| `templates/copy.md` · `image.md` · `video.md` | Template B01–B12 · T01–T12 · V01–V10, cùng một khuôn | ✅ |
| `templates/combos.md` | Bảng ghép B ↔ T ↔ V | ✅ |
| `templates/forms/` | Mẫu đầu ra: phiếu ấn phẩm, brief, lịch đăng, bảng theo dõi… | ✅ |
| `brand/` | Nhận diện, logo PNG, bảng sản phẩm, danh mục ảnh gốc | ✅ Nguồn về sản phẩm và nhận diện |
| `skills/<tên>/SKILL.md` | 3 skill: `teemoon-copy`, `teemoon-image`, `teemoon-video` | ✅ |
| `cases/` | Case áp dụng quy trình vào chiến dịch cụ thể | Ví dụ, không phải quy tắc |
| `dist/` | Gói tải lên Project và skill đóng gói | ❌ **Tự sinh, không sửa tay** |
| `website/index.html` | Trang giới thiệu quy trình | Bản trình bày |

## Thứ tự nguồn khi thông tin mâu thuẫn

1. Phiếu ấn phẩm và brief đã duyệt
2. Bảng sản phẩm (`brand/product-claims.xlsx`; bản làm việc trên Drive `10_DuLieuSach/Bang_San_Pham.xlsx`)
3. Ảnh bao bì gốc
4. Brand guideline (`brand/design-guide.md`, PDF trên Drive)
5. Bài tham khảo, đối thủ: chỉ lấy ý tưởng

Mâu thuẫn thì dừng phần đó, ghi `[cần xác minh]` và hỏi. Không tự chọn.

## Khi làm một bước của quy trình

1. Đọc `docs/rules.md`, rồi `workflow/<bước>/instruction.md` — đó là vai của bạn.
2. Đầu vào và đầu ra luôn là **phiếu ấn phẩm** (`templates/forms/phieu-an-pham.md`). Chỉ điền phần của bước mình (A–F), không sửa phần người khác. Cập nhật phần đầu YAML (`trang_thai`, `phien_ban`, `vong_duyet`).
3. Dùng đúng template ghi trong phiếu. Gặp mã cũ (TB…, TV…) thì đổi theo `docs/glossary.md`.
4. Không bao giờ ghi `READY`. AI chỉ được ghi `NHÁP` hoặc `CHỜ DUYỆT`.
5. Không bịa giá, thông số, công dụng, review, khuyến mại, chứng nhận.

## Quy tắc không thương lượng (tóm tắt, chi tiết ở `docs/rules.md`)

- Không dùng: chữa, điều trị, hết đau, giảm đau, dứt điểm, 100%, an toàn tuyệt đối, hàng đầu, số 1, tốt nhất.
- P01–P05 luôn có câu "Dán lên lớp áo, không dán trực tiếp lên da." Không ảnh, không cảnh miếng dán trên da trần.
- Ảnh: AI chỉ tạo nền. Bao bì, logo, chữ là tài sản gốc ghép sau.
- Không đưa doanh số, số liệu nội bộ, số liệu đối thủ lên bài. Link chỉ về Shopee Mall teemoon.vn hoặc teemoon.vn.
- Không dán tên, số điện thoại, ảnh khách hàng vào AI.

## Khi sửa repo

- **Đặt tên:** thư mục và file chữ thường, không dấu, nối bằng gạch ngang (`review-criteria.md`). Bước đánh số 2 chữ số (`04-image`). Ngoại lệ: `README.md`, `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, và phiếu trong `cases/*/phieu/` (theo quy tắc tên file ấn phẩm `YYYYMMDD_Kenh_SKU_MaAnPham_phieu.md`).
- **Một nội dung, một chỗ.** Không chép quy tắc sang file khác; trỏ link. Tên model chỉ ghi ở `docs/models.md`.
- **Link tương đối** giữa các file trong repo.
- **Template mới** theo đúng khuôn của file cùng loại (`copy.md`, `image.md`, `video.md`), thêm dòng vào bảng chọn nhanh và `templates/combos.md`, thêm mã vào `docs/glossary.md`.
- **Sau khi sửa** bất kỳ file nào trong `docs/`, `workflow/`, `templates/`, `brand/`, `skills/`: chạy `python3 scripts/build.py` để sinh lại `dist/`, rồi `python3 scripts/check_links.py`. Khi đã bật CI (`scripts/github-actions-check.yml` → `.github/workflows/check.yml`), GitHub Actions chạy cả hai lệnh với `--check` và báo lỗi nếu `dist/` chưa cập nhật hoặc có link hỏng.
- **Không commit:** brand guideline PDF, logo vector, ảnh sản phẩm, ảnh khách hàng, video. Chúng nằm trên Drive (`brand/README.md`).
