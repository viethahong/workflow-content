#!/usr/bin/env python3
"""Sinh thư mục dist/ từ file gốc trong repo.

    python3 scripts/build.py           # sinh lại dist/
    python3 scripts/build.py --check   # chỉ kiểm dist/ có khớp file gốc không (dùng trong CI)

dist/projects/<bước>.zip   gói để tải lên một Project AI (Claude hoặc ChatGPT)
dist/skills/<skill>.zip    skill để cài (SKILL.md + references/)
dist/README.md             mỗi file .zip chứa gì

Không sửa tay trong dist/. Sửa file gốc rồi chạy lại script.
"""
import filecmp
import os
import posixpath
import re
import shutil
import sys
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_URL = "https://github.com/viethahong/workflow-content/blob/main/"

# Tên phẳng trong gói -> file gốc
COMMON = {
    "rules.md": "docs/rules.md",
    "glossary.md": "docs/glossary.md",
    "content-ticket.md": "templates/forms/content-ticket.md",
}
REVIEW = {"review-criteria.md": "docs/review-criteria.md"}
CLAIMS = {"product-claims.xlsx": "brand/product-claims.xlsx"}
LOGOS = {f"logo-{c}.png": f"brand/logo/logo-{c}.png" for c in ("standard", "navy", "white")}


def step(n):
    return {
        "prompts.md": f"workflow/{n}/prompts.md",
        "checklist.md": f"workflow/{n}/checklist.md",
    }


PACKS = {
    "01-data": {
        "title": "Teemoon · Dữ liệu",
        "files": {**COMMON, **step("01-data"), **CLAIMS,
                  "product-table-columns.md": "templates/forms/product-table-columns.md",
                  "data-reconciliation-report.md": "templates/forms/data-reconciliation-report.md"},
        "drive": ["Kết nối Google Drive của nhóm vào Project (thư mục `Teemoon Content`)."],
    },
    "02-strategy": {
        "title": "Teemoon · Chiến lược",
        "files": {**COMMON, **step("02-strategy"), **CLAIMS,
                  "campaign-brief.md": "templates/forms/campaign-brief.md",
                  "strategy-one-pager.md": "templates/forms/strategy-one-pager.md",
                  "research.md": "templates/forms/research.md",
                  "content-calendar.csv": "templates/forms/content-calendar.csv",
                  "tracking-sheet.csv": "templates/forms/tracking-sheet.csv",
                  "templates-copy.md": "templates/copy.md",
                  "templates-image.md": "templates/image.md",
                  "templates-video.md": "templates/video.md",
                  "templates-video-production.md": "templates/video-production.md",
                  "combos.md": "templates/combos.md",
                  "design-guide.md": "brand/design-guide.md"},
        "drive": ["Brand guideline PDF", "Hồ sơ thương hiệu V3", "Đánh giá khách hàng Shopee (đã xóa tên)", "Số liệu đối thủ"],
    },
    "05-copy": {
        "title": "Teemoon · Viết bài",
        "files": {**COMMON, **step("05-copy"), **REVIEW, **CLAIMS,
                  "templates-copy.md": "templates/copy.md",
                  "combos.md": "templates/combos.md"},
        "drive": ["Brand guideline PDF", "Campaign brief đang chạy", "Đánh giá khách hàng Shopee (đã xóa tên)"],
    },
    "06-image": {
        "title": "Teemoon · Làm ảnh",
        "files": {**COMMON, **step("06-image"), **REVIEW, **CLAIMS, **LOGOS,
                  "templates-image.md": "templates/image.md",
                  "combos.md": "templates/combos.md",
                  "design-guide.md": "brand/design-guide.md",
                  "asset-index.csv": "brand/assets/asset-index.csv"},
        "drive": ["Brand guideline PDF (`Nhân viên design/01_Brand/`)", "Ảnh bao bì gốc của các SKU đang chạy (`04_Assets/Teemoon_website_product/`)", "Campaign brief đang chạy"],
    },
    "07-video": {
        "title": "Teemoon · Video",
        "files": {**COMMON, **step("07-video"), **REVIEW, **CLAIMS,
                  "templates-video.md": "templates/video.md",
                  "templates-video-production.md": "templates/video-production.md",
                  "production-spec.md": "templates/forms/production-spec.md",
                  "templates-copy.md": "templates/copy.md",
                  "design-guide.md": "brand/design-guide.md",
                  "shot-list.md": "templates/forms/shot-list.md"},
        "drive": ["Brand guideline PDF", "Campaign brief đang chạy", "Đánh giá khách hàng Shopee (đã xóa tên)"],
    },
    "08-review-publish": {
        "title": "Teemoon · Duyệt & đăng",
        "files": {**COMMON, **step("08-review-publish"), **REVIEW, **CLAIMS,
                  "comment-replies.md": "templates/forms/comment-replies.md",
                  "templates-copy.md": "templates/copy.md",
                  "templates-image.md": "templates/image.md",
                  "templates-video.md": "templates/video.md",
                  "templates-video-production.md": "templates/video-production.md",
                  "production-spec.md": "templates/forms/production-spec.md",
                  "design-guide.md": "brand/design-guide.md",
                  "tracking-sheet.csv": "templates/forms/tracking-sheet.csv"},
        "drive": ["Brand guideline PDF"],
    },
}

SKILLS = {
    "teemoon-copy": {**COMMON, **REVIEW,
                     "templates-copy.md": "templates/copy.md",
                     "prompts.md": "workflow/05-copy/prompts.md",
                     "checklist.md": "workflow/05-copy/checklist.md"},
    "teemoon-image": {**COMMON, **REVIEW, **LOGOS,
                      "templates-image.md": "templates/image.md",
                      "combos.md": "templates/combos.md",
                      "design-guide.md": "brand/design-guide.md",
                      "asset-index.csv": "brand/assets/asset-index.csv",
                      "prompts.md": "workflow/06-image/prompts.md",
                      "checklist.md": "workflow/06-image/checklist.md"},
    "teemoon-video": {**COMMON, **REVIEW,
                      "templates-video.md": "templates/video.md",
                      "templates-copy.md": "templates/copy.md",
                      "shot-list.md": "templates/forms/shot-list.md",
                      "prompts.md": "workflow/07-video/prompts.md",
                      "checklist.md": "workflow/07-video/checklist.md"},
    "video-production": {**COMMON, **REVIEW,
                         "templates-video-production.md": "templates/video-production.md",
                         "production-spec.md": "templates/forms/production-spec.md",
                         "templates-video.md": "templates/video.md",
                         "design-guide.md": "brand/design-guide.md",
                         "checklist.md": "workflow/07-video/checklist.md"},
}

LINK = re.compile(r"(\]\()([^)\s#]+)(#[^)]*)?(\))")
HEADER = "<!-- Tự sinh bởi scripts/build.py từ {src}. Không sửa file này; sửa file gốc rồi chạy lại script. -->\n\n"


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def rewrite_links(text, src, flat_of):
    """Link tới file có trong gói -> tên phẳng; link khác -> URL GitHub."""
    def rep(m):
        target = m.group(2)
        if re.match(r"[a-z]+:", target):
            return m.group(0)
        path = posixpath.normpath(posixpath.join(posixpath.dirname(src), target))
        anchor = m.group(3) or ""
        if path in flat_of:
            return f"{m.group(1)}{flat_of[path]}{anchor}{m.group(4)}"
        kind = "blob/main/" if os.path.isfile(os.path.join(ROOT, path)) else "tree/main/"
        url = REPO_URL.replace("blob/main/", kind) + path
        return f"{m.group(1)}{url}{anchor}{m.group(4)}"
    return LINK.sub(rep, text)


def copy_set(files, dest, extra_flat=None):
    os.makedirs(dest, exist_ok=True)
    flat_of = {src: name for name, src in files.items()}
    flat_of.update(extra_flat or {})
    for name, src in sorted(files.items()):
        out = os.path.join(dest, name)
        if name.endswith(".md"):
            text = HEADER.format(src=src) + rewrite_links(read(src), src, flat_of)
            with open(out, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        else:
            shutil.copyfile(os.path.join(ROOT, src), out)


def instruction_block(rel):
    """Lấy phần trong khối ``` đầu tiên của instruction.md: đúng đoạn cần dán."""
    m = re.search(r"```[a-z]*\n(.*?)\n```", read(rel), re.S)
    if not m:
        raise SystemExit(f"Không tìm thấy khối ``` trong {rel}")
    return m.group(1).strip() + "\n"


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def build_pack(key, pack, out):
    dest = os.path.join(out, key)
    copy_set(pack["files"], dest)
    src = f"workflow/{key}/instruction.md"
    write(os.path.join(dest, "INSTRUCTIONS.txt"), instruction_block(src))
    rows = "\n".join(f"| `{n}` | `{s}` |" for n, s in sorted(pack["files"].items()))
    drive = "\n".join(f"- {d}" for d in pack["drive"])
    write(os.path.join(dest, "README.md"), f"""<!-- Tự sinh bởi scripts/build.py. Không sửa tay. -->

# Gói Project "{pack['title']}"

Dùng được cho Claude Projects và ChatGPT Projects. Model: xem [docs/models.md]({REPO_URL}docs/models.md).

1. Tạo Project tên **{pack['title']}**.
2. Mở `INSTRUCTIONS.txt`, chép toàn bộ, dán vào phần Instructions của Project.
3. Tải lên kho tài liệu của Project mọi file còn lại trong thư mục này (trừ `README.md` và `INSTRUCTIONS.txt`).
4. Tải thêm từ Drive:
{drive}
5. Làm việc theo [workflow/{key}/README.md]({REPO_URL}workflow/{key}/README.md).

Khi repo cập nhật, xóa file cũ trong Project và tải lại cả thư mục.

| File trong gói | Lấy từ |
|---|---|
| `INSTRUCTIONS.txt` | `{src}` (khối dán vào Instructions) |
{rows}
""")


def zip_dir(folder, zpath):
    """Zip cố định thời gian để file không đổi giữa các lần build."""
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        base = os.path.dirname(folder)
        for dirpath, dirnames, filenames in os.walk(folder):
            dirnames.sort()
            for fn in sorted(filenames):
                full = os.path.join(dirpath, fn)
                arc = os.path.relpath(full, base).replace(os.sep, "/")
                info = zipfile.ZipInfo(arc, date_time=(1980, 1, 1, 0, 0, 0))
                info.external_attr = 0o644 << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                with open(full, "rb") as f:
                    z.writestr(info, f.read())


def build_skill(name, refs, out):
    dest = os.path.join(out, "skills", name)
    src_dir = f"skills/{name}"
    copy_set(refs, os.path.join(dest, "references"))
    skill = read(f"{src_dir}/SKILL.md")
    write(os.path.join(dest, "SKILL.md"), skill)
    agents = os.path.join(ROOT, src_dir, "agents")
    if os.path.isdir(agents):
        shutil.copytree(agents, os.path.join(dest, "agents"))
    zip_dir(dest, os.path.join(out, "skills", f"{name}.zip"))
    shutil.rmtree(dest)


def build(out):
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(os.path.join(out, "projects"))
    os.makedirs(os.path.join(out, "skills"))
    lines = []
    with tempfile.TemporaryDirectory() as stage:
        for key, pack in PACKS.items():
            build_pack(key, pack, stage)
            folder = os.path.join(stage, key)
            zip_dir(folder, os.path.join(out, "projects", f"{key}.zip"))
            names = ", ".join(f"`{n}`" for n in ["INSTRUCTIONS.txt"] + sorted(pack["files"]))
            lines.append(f"| [projects/{key}.zip](projects/{key}.zip) | Project \"{pack['title']}\" | {names} |")
        for name, refs in SKILLS.items():
            build_skill(name, refs, stage)
            shutil.move(os.path.join(stage, "skills", f"{name}.zip"), os.path.join(out, "skills", f"{name}.zip"))
            names = ", ".join(f"`references/{n}`" for n in sorted(refs))
            lines.append(f"| [skills/{name}.zip](skills/{name}.zip) | Skill `{name}` | `SKILL.md`, {names} |")
    write(os.path.join(out, "README.md"), """<!-- Tự sinh bởi scripts/build.py. Không sửa tay. -->

# dist/ · File tải lên Project AI

**Tự sinh, không sửa tay.** Sửa file gốc trong `docs/`, `workflow/`, `templates/`, `brand/`, `skills/` rồi chạy `python3 scripts/build.py`.

## Cách dùng

**Project** (Claude Projects hoặc ChatGPT Projects):

1. Mở file `.zip` của bước mình bên dưới, bấm **Download raw file**, giải nén.
2. Đọc `README.md` trong đó: chép `INSTRUCTIONS.txt` vào Instructions của Project, tải các file còn lại lên kho tài liệu, tải thêm file từ Drive theo danh sách.

**Skill:**

- Claude: tải nguyên file `.zip` lên phần Skills.
- ChatGPT: nếu tài khoản có phần Skills thì tải file `.zip`; nếu chưa, giải nén, dán `SKILL.md` vào Instructions của Project và tải các file trong `references/`.

## Nội dung từng file

| File | Dùng cho | Gồm |
|---|---|---|
""" + "\n".join(lines) + "\n")


def same_tree(a, b):
    cmp = filecmp.dircmp(a, b)
    if cmp.left_only or cmp.right_only or cmp.funny_files:
        return False
    _, mismatch, errors = filecmp.cmpfiles(a, b, cmp.common_files, shallow=False)
    if mismatch or errors:
        return False
    return all(same_tree(os.path.join(a, d), os.path.join(b, d)) for d in cmp.common_dirs)


def main():
    dist = os.path.join(ROOT, "dist")
    if "--check" in sys.argv:
        with tempfile.TemporaryDirectory() as tmp:
            fresh = os.path.join(tmp, "dist")
            build(fresh)
            if not os.path.isdir(dist) or not same_tree(fresh, dist):
                print("dist/ chưa khớp file gốc. Chạy: python3 scripts/build.py")
                sys.exit(1)
        print("dist/ khớp file gốc.")
        return
    build(dist)
    print("Đã sinh dist/:", ", ".join(list(PACKS) + ["skills"]))


if __name__ == "__main__":
    main()
