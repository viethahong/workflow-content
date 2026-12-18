# 9 kiểu dựng video D01–D09

V01–V10 ([video.md](video.md)) trả lời câu hỏi **video nói gì, quay cảnh gì**. D01–D09 trả lời câu hỏi **AI làm ra video đó bằng cách nào**: dựng footage thật, hoạt hình hoá, motion graphic hay phim ngang.

Hai mã ghép với nhau trong phiếu ấn phẩm, ví dụ `B11 + V10 + D01`: trả lời bình luận, quay người nói thật, AI dựng kiểu creator. Một số kiểu dựng (D06, D07, D08) không cần quay, vì cả video là đồ hoạ.

Bộ này **trung lập với thương hiệu**. Màu, font, logo, giọng và từ cấm lấy từ `brand/design-guide.md` và [docs/rules.md](../docs/rules.md) của repo đang dùng. Muốn áp cho thương hiệu khác thì thay hai nguồn đó, giữ nguyên file này.

## Ai làm phần nào

Video dựng bằng AI chia cho 3 tầng. Mỗi tầng chỉ làm phần của mình và bàn giao bằng **spec dựng** ([forms/production-spec.md](forms/production-spec.md)).

| Tầng | Ai | Làm | Không làm |
|---|---|---|---|
| 1 · Lên kế hoạch | Project AI (Claude hoặc ChatGPT Projects) | Chọn kiểu D, viết kịch bản theo V, viết spec dựng (từng nhịp: giây, lời, chữ, hình, khối đồ hoạ) | Không render được video |
| 2 · Thực thi | Agent có quyền chạy lệnh trên máy (Claude Code, Codex CLI…), cài skill [video-production](../skills/video-production/SKILL.md) | Đọc spec, xử lý file, dựng, tự kiểm bằng ảnh chụp khung hình, xuất bản nháp | Không sửa lời đã duyệt, không ghi READY |
| 3 · Người | Người làm video, người duyệt | Quay, nghe lại giọng, chỉnh tay (CapCut), duyệt 8 tiêu chí | |

Model cho từng tầng: [docs/models.md](../docs/models.md).

## Bảng chọn nhanh

| Mã | Tên | Khổ | Cần quay? | Đầu vào chính | Ghép tốt với | Tầng 2 cần |
|---|---|---|---|---|---|---|
| D01 | Dựng creator cho video nói | 9:16 | Có | Clip người nói | V01, V03, V06, V08, V10 | Chép lời, cắt, tách nền người |
| D02 | Ghép lại từ kho video đã đăng | 9:16 | Không | Kho video cũ có lời thoại | V03, V10 | Tách giọng và nhạc, chép lời |
| D03 | Hoạt hình nét vẽ cả video | 9:16 | Có (1 clip nói) | Video người nói | V04, V06, V10 | Chép lời theo từ, dò mặt |
| D04 | Chèn đoạn hoạt hình nét vẽ | 9:16 | Có | Bản dựng D01 | mọi V có lời nói | Như D03 |
| D05 | Đổi phong cách hình | 9:16 | Có (1 clip nói) | Video nói + tên phong cách | V04, V05, V09 | Như D03 |
| D06 | Motion graphic giải thích có giọng đọc | 9:16 và 1:1 | Không | Kịch bản + giọng đọc | V04, V08, V10 | Dựng đồ hoạ bằng code |
| D07 | Teaser 15 giây theo phách nhạc | 9:16 | Không | Ý tưởng một câu + nhạc | V02, V07, V09 | Dựng đồ hoạ bằng code |
| D08 | Mô hình 3D không gian | 9:16 hoặc 16:9 | Không | Mặt bằng, ảnh tham chiếu | V08 | Dựng 3D bằng code |
| D09 | Phim ngang giới thiệu doanh nghiệp | 16:9 | Dùng kho footage | Giọng đọc + kho footage | (không theo V) | Chép lời, dựng đồ hoạ, khớp mốc |

## Quy tắc chung cho mọi kiểu dựng

- **Sản phẩm luôn là hình thật.** Bao bì xuất hiện bằng footage thật hoặc ảnh bao bì gốc đã tách nền (`brand/assets/asset-index.csv`). Không để AI vẽ lại, dựng 3D hay tạo mới bao bì, logo, chữ trên bao bì. Trong hoạt hình, sản phẩm được vẽ cách điệu thì không ghi tên hay chữ lên đó.
- **Quy tắc của thương hiệu vẫn áp dụng.** Câu bắt buộc, cảnh cấm và từ cấm trong [docs/rules.md](../docs/rules.md) áp dụng như với video quay.
- **Lời đã duyệt giữ nguyên.** Agent không tự cắt hay viết lại câu đã duyệt ở phần B và D của phiếu. Thấy câu có vấn đề thì ghi vào phần cần kiểm, để người quyết.
- **Không đặt lời vào miệng người khác.** Giọng của một người chỉ nói những gì người đó đã nói. Giọng tổng hợp hoặc nhân bản phải có đồng ý bằng văn bản của người được nhân bản, và video phải gắn nhãn nội dung AI.
- **Bản nháp có nhãn.** Video ở trạng thái NHÁP hoặc CHỜ DUYỆT mang nhãn góc "BẢN NHÁP — CHƯA DUYỆT" cho đến khi được READY. Agent không ghi READY.
- **Vùng an toàn 9:16.** Chữ cách mép trên 250px và mép dưới 400px, tối đa 8 chữ một dòng, giống [video.md](video.md).
- **Màu, font, logo** chỉ lấy từ `brand/design-guide.md`. Dùng một màu nhấn, một font chữ lớn, một font chữ nhỏ.
- **Nhạc** chỉ dùng thư viện nhạc thương mại của nền tảng hoặc nhạc có giấy phép. Nhạc lẫn trong video cũ không dùng lại.

---

## D01 · Dựng creator cho video nói · 15–90s

**Dùng khi:** có clip người nói trước máy (host, nhân viên, khách hàng thật) và cần ra video kiểu creator: nhanh, chữ động, có đồ hoạ minh hoạ.

| Bước | Việc | Tầng |
|---|---|---|
| 1 | Chép lời theo từng từ, có mốc thời gian | 2 |
| 2 | **Lọc giọng không phải của người nói:** người nhắc lời ngoài khung hình, câu quay lặp, câu nói vấp. Người nhắc thường nhỏ tiếng hơn hẳn, nên đo độ lớn từng đoạn 0,05–0,1 giây và bỏ đoạn nhỏ. Chép lại từng đoạn giữ lại để bắt câu lặp mà lần chép đầu đã gộp | 2, người nghe lại mọi chỗ bị đánh dấu |
| 3 | Đề xuất 3 phương án Hook (A/B/C), chấm thang 100 điểm, người chọn | 1 hoặc 2 |
| 4 | Jump-cut kèm punch-in (phóng 1,1–1,2 lần ở cảnh sau mỗi cú cắt). Đặt điểm cắt vào chỗ lặng nhất gần đó. Cân lại âm lượng từng đoạn | 2 |
| 5 | Chữ từ khoá động và phụ đề. Chip nhỏ cho tên, chức danh, địa điểm | 2 |
| 6 | Chèn B-roll: ưu tiên footage thật, không có thì dùng khối đồ hoạ theo chủ đề (bảng "Chủ đề → khối" bên dưới) | 2 |
| 7 | Tách nền người để chữ lớn nằm sau người, hoặc cắt người đặt lên cảnh nền | 2 |
| 8 | Nhạc tự hạ khi có giọng nói | 2 |
| 9 | Tự kiểm: ảnh chụp khung hình ở mọi điểm cắt và mọi nhịp đồ hoạ, quét từ cấm trong phụ đề | 2 |
| 10 | Nếu cần, xuất project CapCut: mỗi lớp một track, phụ đề thành clip chữ, để editor chỉnh tay | 2, người chỉnh |

**Đầu ra:** MP4, SRT, ảnh kiểm (contact sheet), project CapCut nếu cần.
**Kiểm riêng:**
- Không câu nào là giọng người nhắc.
- Không đặt đồ hoạ full màn hình che mặt người ở câu cảm xúc.
- Chữ sau người không bị đầu che mất.
- Chữ lớn tối đa 2 dòng.

## D02 · Ghép lại từ kho video đã đăng · 30–60s

**Dùng khi:** cần video mới cho một chủ đề nhưng chưa quay được, trong khi kho video đã đăng đã có sẵn những câu nói phù hợp.

| Bước | Việc | Tầng |
|---|---|---|
| 1 | Kho cần có: video gốc, lời thoại chép sẵn, ghi chú từng video (nội dung chính, đoạn footage sạch không chữ) | 2 (làm một lần) |
| 2 | Tìm câu theo chủ đề, ghi nguồn từng câu (mã video, giây bắt đầu, giây kết thúc) | 1 hoặc 2 |
| 3 | **Kiểm ai đang nói.** Không mặc định mọi câu là của người phát ngôn chính. Người phải nghe lại các câu được chọn | Người |
| 4 | Tách giọng khỏi nhạc nền của video cũ (mô hình tách nguồn âm thanh như Demucs). Không tách thì nhạc sẽ giật ở mỗi chỗ ghép | 2 |
| 5 | Ghép lời theo danh sách cắt, đặt hình (footage sạch, cảnh 3D D08, khối đồ hoạ), rồi đi tiếp như D01 từ bước 5 | 2 |

**Đầu ra:** như D01, kèm bảng nguồn từng câu.
**Kiểm riêng:**
- Giữ nguyên lời đã đăng, không cắt câu giữa chừng làm đổi nghĩa.
- Không ghép hai câu thành một ý mà người nói chưa từng nói.

## D03 · Hoạt hình nét vẽ cả video · giữ nguyên thời lượng gốc

**Dùng khi:** video nói dài, nhiều ý trừu tượng, footage thật không minh hoạ được.

**Hình ảnh:**
- Nền giấy kem, nét mực hơi rung như vẽ tay, mảng màu nhấn của thương hiệu.
- Mỗi ý nói có một hình vẽ minh hoạ đúng ý đó.
- Người nói thu vào ô tròn ở góc, ô tròn tự bám theo mặt.
- Giữ tiếng gốc và thời lượng gốc.

| Bước | Việc | Tầng |
|---|---|---|
| 1 | Chép lời theo từ. Chia thành cảnh, mỗi cảnh một ý | 2 |
| 2 | Viết danh sách cảnh: ý → hình vẽ → chữ khoá. Hình lấy từ kho đồ vật vẽ sẵn (nhà xưởng, xe giao hàng, lịch, điện thoại có bình luận, heo đất, dây chuyền, mặt người gật gù…), thiếu thì vẽ thêm | 1 hoặc 2 |
| 3 | Dò mặt người nói theo từng khung hình để ô tròn bám theo | 2 |
| 4 | Dựng: hình hiện dần như đang được vẽ, chữ khoá xuất hiện đúng lúc từ đó được nói | 2 |
| 5 | Phụ đề màu mực. Phụ đề trắng không đọc được trên nền giấy | 2 |

**Đầu ra:** MP4 cùng thời lượng với video gốc, ảnh kiểm từng cảnh.
**Kiểm riêng:**
- Hình minh hoạ đúng nghĩa câu đang nói, không thêm ý mới.
- Ô tròn không che chữ khoá.

## D04 · Chèn đoạn hoạt hình nét vẽ · 3–6s mỗi đoạn

**Dùng khi:** bản dựng D01 có đoạn chỉ thấy mặt người, trong khi lời đang nói về một khái niệm (quy trình, so sánh, con số).

**Cách làm:**
- Dùng cùng bộ hình của D03, chèn 1–3 đoạn vào bản D01.
- Canh mép đoạn chèn đúng mép câu.
- Không chèn trùng đoạn đang có chữ sau người hay cảnh nền.
- Trong khoảng chèn, tắt phụ đề trắng của bản dựng chính.

## D05 · Đổi phong cách hình · giữ nguyên thời lượng gốc

**Dùng khi:** muốn làm mới một video nói bằng một chất liệu hình khác. Cách làm như D03, chỉ đổi phong cách vẽ.

| Phong cách | Hợp với |
|---|---|
| Bút sáp sách tranh | Gia đình, trẻ em, góc nhìn ngây thơ |
| Pixel game 8-bit | Giới trẻ, thử thách, xếp hạng |
| Rối bóng | Kể chuyện nguồn gốc, truyền thống |
| Gạch đồ chơi lắp ghép | Dựng nhà xưởng, xe tải, cửa hàng |
| Risograph 2–3 mực | Trẻ trung, kiểu poster |
| Blueprint (bản vẽ kỹ thuật) | Cấu tạo sản phẩm, dây chuyền |

Thêm phong cách khác: xem mục "Thư viện phong cách" ở cuối file.

## D06 · Motion graphic giải thích có giọng đọc · 30–60s

**Dùng khi:** cần giải thích thành phần, cách dùng, quy trình hoặc chính sách, và cần **bản nháp để gửi người có thẩm quyền duyệt** trước khi làm bản cuối.

| Bước | Việc | Tầng |
|---|---|---|
| 1 | Viết kịch bản và lời đọc theo phiếu. Mỗi con số ghi nguồn (file, dòng) | 1 |
| 2 | **Gom toàn bộ chữ trên màn hình và lời đọc vào một file nội dung.** File cảnh không chứa chữ cứng, nên sửa chữ không phải dựng lại cảnh. Dòng chưa xác nhận ghi `[cần xác minh: ai xác nhận]` | 1 viết, 2 tạo file |
| 3 | Thu giọng đọc (người thật hoặc giọng tổng hợp có gắn nhãn AI), hoặc dựng trước bằng lời tạm | Người hoặc 2 |
| 4 | Dựng các cảnh từ khối đồ hoạ, đặt nhãn "BẢN NHÁP — CHƯA DUYỆT" | 2 |
| 5 | Xuất 9:16 và 1:1, kèm SRT, file lời đọc và checklist duyệt liệt kê từng claim cần ai ký | 2 |

**Đầu ra:** 2 MP4, SRT, file lời đọc, checklist duyệt.
**Kiểm riêng:** mỗi claim trên màn hình phải có dòng tương ứng trong bảng sản phẩm, hoặc mang nhãn `[CHỜ DUYỆT]`.

## D07 · Teaser 15 giây theo phách nhạc · 15s

**Dùng khi:** teaser chiến dịch, ra mắt sản phẩm, big idea. Mọi hình vẽ bằng vector trong code, không cần ảnh. Mỗi phách nhạc là một sự kiện hình.

**Khung 4 nhịp:**

| Giây | Nhịp | Ví dụ khung |
|---|---|---|
| 0–2,5 | Hỏi | Ô tìm kiếm gõ một câu hỏi đời thường, nút gửi nở thành màn màu thương hiệu |
| 2,5–5,5 | Bối cảnh | Chữ to thay nhau trồi lên theo phách: các hoàn cảnh của khách hàng |
| 5,5–10 | Khoảnh khắc | Sản phẩm hoặc biểu tượng của nó rơi vào khung theo phách. Chữ cảm xúc khổng lồ nằm sau |
| 10–15 | Kêu gọi | Câu chủ đề chiến dịch, tag bật quanh sản phẩm (@bạn thân, @cả nhà…), logo |

**Kiểm riêng:**
- Mỗi cú chuyển hình rơi đúng phách.
- Chữ đọc kịp: mỗi cụm hiển thị ít nhất 0,6 giây.
- Logo dùng file gốc, không vẽ lại.

## D08 · Mô hình 3D không gian · 20–60s

**Dùng khi:** cần cho khách "đi một vòng" quanh nhà xưởng, cửa hàng hay kho mà không quay được, hoặc cần cảnh nền 3D cho D02 và D06.

**Cách làm:**
- Dựng mô hình 3D bằng code từ mặt bằng thật (bản vẽ CAD hoặc kích thước đo) và ảnh tham chiếu.
- Máy quay bay theo lộ trình, chữ và lời chồng lên.
- Luôn xuất thêm một **bản sạch không chữ** để làm nền cho video khác.

**Kiểm riêng:**
- 3D chỉ dùng cho không gian, không thay bao bì thật. Bao bì dựng 3D (mockup) sẽ bị trả lại ở tiêu chí 4.
- Tỉ lệ khớp mặt bằng thật, không phóng đại quy mô.

## D09 · Phim ngang giới thiệu doanh nghiệp · 16:9 · 1–3 phút

**Dùng khi:** phim cho sự kiện, đối tác, hội nghị, tuyển dụng. Đầu vào là giọng đọc đã chốt và kho footage.

| Bước | Việc | Tầng |
|---|---|---|
| 1 | Lập danh mục footage: ảnh tờ liên hoàn (contact sheet) đánh số từng clip, ghi bối cảnh | 2 |
| 2 | Chép lời giọng đọc theo từ, chia đoạn | 2 |
| 3 | Viết danh sách cảnh: đoạn lời → clip (số) → điểm vào. Chọn điểm vào theo mốc chuyển cảnh thật của clip (dò bằng thay đổi khung hình), không theo ảnh cách đều | 1 hoặc 2 |
| 4 | Dựng các cảnh đồ hoạ có sẵn: bản đồ mạng lưới, giải thưởng (ảnh thật), báo chí nhắc đến (ảnh chụp bài), đám đông khách hàng (ghép 3 clip dọc thành một khung ngang), chip ngày và địa điểm | 2 |
| 5 | **Đổi giọng đọc không phải dời tay từng mốc:** so khớp từ giữa lời cũ và lời mới, sinh bảng ánh xạ thời gian, mọi mốc hình tự dời theo | 2 |
| 6 | **Sửa một câu:** tách giọng và nhạc, ghép câu thu mới (cân âm lượng và tốc độ cho khớp), nối nhạc bằng crossfade | 2 |

**Đầu ra:** MP4 16:9, SRT, danh sách cảnh có số clip.
**Kiểm riêng:**
- Bản đồ Việt Nam luôn có Hoàng Sa và Trường Sa. Dữ liệu bản đồ thế giới mở thường thiếu hai quần đảo này, phải tự thêm.
- Con số trong phim (năm thành lập, quy mô, giải thưởng) khớp nguồn đã duyệt.

---

## Khối đồ hoạ dùng chung

Agent dựng sẵn các khối này một lần theo màu và font của thương hiệu, rồi dùng lại ở D01, D02, D04, D06, D09. Trong spec dựng, khối được gọi bằng tên dưới đây kèm tham số.

| Khối | Công dụng | Tham số chính |
|---|---|---|
| `MapRoute` | Đường đi trên bản đồ, từ nơi A đến nơi B | điểm đi, điểm đến, nhãn |
| `CompareSplit` | So sánh hai bên | nhãn trái, nhãn phải, hình |
| `ProcessSteps` | Các bước quy trình hiện lần lượt | danh sách bước |
| `ProductPop` | Sản phẩm bật lên từ ảnh bao bì gốc đã tách nền | file ảnh, tên, giá (nếu có) |
| `KeyStat` | Một con số lớn | số, đơn vị, nguồn |
| `ProofCounter` | Bộ đếm chạy đến một con số | số, nhãn |
| `ListReveal` | Danh sách hiện dần | các dòng |
| `BehindTitle` | Chữ lớn nằm sau người | chữ, vị trí |
| `BrandBG` · `SceneBG` | Nền màu thương hiệu, hoặc cảnh nền có người được cắt ra đặt lên | chữ nền, cỡ chữ, vị trí |
| `DocScan` | Vệt sáng quét qua tài liệu thật (chứng nhận, hoá đơn) | ảnh tài liệu |
| `FreezeCircle` | Dừng hình và khoanh tròn một chi tiết | giây dừng, toạ độ |
| `MarkerTitle` | Gạch chân bằng bút dạ dưới cụm chữ | chữ |

### Chủ đề → khối

| Khi lời đang nói về | Dùng khối |
|---|---|
| Nguồn gốc, đường đi của nguyên liệu, mạng lưới giao hàng | `MapRoute` |
| Trước/sau, loại A với loại B (không dùng cho hình ảnh cơ thể trước/sau) | `CompareSplit` |
| Cách làm, cách dùng, quy trình | `ProcessSteps` |
| Tên sản phẩm, giá, combo | `ProductPop` |
| Một con số đã duyệt | `KeyStat` hoặc `ProofCounter` |
| Giấy tờ, chứng nhận đã có thật | `DocScan` |
| Chi tiết cần chỉ vào trong footage | `FreezeCircle` |
| Câu chốt, khẩu hiệu | `BehindTitle` hoặc `MarkerTitle` |

Câu mang cảm xúc (xin lỗi, cảm ơn, kể chuyện riêng) để nguyên mặt người, không chèn khối.

## Thư viện phong cách

Ngoài 6 phong cách ở D05, các phong cách sau hợp với nội dung giải trí đại chúng. Phong cách nào cũng mô tả được bằng một đoạn STYLE ngắn: chất liệu, bảng màu, kiểu chuyển cảnh, nhịp, chữ. Tham khảo thư viện mở Lemo-Opuscar (giấy phép MIT), gồm 51 phong cách đầy đủ và 98 prompt ngắn.

| Phong cách | Hợp với |
|---|---|
| Gameshow vector phẳng | Biến ưu đãi thành trò chơi, minigame |
| Chuỗi trò chơi 5 giây (microgame) | Thử thách viral |
| Hoạt hình rubber-hose thập niên 1930 | Biến sản phẩm thành nhân vật hoạt hình |
| Sitcom hoạt hình | Tiểu phẩm nhiều nhân vật (hợp V09) |
| Phim câm 1920 có thẻ chữ | Gag hài ngắn |
| Sách pop-up giấy | Kể chuyện thương hiệu, gia đình |
| Tilt-shift thu nhỏ | Nhà xưởng, xe giao hàng trông như mô hình đồ chơi |
| Isometric infographic | Hành trình từ nguyên liệu đến tay khách |
| Giấy cắt đỏ | Tết Nguyên đán (kiểm quy tắc mùa của thương hiệu) |
| Hộp đèn giấy cắt | Trung thu, quà biếu |
| Album Polaroid gia đình | Gia đình, bạn bè, kỷ niệm |
| Poster in lụa, risograph | Poster chiến dịch, sự kiện |

**Nên tránh với nội dung thương mại:** các phong cách gợi điều tra hay phòng thí nghiệm (hồ sơ vụ án, kính hiển vi, bàn đèn lưu trữ, máy đọc vi phim). Chúng dễ khiến người xem liên tưởng đến sự cố.

## Bẫy kỹ thuật đã gặp

| Bẫy | Cách tránh |
|---|---|
| Font chữ hoa đậm, hẹp đặt trong khung `overflow: hidden` bị cắt mất dấu tiếng Việt (Ể, Ộ, Ữ) | Chừa khoảng trống phía trên chữ. Kiểm bằng ảnh khung hình cỡ thật, vì ảnh thu nhỏ dễ nhìn nhầm |
| Mô hình chép lời bịa câu ở đoạn im lặng hoặc mất tiếng | Kiểm độ dài âm thanh so với hình trước khi chép lời. Chép lại riêng những đoạn nghi ngờ |
| Thư mục đồng bộ đám mây (iCloud, Drive) đẩy file lên mây, khiến render bị treo | Render trong thư mục cục bộ, xong mới chép file ra |
| Render quá nhiều luồng song song bị hết thời gian chờ | Giảm số luồng (khoảng 4), tăng thời gian chờ mỗi khung hình |
| Clip mạng xã hội cắt cảnh rất nhanh, chọn điểm vào theo ảnh cách 2 giây bị lệch | Dò mốc chuyển cảnh bằng chênh lệch khung hình |
| Giấy phép công cụ. Ví dụ Remotion chỉ miễn phí cho cá nhân và tổ chức nhỏ (đến 3 người) | Kiểm giấy phép trước khi dùng cho doanh nghiệp. Không dùng mã nguồn có giấy phép phi thương mại (NonCommercial) |
