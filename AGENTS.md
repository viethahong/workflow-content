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
| `workflow/NN-<bước>/` | `01-data`, `02-strategy` (bước 2–4), `05-copy`, `06-image`, `07-video`, `08-review-publish` (bước 8–9). Mỗi thư mục 4 file cùng tên: `README.md` (cho người), `instruction.md` (dán vào Project), `prompts.md` (câu lệnh), `checklist.md` | ✅ |
| `templates/copy.md` · `image.md` · `video.md` | Template B01–B12 · T01–T12 · V01–V10, cùng một khuôn | ✅ |
| `templates/video-production.md` | 9 kiểu dựng D01–D09, 3 tầng thực thi, khối đồ hoạ, phong cách. Trung lập với thương hiệu | ✅ |
| `templates/combos.md` | Bảng ghép B ↔ T ↔ V | ✅ |
| `templates/forms/` | Mẫu đầu ra: phiếu ấn phẩm, brief, lịch đăng, bảng theo dõi… | ✅ |
| `brand/` | Nhận diện, logo PNG, bảng sản phẩm, danh mục ảnh gốc | ✅ Nguồn về sản phẩm và nhận diện |
| `skills/<tên>/SKILL.md` | 4 skill: `teemoon-copy`, `teemoon-image`, `teemoon-video`, `video-production` | ✅ |
| `cases/` | Case áp dụng quy trình vào chiến dịch cụ thể | Ví dụ, không phải quy tắc |
| `dist/` | File `.zip` tải lên từng Project và từng skill | ❌ **Tự sinh, không sửa tay** |
| `website/` | `index.html` trang quy trình, `trinh-bay.html` phần trình bày (bản chạy ở nhánh `gh-pages`) | Bản trình bày |

## Thứ tự nguồn khi thông tin mâu thuẫn

1. Phiếu ấn phẩm và brief đã duyệt
2. Bảng sản phẩm (`brand/product-claims.xlsx`; bản làm việc trên Drive `10_DuLieuSach/Bang_San_Pham.xlsx`)
3. Ảnh bao bì gốc
4. Brand guideline (`brand/design-guide.md`, PDF trên Drive)
5. Bài tham khảo, đối thủ: chỉ lấy ý tưởng

Mâu thuẫn thì dừng phần đó, ghi `[cần xác minh]` và hỏi. Không tự chọn.

## Khi làm một bước của quy trình

1. Đọc `docs/rules.md`, rồi `workflow/<bước>/instruction.md` — đó là vai của bạn.
2. Đầu vào và đầu ra luôn là **phiếu ấn phẩm** (`templates/forms/content-ticket.md`). Chỉ điền phần của bước mình (A–F), không sửa phần người khác. Cập nhật phần đầu YAML (`trang_thai`, `phien_ban`, `vong_duyet`).
3. Dùng đúng template ghi trong phiếu. Gặp mã cũ (TB…, TV…) thì đổi theo `docs/glossary.md`.
4. Không bao giờ ghi `READY`. AI chỉ được ghi `NHÁP` hoặc `CHỜ DUYỆT`.
5. Không bịa giá, thông số, công dụng, review, khuyến mại, chứng nhận.

## Khi được giao dựng video (mã D01–D09)

1. Bạn là tầng 2 nếu chạy được lệnh trên máy, tầng 1 nếu chỉ chat (xem [templates/video-production.md](templates/video-production.md#ai-làm-phần-nào)).
2. Tầng 1 viết **spec dựng** ([templates/forms/production-spec.md](templates/forms/production-spec.md)), không render. Tầng 2 dùng skill [video-production](skills/video-production/SKILL.md) và chỉ làm theo spec.
3. Lời trong spec là nguyên văn đã duyệt. Bao bì chỉ là footage hoặc ảnh gốc. Bản chưa READY mang nhãn "BẢN NHÁP — CHƯA DUYỆT".
4. Không commit video, ảnh khung hình, file render vào repo. Lưu trên Drive `30_BanNhap/video/`.

## Quy tắc nội dung

Đọc [docs/rules.md](docs/rules.md) trước khi viết bất kỳ nội dung nào: từ cấm, câu bắt buộc với P01–P05, nguyên tắc "AI chỉ tạo nền", link, dữ liệu cá nhân. File này không chép lại các quy tắc đó.

## Khi sửa repo

- **Đặt tên:** thư mục và file chữ thường, không dấu, nối bằng gạch ngang (`review-criteria.md`). Thư mục bước đánh số 2 chữ số theo **bước đầu tiên** nó phụ trách (`06-image` = bước 6, `08-review-publish` = bước 8–9), để khớp số câu lệnh (6.1, 6.2…). Ngoại lệ: `README.md`, `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, và phiếu trong `cases/*/tickets/` (theo quy tắc tên file ấn phẩm `YYYYMMDD_Kenh_SKU_MaAnPham_phieu.md`).
- **Một nội dung, một chỗ.** Không chép quy tắc sang file khác; trỏ link. Tên model chỉ ghi ở `docs/models.md`.
- **Link tương đối** giữa các file trong repo.
- **Template mới** theo đúng khuôn của file cùng loại (`copy.md`, `image.md`, `video.md`), thêm dòng vào bảng chọn nhanh và `templates/combos.md`, thêm mã vào `docs/glossary.md`.
- **Sau khi sửa** bất kỳ file nào trong `docs/`, `workflow/`, `templates/`, `brand/`, `skills/`: chạy `python3 scripts/build.py` để sinh lại `dist/`, rồi `python3 scripts/check-links.py`. Khi đã bật CI (`scripts/github-actions-check.yml` → `.github/workflows/check.yml`), GitHub Actions chạy cả hai lệnh với `--check` và báo lỗi nếu `dist/` chưa cập nhật hoặc có link hỏng.
- **Không commit:** brand guideline PDF, logo vector, ảnh sản phẩm, ảnh khách hàng, video. Chúng nằm trên Drive (`brand/README.md`).
