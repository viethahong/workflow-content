# Quy trình làm nội dung mạng xã hội ứng dụng AI · Teemoon

Bộ quy trình 9 bước, 4 vai trò để một nhóm làm nội dung Facebook, TikTok, Shopee cho thương hiệu Teemoon với Claude và ChatGPT. Mỗi bước có hướng dẫn cho người, Instructions dán vào Project AI, câu lệnh, checklist và mẫu bàn giao.

Bài tập dự án môn Phương tiện truyền thông & Công nghệ số, Nhóm 7. Cập nhật 20/12/2026.

- **Website:** [viethahong.github.io/workflow-content](https://viethahong.github.io/workflow-content/) · **Phần trình bày:** [trinh-bay.html](https://viethahong.github.io/workflow-content/trinh-bay.html) (mã nguồn trong [website/](website/))
- **Dữ liệu đầu vào trên Drive:** [Chuẩn bị dữ liệu](https://drive.google.com/drive/folders/1h4BuCr9t-jsvDHMvN1FOrWK2rve9hhf8) (sản phẩm, Shopee, dữ liệu thương hiệu, kit Nhân viên design, template)
- **Đầu ra kiểm thử và so sánh trên Drive:** [workflow-content](https://drive.google.com/drive/folders/140_TTQWMWiXPTvvBWHvnqzW8rl2wyEbT)

> **AI đọc repo này:** bắt đầu ở [AGENTS.md](AGENTS.md).

## Bắt đầu từ đâu

| Bạn là | Đọc |
|---|---|
| Người mới vào nhóm | README này → [docs/rules.md](docs/rules.md) → thư mục bước của mình trong [workflow/](workflow/) |
| Trưởng nhóm, lần đầu dựng quy trình | [docs/setup.md](docs/setup.md) |
| Người tạo Project AI | Tải đúng một file `.zip` trong [dist/](dist/README.md), làm theo `README.md` trong đó |
| Gặp mã lạ (B05, T09, V04, TB1…) | [docs/glossary.md](docs/glossary.md) |

## Sơ đồ

```mermaid
flowchart LR
  subgraph DL[Dữ liệu]
    B1[1. Lọc dữ liệu]
  end
  subgraph CL[Chiến lược]
    B2[2. Research] --> B3[3. Chốt chiến lược] --> B4[4. Viết brief]
  end
  subgraph CT[Content]
    B5[5. Viết bài · B]
    B6[6. Làm ảnh · T]
    B7[7. Làm video · V]
  end
  subgraph DD[Duyệt & đăng]
    B8[8. Kiểm & duyệt] --> B9[9. Đăng & theo dõi]
  end
  B1 -- Dữ liệu sạch --> B2
  B4 -- Phiếu ấn phẩm --> B5
  B4 -- Phiếu ấn phẩm --> B7
  B5 -- Chữ trên ảnh, caption --> B6
  B5 --> B8
  B6 --> B8
  B7 --> B8
  B8 -. Chưa đạt, tối đa 2 vòng .-> B5
```

Bước 5 và 7 chạy song song. Với ấn phẩm có ảnh, bước 5 viết chữ trên ảnh và caption trước, bước 6 dùng đúng chữ đó để thiết kế. Mỗi ấn phẩm có một [phiếu ấn phẩm](templates/forms/content-ticket.md) đi từ bước 4 đến bước 9; mỗi bước điền phần của mình.

Model AI cho từng bước: [docs/models.md](docs/models.md).

## Vai trò

| Vai trò | Bước | Thư mục | Skill |
|---|---|---|---|
| Chuyên viên dữ liệu | 1 | [workflow/01-data](workflow/01-data/README.md) | |
| Trưởng nhóm nội dung (chiến lược) | 2, 3, 4 | [workflow/02-strategy](workflow/02-strategy/README.md) | |
| Chuyên viên content, viết bài | 5 | [workflow/05-copy](workflow/05-copy/README.md) | [teemoon-copy](skills/teemoon-copy/SKILL.md) |
| Chuyên viên content, làm ảnh | 6 | [workflow/06-image](workflow/06-image/README.md) | [teemoon-image](skills/teemoon-image/SKILL.md) |
| Chuyên viên content, làm video | 7 | [workflow/07-video](workflow/07-video/README.md) | [teemoon-video](skills/teemoon-video/SKILL.md), [video-production](skills/video-production/SKILL.md) (dựng bằng agent) |
| Chuyên viên kiểm duyệt | 8, 9 | [workflow/08-review-publish](workflow/08-review-publish/README.md) | |

Ba việc viết bài, làm ảnh, làm video có thể do một người làm hoặc chia cho 2–3 người. Người duyệt phải khác người làm.

## Cấu trúc

```
AGENTS.md           Hướng dẫn cho mọi AI (CLAUDE.md trỏ về đây)
docs/               Quy tắc chung, 8 tiêu chí duyệt, bảng mã, model, cài đặt ban đầu
workflow/           Đánh số theo bước; mỗi thư mục cùng 4 file
  01-data/            bước 1      README.md       quy trình cho người làm
  02-strategy/        bước 2–4    instruction.md  dán vào Instructions của Project AI
  05-copy/            bước 5      prompts.md      câu lệnh (6.1 = bước 6, câu lệnh 1)
  06-image/           bước 6      checklist.md    tự kiểm trước khi bàn giao
  07-video/           bước 7
  08-review-publish/  bước 8–9 (gồm bảng theo dõi)
templates/          Template nội dung, cùng một khuôn
  copy.md             12 template bài viết B01–B12
  image.md            12 template ảnh T01–T12
  video.md            10 template video V01–V10 (quay gì)
  video-production.md 9 kiểu dựng D01–D09 (AI làm ra video thế nào)
  combos.md           Bảng ghép B ↔ T ↔ V ↔ D
  forms/              Mẫu đầu ra: phiếu ấn phẩm, spec dựng video, brief, lịch đăng…
brand/              Nhận diện, 3 logo PNG, bảng sản phẩm, danh mục ảnh gốc
skills/             4 skill: teemoon-copy, teemoon-image, teemoon-video, video-production
cases/              Case áp dụng: "Bên nàng mùa lạnh", brief giả định Tết Dương lịch 2027
dist/               Tự sinh: file .zip tải lên từng Project và từng skill
scripts/            build.py (sinh dist/), check-links.py (kiểm link)
website/            index.html (quy trình) và trinh-bay.html (phần trình bày); bản chạy ở nhánh gh-pages
```

## Claude và ChatGPT dùng chung thế nào

- **Một nguồn quy tắc:** [AGENTS.md](AGENTS.md) cho AI đọc repo (Claude Code đọc qua [CLAUDE.md](CLAUDE.md)); [docs/rules.md](docs/rules.md) cho Project AI. Không chép quy tắc sang chỗ khác.
- **Một gói cho mỗi Project:** mỗi file `.zip` trong [dist/](dist/README.md) có sẵn Instructions và file cần tải, dùng như nhau trên Claude Projects và ChatGPT Projects.
- **Một tờ bàn giao:** [phiếu ấn phẩm](templates/forms/content-ticket.md) có phần đầu máy đọc được (mã, SKU, template, trạng thái, phiên bản). Bước trước dán phiếu vào Project của bước sau, dù bước đó chạy Claude hay ChatGPT.
- **Một bộ mã:** B (bài), T (ảnh), V (video), D (kiểu dựng video bằng AI), định nghĩa ở [docs/glossary.md](docs/glossary.md).
- **Một tờ cho máy dựng:** video do AI dựng có thêm [spec dựng](templates/forms/production-spec.md) dạng YAML. Project AI viết spec, agent có máy (Claude Code, Codex CLI) đọc spec và dựng. Xem 3 tầng ở [templates/video-production.md](templates/video-production.md#ai-làm-phần-nào).

## Sửa repo

1. Sửa file gốc trong `docs/`, `workflow/`, `templates/`, `brand/`, `skills/`. Không sửa `dist/`.
2. Chạy:
   ```bash
   python3 scripts/build.py
   python3 scripts/check-links.py
   ```
3. Commit cả file gốc và `dist/`. Muốn GitHub tự kiểm ở mỗi lần đẩy lên, chép [scripts/github-actions-check.yml](scripts/github-actions-check.yml) vào `.github/workflows/check.yml`.

Quy ước đặt tên và các nguyên tắc khác: [AGENTS.md](AGENTS.md#khi-sửa-repo).

## Không có trong repo

Ảnh sản phẩm gốc, ảnh mẫu T01–T12, ảnh tham chiếu, brand guideline PDF và logo vector nằm trên Google Drive (thư mục "Nhân viên design"), vì dung lượng lớn và là tài sản thương hiệu. Danh sách và đường dẫn: [brand/README.md](brand/README.md).

## Lưu ý về dữ liệu

- Giá, thông số và công dụng lấy từ dữ liệu trên Drive ngày 17–18/12/2026. [brand/product-claims.xlsx](brand/product-claims.xlsx) đánh dấu mọi claim là CHỜ DUYỆT; trước khi đăng thật phải có người có thẩm quyền xác nhận.
- Brief Tết Dương lịch 2027 là bản giả định, chưa duyệt.

## Case áp dụng

[cases/2026-12-ben-nang-mua-lanh](cases/2026-12-ben-nang-mua-lanh/README.md): chạy quy trình cho chiến dịch "Bên nàng mùa lạnh" (22/12/2026 – 31/01/2027). Có brief đã chốt, lịch 17 ấn phẩm, phiếu từng ấn phẩm, bài và kịch bản đợt 1, kết quả rà duyệt mẫu, bảng theo dõi và khung báo cáo.

## Kiểm thử

Team 3 đem quy trình sang công cụ và người khác (chi tiết ở [phần trình bày, mục 8](https://viethahong.github.io/workflow-content/trinh-bay.html#kiem-thu); báo cáo gốc trên [Drive](https://drive.google.com/drive/folders/140_TTQWMWiXPTvvBWHvnqzW8rl2wyEbT)):

- **AI khác, bản miễn phí** (ChatGPT, Gemini, Meta AI, Copilot): giữ được câu bắt buộc và trạng thái, nhưng tự vẽ logo, bao bì. Gemini và Copilot không đọc được link GitHub.
- **Một phiên AI mới, chỉ có link repo:** làm ra 8 bài, 19 ảnh, 8 phiếu đúng cơ chế trong repo, toàn bộ CHỜ DUYỆT.
- **Thành viên tự chạy:** AI đọc bảng Nhóm bên dưới và tự nhận đúng vai trò kiểm thử của người dùng.

Điều kiện để quy trình chạy được: AI đọc được repo, dùng bản đủ mạnh cho ảnh, và có người duyệt độc lập.

## Nhóm 7

Nhóm trưởng **Hạ Hồng Việt**: bao quát và chịu trách nhiệm chung.

| Team | Thành viên | Phụ trách |
|---|---|---|
| Team 1 · Xây dựng quy trình | Lê Thị Thắm, Hà Thị Thanh Huệ, Nguyễn Huy Hoàng | 9 bước, 4 vai trò, câu lệnh, mẫu, skill, quy tắc chung |
| Team 2 · Thử nghiệm và đối sánh | Hà Thị Diệu Linh, Chu Ngọc Quỳnh | Làm nội dung khi có và không có quy trình, đưa ra đối sánh |
| Team 3 · Kiểm thử và đánh giá | Nguyễn Tiến Anh, Phùng Thị Bích Hải, Phạm Hạnh Quyên | Kiểm thử quy trình theo nhiều hướng, đánh giá ưu nhược, giới hạn, rủi ro |

4 vai trò trong bảng "Vai trò" ở trên là vai trò khi áp dụng quy trình thật, khác với cách chia team làm bài tập.
