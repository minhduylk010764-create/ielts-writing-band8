---
name: tu-vung-writing-band-8
description: Từ một danh sách từ vựng theo chủ đề, soạn chuỗi bài tập HTML theo ngày (scaffolding, ôn giãn cách, ~30 phút/file) giúp học viên Writing Task 2 band 7–7.5 nạp và dùng tự nhiên từ vựng + cấu trúc nâng cao để lên 8–8.5.
---

# Bộ quy tắc: Bài tập nạp từ vựng Writing Task 2 cho band 7–7.5 → 8–8.5

Giáo viên chỉ đưa **một danh sách từ vựng theo chủ đề**. Skill tự làm phần còn lại: phân tích từng từ, chia chu kỳ, lên lịch ôn giãn cách, soạn bài tập từ dễ đến khó, rồi xuất **mỗi ngày học một file HTML độc lập**, mỗi file khoảng 30 phút.

Trước khi soạn, đọc các file sau trong thư mục của skill này (nơi chứa SKILL.md):
- `references/pedagogy.md` — các nguyên tắc nghiên cứu đằng sau mọi quyết định bên dưới. Đọc một lần mỗi phiên.
- `references/exercise-types.md` — cấu trúc JSON của từng dạng bài và blueprint 4 buổi. **Bắt buộc đọc** trước khi viết JSON.
- `references/structures.md` — kho cấu trúc nâng cao để chọn cấu trúc đi kèm từ vựng.
- `assets/template.html` — khung HTML dùng chung. Không viết HTML bằng tay: chỉ viết dữ liệu JSON rồi chạy `scripts/build.py`.
- `examples/environment/b1.json` … `b4.json` — một chu kỳ mẫu hoàn chỉnh (8 từ, chủ đề Environment) đã qua kiểm tra. Hãy đọc ít nhất một file trước khi viết, để bám đúng độ dài, độ sâu giải thích và mức độ khó tăng dần. **Không sao chép câu của ví dụ** vào bộ bài mới.

## 1. Đối tượng và đích đến

- Học viên đã ở Writing band 7–7.5, nhắm 8–8.5, viết **Task 2**.
- Theo band descriptors công khai của IELTS (bản cập nhật 5/2023), khác biệt giữa band 7 và 8 ở Lexical Resource **không nằm ở việc dùng từ hiếm hơn**. Nó nằm ở chỗ dùng từ **chính xác, linh hoạt, đúng collocation, đúng register**, có từ ít phổ biến nhưng dùng khéo, và lỗi chọn từ chỉ thỉnh thoảng mới có. Ở GRA, band 8 dùng đa dạng cấu trúc một cách linh hoạt và phần lớn câu không có lỗi.
- Hệ quả cho thiết kế: mỗi bài tập phải dạy cả **cách dùng** (collocation, khung ngữ pháp đi kèm, sắc thái, register, khi nào *không* nên dùng), không chỉ nghĩa. Bài tập nào chỉ kiểm tra nghĩa thì chỉ được xuất hiện ở Buổi 1.
- Lỗi thường gặp nhất của học viên 7.0 khi cố lên 8 là **nhồi từ "kêu"** (lexical showing-off): dùng sai collocation, sai sắc thái, hoặc dồn quá nhiều từ vào một câu. Bộ bài phải luyện cả kỹ năng kiềm chế này.

## 2. Input và output

**Input:** danh sách từ hoặc cụm từ (lexical item). Có thể có hoặc không có tên chủ đề. Nếu không có, tự suy ra chủ đề Task 2 từ danh sách.

Tùy chọn, chỉ dùng nếu giáo viên đưa: lịch lớp cố định (ví dụ "học thứ 2-4-6"), tên học viên hoặc lớp, danh sách từ của chu kỳ trước (để ôn xen kẽ).

**Output:**
- Mỗi ngày học một file `.html`, tự chứa toàn bộ, mở offline được, gửi qua Zalo hoặc email được.
- Một bảng lịch học ngắn trong câu trả lời: file nào làm vào ngày nào.
- Tên file: `<Chủ đề> - Buổi <n> - Ngày <d>.html`. Chỉ dùng chữ cái (kể cả tiếng Việt), số, khoảng trắng và `. _ -`.

Làm từ đầu đến cuối mà **không dừng lại hỏi**. Chỉ hỏi khi danh sách thật sự không đọc được.

## 3. Quy trình

### Bước 1 — Phân tích từng mục từ (lexical profile)

Với mỗi mục, xác định:
1. **Dạng chuẩn và từ loại.** Sửa lỗi chính tả trong danh sách và ghi chú lại cho giáo viên. Nếu là cụm, giữ nguyên cụm làm một đơn vị.
2. **Nghĩa dùng trong Task 2.** Có định nghĩa tiếng Anh ngắn và nghĩa tiếng Việt sát ngữ cảnh. Không dùng nghĩa từ điển chung chung.
3. **2–4 collocation thật sự phổ biến trong văn học thuật.** Chỉ ghi collocation mà bạn chắc chắn tự nhiên. Không bịa. Nếu không chắc, bỏ ra.
4. **Khung ngữ pháp (colligation).** Giới từ, tân ngữ, mệnh đề đi kèm. Ví dụ: *detrimental **to** sth*; *incentivise sb **to** do sth*.
5. **Register và sắc thái.** Trang trọng hay trung tính; mang nghĩa tích cực, tiêu cực hay trung lập; mạnh hay nhẹ hơn từ gần nghĩa.
6. **Bẫy cho người Việt.** Đó là lỗi chuyển di từ tiếng Việt, collocation "dịch thẳng", hoặc dùng sai đối tượng. Phải có một câu sai và một câu sửa.
7. **Từ gần nghĩa cần phân biệt** (1–2 từ) và **họ từ** (dạng danh từ, tính từ, trạng từ dùng được trong Task 2).
8. **Gắn cờ** mục không hợp Task 2: quá khẩu ngữ, thành ngữ sáo mòn kiểu *a double-edged sword*, hoặc sai register. Vẫn dạy, nhưng thẻ từ phải ghi rõ nên dùng thế nào hoặc nên thay bằng gì. Báo giáo viên trong câu trả lời cuối.

### Bước 2 — Chia chu kỳ và lên lịch

- **Cỡ một chu kỳ: 8–12 mục.** Đây là mức tải nhận thức phù hợp với 30 phút có truy xuất nhiều lần.
  - Danh sách ≤ 12 mục: 1 chu kỳ.
  - Danh sách 13–24 mục: 2 chu kỳ, chia đều. Các mục cùng trường nghĩa hoặc dễ nhầm với nhau thì để **cùng chu kỳ**, để học viên được luyện phân biệt.
  - Danh sách > 24 mục: chia thành các chu kỳ 8–12 mục.
- **Số buổi mỗi chu kỳ:**
  - 7–12 mục: 4 buổi, vào các ngày tương đối **1 → 2 → 4 → 8** (khoảng cách tăng dần +1, +2, +4).
  - ≤ 6 mục: 3 buổi, vào ngày **1 → 3 → 7**. Buổi 2 và Buổi 3 trong blueprint gộp thành một buổi.
- **Nhiều chu kỳ:** chu kỳ sau bắt đầu 5 ngày sau chu kỳ trước (A: 1, 2, 4, 8; B: 6, 7, 9, 13; C: 11, 12, 14, 18…). Như vậy mỗi ngày chỉ có tối đa một file.
- **Ôn xen kẽ:** Buổi 3 và Buổi 4 của chu kỳ sau có thêm một phần "Ôn xen kẽ" ~3 phút, truy xuất 4–6 mục của chu kỳ trước. Phần này nằm trong giới hạn 30 phút, nên các phần khác phải rút bớt.
- Nếu giáo viên đưa lịch lớp cố định, xếp buổi vào ngày học gần nhất mà vẫn giữ thứ tự và khoảng cách tăng dần.

### Bước 3 — Thiết kế từng buổi theo blueprint

Theo đúng blueprint 4 buổi trong `references/exercise-types.md`, mục "Blueprint". Logic của chuỗi như sau:

| Buổi | Mục tiêu | Kiểu xử lý chính | Không được làm |
|---|---|---|---|
| 1 · Nạp có chủ đích | Nhận diện, gắn hình thức với nghĩa, truy xuất lần đầu | Đoán trước rồi xem đáp án, đọc đoạn mẫu, thẻ từ, nối nghĩa, chọn collocation, điền từ có gợi ý | Không bắt viết câu tự do với từ vừa gặp lần đầu (xem TOPRA trong pedagogy.md) |
| 2 · Củng cố cách dùng | Collocation, colligation, phân biệt từ gần nghĩa, họ từ, phát hiện lỗi | Truy xuất không gợi ý, đánh giá câu tự nhiên hay không, viết lại câu | Không lặp lại câu hoặc ngữ cảnh của Buổi 1 |
| 3 · Sản xuất có kiểm soát + cấu trúc | Ghép từ vựng vào cấu trúc nâng cao | Kết hợp câu, dịch ý Việt sang Anh, chọn phiên bản không nhồi từ, viết đoạn ngắn | Không đưa thêm từ mới ngoài danh sách |
| 4 · Tự động hóa và chuyển giao | Dùng đúng, nhanh, tự nhiên, ở chủ đề mới | Truy xuất xen kẽ tốc độ, chuyển sang chủ đề khác, viết đoạn thân bài có giới hạn thời gian, so với bài mẫu | Không hiện bài mẫu trước khi học viên viết xong |

**Ngân sách thời gian:** tổng `minutes` của các phần trong một file nằm trong khoảng **28–32**. Dùng ước lượng: câu trắc nghiệm hoặc nối ≈ 20–30 giây/câu, điền từ ≈ 30–40 giây, viết lại câu ≈ 1,5–2 phút, viết đoạn 150–200 từ ≈ 12–14 phút.

**Số lần gặp:** mỗi mục phải được **truy xuất ≥ 3 lần trong mỗi buổi**, đếm qua trường `item` của từng câu. Qua cả chu kỳ, mỗi mục được gặp ≥ 12 lần, trong đó số lần phải tự sản xuất (gõ ra, viết ra) tăng dần qua các buổi. `build.py` sẽ đếm và báo lỗi nếu thiếu.

**Cấu trúc nâng cao:** vì input chỉ có từ vựng, tự chọn **3–4 cấu trúc** trong `references/structures.md` mà các từ của chu kỳ "ngồi vừa" một cách tự nhiên. Ví dụ: một động từ chỉ nguyên nhân hợp với mệnh đề phân từ chỉ kết quả; một tính từ đánh giá hợp với câu chẻ hoặc đảo ngữ nhấn mạnh. Cấu trúc được giới thiệu ở Buổi 3 và được dùng lại ở Buổi 4. Không chọn cấu trúc làm câu gượng.

### Bước 4 — Viết nội dung: quy tắc chất lượng

**Tiếng Anh**
- Mọi câu mẫu và đáp án phải là tiếng Anh học thuật **tự nhiên ở mức band 8.5–9**, đúng giọng Task 2: lập luận, khái quát hóa, có hedging (*arguably, tend to, in many cases*). Không dùng giọng báo chí giật tít hay văn hoa mỹ.
- Ngữ cảnh luôn là ý tưởng Task 2 thật thuộc chủ đề: nguyên nhân, hệ quả, giải pháp, quan điểm, so sánh lợi hại. Mỗi câu mang **một ý dùng được trong bài viết thật**, để học viên vừa học từ vừa tích ý.
- **Mỗi câu chỉ nhắm một từ đích.** Riêng đoạn mẫu và bài viết thì có nhiều từ, nhưng mật độ phải tự nhiên: tối đa khoảng 1 từ đích cho mỗi 20–25 từ.
- Mỗi buổi dùng ngữ cảnh mới, không tái sử dụng câu của buổi trước. Như vậy học viên phải truy xuất từ trí nhớ chứ không nhận ra câu cũ.

**Câu hỏi và phương án nhiễu**
- Trắc nghiệm có đúng **một** đáp án đúng không thể tranh cãi. Phương án nhiễu phải hợp lý: collocation "dịch thẳng" kiểu người Việt, từ gần nghĩa sai sắc thái, sai giới từ. Không dùng phương án vô lý.
- Câu điền từ phải có ngữ cảnh đủ mạnh để chỉ một mục trong danh sách khớp. Liệt kê mọi dạng đúng chấp nhận được trong `answers`, gồm biến thể chia động từ và chính tả Anh/Mỹ (*incentivise/incentivize*).
- Câu "không tự nhiên" trong dạng judge phải là **lỗi thật mà học viên band 7 hay mắc**, không phải lỗi ngữ pháp sơ đẳng.
- Dạng viết lại hoặc dịch: `must_use` là regex bắt **gốc từ**, chấp nhận mọi dạng chia (ví dụ `exacerbat\w*`). `models` có 1–2 đáp án mẫu khác nhau, để học viên thấy có nhiều cách đúng.

**Giải thích (song ngữ, sâu)**
- Mọi câu có `explain_vi`, viết bằng tiếng Việt và giữ thuật ngữ tiếng Anh. Lời giải thích phải nói **vì sao** phương án này đúng và phương án kia sai về collocation, sắc thái hoặc register, không chỉ nói "đáp án là B".
- Hướng dẫn mỗi phần có cả `instructions_vi` và `instructions_en`. Câu `purpose_vi` (1 câu) cho học viên biết phần này luyện gì và vì sao. Học viên band cao học tốt hơn khi hiểu mục đích.
- Thẻ từ có đủ các trường: nghĩa, collocation, khung ngữ pháp, register, sắc thái, bẫy cho người Việt, câu sai và câu sửa, cách phân biệt với từ gần nghĩa.

**Giao diện theo chủ đề**
- Chọn `theme` trong bộ màu có sẵn sao cho hợp với chủ đề (danh sách trong exercise-types.md). Ví dụ: môi trường → `forest`, công nghệ → `ocean`, giáo dục → `indigo`, sức khỏe → `teal`, kinh tế → `amber`, văn hóa và du lịch → `terracotta`, tội phạm và pháp luật → `slate`, gia đình và xã hội → `plum`.
- Tiêu đề và câu mở đầu (`intro_vi`) gắn với chủ đề. Giao diện giữ tối giản.

### Bước 5 — Build và kiểm tra tự động

1. Viết mỗi buổi thành một file JSON trong thư mục làm việc, ví dụ `work/b1.json` … `work/b4.json`.
2. Chạy:
   ```bash
   python3 <thư-mục-skill>/scripts/build.py work/b1.json work/b2.json work/b3.json work/b4.json --outdir out
   ```
   Script kiểm tra cấu trúc JSON, đáp án trắc nghiệm, regex, tổng số phút, số lần truy xuất mỗi mục trong từng buổi và cộng dồn cả chu kỳ, rồi xuất các file HTML.
3. Có `ERROR` thì sửa JSON và chạy lại. `WARN` thì đọc và tự quyết có sửa hay không.

### Bước 6 — Tự soát trước khi giao

Đọc lại từng JSON với các câu hỏi sau, sửa nếu có câu trả lời "không":
- [ ] Mỗi câu trắc nghiệm và điền từ chỉ có đúng một đáp án hợp lý?
- [ ] Collocation nào cũng chắc chắn tự nhiên, không có collocation bịa?
- [ ] Không có câu nào dồn quá một từ đích (trừ đoạn mẫu và bài viết)?
- [ ] Buổi sau dùng ngữ cảnh mới, khó hơn buổi trước và ít gợi ý hơn?
- [ ] Buổi 1 không bắt viết câu tự do?
- [ ] Bài mẫu ở Buổi 4 chỉ hiện ra sau khi học viên bấm nộp?
- [ ] Tiếng Việt chính xác và tự nhiên, thuật ngữ nhất quán?
- [ ] Tổng thời gian mỗi file nằm trong 28–32 phút?

Nếu có công cụ trình duyệt hoặc Playwright, mở thử một file và chụp màn hình để chắc chắn trang hiển thị đúng.

**Giao file:** gửi từng file HTML cho giáo viên (SendUserFile). Câu trả lời cuối gồm: bảng lịch học (Buổi, Ngày, file, nội dung chính), các mục đã gắn cờ hoặc đã sửa chính tả, và các cấu trúc đã chọn. Giữ ngắn gọn.

## 4. Luật cứng

1. Không bịa collocation, nghĩa hoặc ví dụ. Chỉ viết những gì chắc chắn đúng trong tiếng Anh học thuật.
2. Không thêm từ mới ngoài danh sách làm từ đích. Từ phụ trong câu phải ở mức học viên band 7 đã biết.
3. Mỗi file là một ngày, tự chứa toàn bộ, ~30 phút, đi từ nhận diện → truy xuất có gợi ý → truy xuất không gợi ý → sản xuất có kiểm soát → sản xuất tự do.
4. Mọi phần học viên tự viết đều vào báo cáo "Sao chép bài làm gửi thầy". Template đã làm sẵn việc này. Không bỏ trường `item` ở bất kỳ câu nào.
5. Không viết HTML hoặc JS riêng. Chỉ viết JSON theo đúng schema rồi build. Nếu một dạng bài cần tính năng mà template chưa có, chọn dạng gần nhất có sẵn.

## 5. Giao bài cho bộ luyện của Minh Duy (repo + Google Sheet)

Khi bài làm cho bộ tự luyện hằng ngày của thầy Minh Duy, thầy muốn mỗi lần làm xong HTML đều được đăng lên và ghi vào Sheet:
- Repo GitHub `minhduylk010764-create/ielts-writing-band8` (GitHub Pages). Dùng `tools/publish.py` trong repo để build, đặt file vào `lessons/` và cập nhật `data/schedule.json`. Sau đó commit và push.
- Google Sheet `1UNN1Va1yfIoiwFnm1lJVX5suvFbdQd6n-5UsBQB_yWY`, tab `Lịch luyện`: thêm một dòng cho mỗi buổi gồm ngày, deadline 23:30 và link `=HYPERLINK(url,"Mở bài")` (locale en_GB, dùng dấu phẩy).
- Quy trình chi tiết nằm trong `tools/DAILY.md` của repo.
