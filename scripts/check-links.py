#!/usr/bin/env python3
"""Kiểm link tương đối trong mọi file .md và website/index.html.

    python3 scripts/check-links.py

Báo link trỏ tới file hoặc thư mục không tồn tại, và tiêu đề (#anchor) không có trong file đích.
Link tới file bị .gitignore chặn (ảnh, video để trên Drive) chỉ được đếm, không tính là lỗi.
"""
import os
import re
import subprocess
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
HTML_LINK = re.compile(r'(?:href|src)="([^"]+)"')


def slug(heading):
    """Anchor kiểu GitHub: chữ thường, bỏ dấu câu, khoảng trắng thành '-'."""
    h = unicodedata.normalize("NFC", heading.strip().lower())
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def anchors(path):
    with open(path, encoding="utf-8") as f:
        return {slug(m.group(1)) for m in re.finditer(r"^#+\s+(.*)$", f.read(), re.M)}


def main():
    bad, skipped = [], []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for fn in filenames:
            if not (fn.endswith(".md") or fn.endswith(".html")):
                continue
            path = os.path.join(dirpath, fn)
            with open(path, encoding="utf-8") as f:
                text = f.read()
            # bỏ khối code để không bắt nhầm ví dụ
            text = re.sub(r"```.*?```", "", text, flags=re.S)
            pattern = HTML_LINK if fn.endswith(".html") else MD_LINK
            for target in pattern.findall(text):
                if re.match(r"[a-z]+:", target) or target.startswith("#") and fn.endswith(".html"):
                    continue
                file_part, _, anchor = target.partition("#")
                dest = os.path.normpath(os.path.join(dirpath, file_part)) if file_part else path
                rel = os.path.relpath(path, ROOT)
                if not os.path.exists(dest):
                    ignored = subprocess.run(["git", "check-ignore", "-q", dest], cwd=ROOT).returncode == 0
                    (skipped if ignored else bad).append(f"{rel}: {target}")
                elif anchor and dest.endswith(".md") and slug(anchor) not in anchors(dest):
                    bad.append(f"{rel}: không có tiêu đề #{anchor} trong {file_part or fn}")
    if skipped:
        print(f"Bỏ qua {len(skipped)} link tới file được .gitignore chủ ý để ngoài repo (ảnh, video trên Drive).")
    if bad:
        print("Link hỏng:")
        print("\n".join(bad))
        print(f"\n{len(bad)} link hỏng.")
        sys.exit(1)
    print("Không có link hỏng.")


if __name__ == "__main__":
    main()
