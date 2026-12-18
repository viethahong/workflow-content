# Spec dựng video

Tờ bàn giao giữa **Project AI**, nơi lên kế hoạch, và **agent có máy**, nơi thực thi, cho video dựng theo [D01–D09](../video-production.md). Project AI viết spec từ phiếu ấn phẩm. Người làm video chép spec cùng file nguồn cho agent. Agent chỉ làm theo spec, gặp chỗ thiếu thì hỏi lại chứ không tự điền.

Lưu cùng phiếu, tên `YYYYMMDD_Kenh_SKU_MaAnPham_spec.yaml`. Phần dưới là YAML. Khóa viết không dấu để mọi AI đọc giống nhau.

```yaml
# ---- Định danh (chép từ phần đầu phiếu ấn phẩm) ----
ma_an_pham: BNML-04
template_video: V04          # nội dung: V01–V10
kieu_dung: D06               # cách làm: D01–D09
phien_ban: v01
trang_thai: NHÁP             # agent chỉ ghi NHÁP hoặc CHỜ DUYỆT

# ---- Khổ và thời lượng ----
kho: [9x16]                  # 9x16 | 1x1 | 16x9, ghi nhiều khổ nếu cần
thoi_luong: 25               # giây, mục tiêu; D03/D05 ghi "theo-goc"

# ---- Nguồn: chỉ những file này, không lấy file khác ----
nguon:
  footage: []                # clip quay thật: đường dẫn
  giong: null                # file giọng đọc hoặc video người nói
  kho_cu: []                 # D02: mã video đã đăng + giây dùng
  anh_san_pham: []           # ảnh bao bì gốc đã tách nền, theo brand/assets/asset-index.csv
  tai_lieu: []               # DocScan: ảnh chứng nhận, giấy tờ đã có thật

# ---- Thương hiệu: lấy từ brand/design-guide.md, không tự chọn ----
thuong_hieu:
  mau_nhan: ""               # mã HEX
  font_lon: ""
  font_nho: ""
  logo: brand/logo/logo-standard.png
  giong_van: ""              # 3–4 tính từ, theo rules.md

phong_cach: null             # D05/D07: tên phong cách trong video-production.md
nhac:
  file: null                 # nhạc có giấy phép
  ha_khi_noi: true
phu_de:
  co: true
  mau: tu-dong               # tu-dong | muc (nền giấy) | trang
  nhan_tu_khoa: true

# ---- Các nhịp: mỗi dòng một nhịp, khớp kịch bản 5 cột ----
nhip:
  - tu: 0.0
    den: 3.0
    loi: "Dán ở đâu mới đúng?"       # lời đã duyệt, giữ nguyên chữ
    chu: "DÁN Ở ĐÂU MỚI ĐÚNG?"       # chữ trên màn hình
    hinh: camera                      # camera | footage | khoi | hoat-hinh | 3d | anh-san-pham
    khoi: null                        # tên khối + tham số, ví dụ {ten: ProcessSteps, buoc: [...]}
    nguon_so: null                    # con số trên màn: file + dòng
  - tu: 3.0
    den: 6.0
    loi: ""
    chu: "❌ Dán thẳng lên da"
    hinh: khoi
    khoi: {ten: CompareSplit, trai: "❌ Lên da", phai: "✅ Lên lớp áo"}

# ---- Bắt buộc và cấm (chép từ phần A của phiếu và rules.md) ----
bat_buoc: []                 # ví dụ câu lưu ý bắt buộc, giây phải xuất hiện
khong_duoc: []

# ---- Agent tự kiểm trước khi nộp ----
kiem:
  - vung-an-toan             # chữ không vào 250px trên, 400px dưới
  - dau-tieng-viet           # ảnh khung hình cỡ thật ở mọi chữ lớn
  - tu-cam                   # quét phụ đề và chữ trên màn theo rules.md
  - giong-dung-nguoi         # D01/D02: không có giọng người nhắc, người khác
  - san-pham-that            # bao bì là footage hoặc ảnh gốc
  - nhan-ban-nhap

# ---- Đầu ra ----
xuat: [mp4, srt, anh-kiem]   # thêm capcut, ban-sach (D08), 1x1 nếu cần
nhan_ban_nhap: "BẢN NHÁP — CHƯA DUYỆT"
nhan_ai: false               # true nếu có cảnh hoặc giọng do AI tạo trông như thật
can_nguoi_kiem: []           # agent ghi: chỗ cần người nghe lại, nhìn lại, quyết định
```

## Quy ước

- **`loi`** là nguyên văn đã duyệt ở phần B hoặc D của phiếu. Agent không sửa chữ nào. Lời cần sửa thì trả về Project AI.
- **`nhip`** phủ kín thời lượng, không hở, không chồng. D03 và D05 có thể để agent tự chia nhịp theo lời, rồi ghi lại vào spec khi nộp.
- **`khoi`** chỉ dùng tên trong bảng "Khối đồ hoạ dùng chung" của [video-production.md](../video-production.md). Cần khối mới thì ghi `ten: MOI` kèm mô tả, để người duyệt biết.
- **`can_nguoi_kiem`** không được để trống nếu agent có đánh dấu bất kỳ điểm nào (giọng nghi ngờ, số chưa có nguồn, hình méo).
