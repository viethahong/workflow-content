#!/bin/bash
# Chép lại file gốc vào references/ và đóng gói 3 skill thành zip.
set -e
cd "$(dirname "$0")/.."
for s in teemoon-viet-bai teemoon-lam-anh teemoon-lam-video; do cp QUY_TAC_CHUNG.md 06_duyet_dang/TIEU_CHI_8.md PHIEU_AN_PHAM.md skills/$s/references/; done
cp 03_viet_bai/TEMPLATE_BAI_VIET.md 03_viet_bai/CAU_LENH.md skills/teemoon-viet-bai/references/
cp 04_lam_anh/MAU_ANH_THEO_DANG_BAI.md 04_lam_anh/CAU_LENH.md 04_lam_anh/BO_SUNG_INSTRUCTION.md skills/teemoon-lam-anh/references/
cp 05_lam_video/TEMPLATE_VIDEO.md 05_lam_video/CAU_LENH.md 05_lam_video/mau/DANH_SACH_CANH.md 03_viet_bai/TEMPLATE_BAI_VIET.md skills/teemoon-lam-video/references/
for f in skills/*/references/*.md; do sed -i '' 's#](\.\./QUY_TAC_CHUNG.md)#](QUY_TAC_CHUNG.md)#g; s#](\.\./03_viet_bai/TEMPLATE_BAI_VIET.md)#](TEMPLATE_BAI_VIET.md)#g' "$f"; done
mkdir -p skills/zip
for s in teemoon-viet-bai teemoon-lam-anh teemoon-lam-video; do (cd skills && rm -f zip/$s.zip && zip -qr -X zip/$s.zip $s -x '*.DS_Store'); done
ls -la skills/zip
