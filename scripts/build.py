#!/usr/bin/env python3
"""Sinh thư mục dist/ từ file gốc trong repo.

    python3 scripts/build.py           # sinh lại dist/
    python3 scripts/build.py --check   # chỉ kiểm dist/ có khớp file gốc không (dùng trong CI)

dist/<bước>/   gói phẳng để tải lên một Project AI (Claude hoặc ChatGPT)
dist/skills/   3 skill: thư mục (SKILL.md + references/) và file .zip để cài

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
    "phieu-an-pham.md": "templates/forms/phieu-an-pham.md",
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
                  "bang-san-pham-cot.md": "templates/forms/bang-san-pham-cot.md",
                  "bao-cao-doi-chieu.md": "templates/forms/bao-cao-doi-chieu.md"},
        "drive": ["Kết nối Google Drive của nhóm vào Project (thư mục `Teemoon Content`)."],
    },
    "02-strategy": {
        "title": "Teemoon · Chiến lược",
        "files": {**COMMON, **step("02-strategy"), **CLAIMS,
                  "campaign-brief.md": "templates/forms/campaign-brief.md",
                  "chien-luoc-1-trang.md": "templates/forms/chien-luoc-1-trang.md",
                  "research.md": "templates/forms/research.md",
                  "lich-dang.csv": "templates/forms/lich-dang.csv",
                  "bang-theo-doi.csv": "templates/forms/bang-theo-doi.csv",
                  "templates-copy.md": "templates/copy.md",
                  "templates-image.md": "templates/image.md",
                  "templates-video.md": "templates/video.md",
                  "combos.md": "templates/combos.md",
                  "design-guide.md": "brand/design-guide.md"},
        "drive": ["Brand guideline PDF", "Hồ sơ thương hiệu V3", "Đánh giá khách hàng Shopee (đã xóa tên)", "Số liệu đối thủ"],
    },
    "03-copy": {
        "title": "Teemoon · Viết bài",
        "files": {**COMMON, **step("03-copy"), **REVIEW, **CLAIMS,
                  "templates-copy.md": "templates/copy.md",
                  "combos.md": "templates/combos.md"},
        "drive": ["Brand guideline PDF", "Campaign brief đang chạy", "Đánh giá khách hàng Shopee (đã xóa tên)"],
    },
    "04-image": {
        "title": "Teemoon · Làm ảnh",
        "files": {**COMMON, **step("04-image"), **REVIEW, **CLAIMS, **LOGOS,
                  "templates-image.md": "templates/image.md",
                  "combos.md": "templates/combos.md",
                  "design-guide.md": "brand/design-guide.md",
                  "asset-index.csv": "brand/assets/asset-index.csv"},
        "drive": ["Brand guideline PDF (`Nhân viên design/01_Brand/`)", "Ảnh bao bì gốc của các SKU đang chạy (`04_Assets/Teemoon_website_product/`)", "Campaign brief đang chạy"],
    },
    "05-video": {
        "title": "Teemoon · Video",
        "files": {**COMMON, **step("05-video"), **REVIEW, **CLAIMS,
                  "templates-video.md": "templates/video.md",
                  "templates-copy.md": "templates/copy.md",
                  "danh-sach-canh.md": "templates/forms/danh-sach-canh.md"},
        "drive": ["Brand guideline PDF", "Campaign brief đang chạy", "Đánh giá khách hàng Shopee (đã xóa tên)"],
    },
    "06-review-publish": {
        "title": "Teemoon · Duyệt & đăng",
        "files": {**COMMON, **step("06-review-publish"), **REVIEW, **CLAIMS,
                  "tra-loi-binh-luan.md": "templates/forms/tra-loi-binh-luan.md",
                  "templates-copy.md": "templates/copy.md",
                  "templates-image.md": "templates/image.md",
                  "templates-video.md": "templates/video.md",
                  "design-guide.md": "brand/design-guide.md",
                  "bang-theo-doi.csv": "templates/forms/bang-theo-doi.csv"},
        "drive": ["Brand guideline PDF"],
    },
}

SKILLS = {
    "teemoon-copy": {**COMMON, **REVIEW,
                     "templates-copy.md": "templates/copy.md",
                     "prompts.md": "workflow/03-copy/prompts.md"},
    "teemoon-image": {**COMMON, **REVIEW, **LOGOS,
                      "templates-image.md": "templates/image.md",
                      "combos.md": "templates/combos.md",
                      "design-guide.md": "brand/design-guide.md",
                      "asset-index.csv": "brand/assets/asset-index.csv",
                      "prompts.md": "workflow/04-image/prompts.md"},
    "teemoon-video": {**COMMON, **REVIEW,
                      "templates-video.md": "templates/video.md",
                      "templates-copy.md": "templates/copy.md",
                      "danh-sach-canh.md": "templates/forms/danh-sach-canh.md",
                      "prompts.md": "workflow/05-video/prompts.md"},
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


def build(out):
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    for key, pack in PACKS.items():
        build_pack(key, pack, out)
    for name, refs in SKILLS.items():
        build_skill(name, refs, out)
    write(os.path.join(out, "README.md"), """<!-- Tự sinh bởi scripts/build.py. Không sửa tay. -->

# dist/ · Gói tải lên Project AI

**Tự sinh, không sửa tay.** Sửa file gốc trong `docs/`, `workflow/`, `templates/`, `brand/`, `skills/` rồi chạy `python3 scripts/build.py`.

| Thư mục | Dùng cho |
|---|---|
""" + "\n".join(f"| [{k}/]({k}/README.md) | Project \"{p['title']}\" |" for k, p in PACKS.items()) + """
| [skills/](skills/) | 3 skill. Claude: tải file `.zip` lên phần Skills. ChatGPT: cài nếu tài khoản hỗ trợ skill; nếu không, dán `SKILL.md` vào Instructions và tải thư mục `references/` |

Tải một thư mục từ GitHub: mở thư mục, bấm nút tải (Download) hoặc tải cả repo bằng **Code → Download ZIP**.
""")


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
