# Dạng bài, schema JSON và blueprint

Mỗi buổi là **một file JSON**. `scripts/build.py` kiểm tra file rồi chèn nó vào `assets/template.html`. Mọi chuỗi có thể chứa `[[...]]` để **tô sáng** từ đích (ví dụ `"Rising sea levels [[exacerbate]] flooding."`). Dùng `**...**` để in đậm.

## Khung chung

```json
{
  "meta": {
    "topic_en": "Environment",
    "topic_vi": "Môi trường",
    "cycle": "A",
    "total_cycles": 1,
    "session": 1,
    "total_sessions": 4,
    "day": 1,
    "title_en": "Noticing & first retrieval",
    "title_vi": "Nạp có chủ đích",
    "theme": "forest",
    "intro_vi": "1–2 câu: hôm nay học gì, vì sao.",
    "intro_en": "1 câu tiếng Anh tương ứng.",
    "items": [
      {"item": "exacerbate", "pattern": "exacerbat\\w*", "vi": "làm (vấn đề) trầm trọng thêm"}
    ],
    "review_items": []
  },
  "sections": [ ... ]
}
```

- `items`: các mục của chu kỳ, đủ ở **mọi** buổi. `pattern` là regex (không phân biệt hoa thường) bắt mọi dạng chia của mục, dùng để phát hiện từ trong bài viết. Với cụm từ, cho phép chen chữ, ví dụ `pressing\\s+(concern|issue|problem)s?`.
- `total_cycles` > 1 thì tên file có thêm chữ cái chu kỳ (`Topic A - Buổi 1 - Ngày 1.html`). Mỗi chu kỳ chạy `build.py` riêng.
- `review_items`: các mục của chu kỳ trước, có cùng định dạng. Chỉ có khi có phần ôn xen kẽ.
- `theme` là một trong: `forest`, `ocean`, `indigo`, `teal`, `amber`, `terracotta`, `slate`, `plum`.

Mọi section có các trường chung:

```json
{ "id": "s1", "type": "...", "title_vi": "...", "title_en": "...", "minutes": 4,
  "purpose_vi": "1 câu: luyện gì, vì sao.",
  "instructions_vi": "...", "instructions_en": "...",
  "shuffle": false }
```

`shuffle: true` thì engine trộn thứ tự câu mỗi lần mở trang (học xen kẽ). Phương án trắc nghiệm luôn được trộn.

Mỗi câu hỏi **bắt buộc** có trường `item` (đúng chuỗi `item` trong `meta.items` hoặc `review_items`). `build.py` dùng trường này để đếm số lần truy xuất.

## Các dạng bài

### `pretest` — Đoán trước (chỉ Buổi 1, không chấm điểm)
Học viên tự diễn đạt một ý tiếng Việt bằng vốn hiện có, rồi xem câu band 8 để thấy khoảng cách.
```json
"prompts": [
  {"item": "exacerbate", "vi": "Việc phá rừng làm cho lũ lụt ngày càng tệ hơn.",
   "model": "Deforestation has [[exacerbated]] flooding in many low-lying regions.",
   "note_vi": "Thay vì *make … worse*, band 8 dùng một động từ chính xác: *exacerbate + vấn đề*."}
]
```

### `model_text` — Đoạn mẫu có tô sáng
Một đoạn hoặc một bài Task 2 ngắn, band 8.5–9, chứa **mọi** mục của chu kỳ, mật độ tự nhiên. Có thể kèm câu hỏi chú ý (định dạng giống `mcq`).
```json
"question_en": "Some people believe ... To what extent do you agree?",
"paragraphs": ["... [[mitigate]] ...", "..."],
"questions": [ {"item": "...", "q": "...", "options": ["..."], "answer": 0, "explain_vi": "..."} ]
```

### `profiles` — Thẻ từ: đoán trước, lật sau
Thẻ hiện câu ví dụ trước. Học viên đoán nghĩa rồi bấm lật để xem đầy đủ.
```json
"cards": [
  {"item": "detrimental", "pos": "adj", "ipa": "/ˌdetrɪˈmentl/",
   "example": "Excessive screen time can be [[detrimental]] to children's sleep.",
   "en_def": "causing harm or damage",
   "vi": "gây hại, có hại (giọng trang trọng)",
   "collocations": ["detrimental effect/impact", "highly/potentially detrimental", "detrimental to health"],
   "pattern": "be detrimental **to** sth / sb",
   "register": "Trang trọng, học thuật",
   "connotation": "Tiêu cực, mạnh hơn *bad*, nhẹ hơn *devastating*",
   "pitfall_vi": "Người Việt hay dùng *detrimental for* (dịch từ 'có hại cho').",
   "wrong": "Fast food is detrimental for health.",
   "right": "Fast food is detrimental to health.",
   "contrast_vi": "*harmful* trung tính hơn; *detrimental* nhấn mạnh tác hại lâu dài.",
   "family": "detriment (n): to the detriment of sth"}
]
```

### `structures` — Thẻ cấu trúc (Buổi 3)
```json
"cards": [
  {"name_en": "Participle clause of result", "name_vi": "Mệnh đề phân từ chỉ kết quả",
   "form": "S + V …, thereby + V-ing …",
   "function_vi": "Nối nguyên nhân với hệ quả trong một câu gọn.",
   "example": "Factories release untreated waste into rivers, thereby [[depleting]] fish stocks.",
   "pitfall_vi": "Chủ ngữ ngầm của V-ing phải là chủ ngữ của mệnh đề trước."}
]
```

### `match` — Nối
```json
"left_label": "Item", "right_label": "Definition",
"pairs": [ {"item": "curb", "left": "curb", "right": "to limit or control something harmful"} ]
```
Mỗi dòng bên trái có một ô chọn chứa các phương án bên phải đã được trộn. Nên có 6–12 cặp.

### `mcq` — Trắc nghiệm (collocation, phân biệt từ gần nghĩa, chọn câu tự nhiên)
```json
"questions": [
  {"item": "mitigate", "q": "Governments should take steps to ___ the effects of climate change.",
   "options": ["mitigate", "reduce down", "lessen off", "relieve"],
   "answer": 0,
   "explain_vi": "Giải thích vì sao đúng và vì sao các phương án khác sai."}
]
```
`answer` là chỉ số (bắt đầu từ 0) trong mảng `options` gốc. Nên có 3–4 phương án.

### `gap` — Điền từ (gõ ra)
```json
"bank": false,
"questions": [
  {"item": "deplete", "text": "Intensive farming has severely ___ the soil of its nutrients.",
   "answers": ["depleted"], "hint": "d______", "explain_vi": "..."}
]
```
- `___` là chỗ trống (chỉ có một chỗ trống mỗi câu).
- `hint` là gợi ý hiện ra khi học viên bấm nút: chữ cái đầu, nghĩa tiếng Việt hoặc định nghĩa. Buổi 1 dùng chữ cái đầu, Buổi 2 dùng nghĩa, Buổi 3–4 để trống `""` (không có gợi ý).
- `bank: true` thì hiện ngân hàng từ phía trên. Chỉ dùng ở Buổi 1 nếu cần.

### `judge` — Tự nhiên hay không?
```json
"questions": [
  {"item": "curb", "sentence": "The government should curb down the use of plastic bags.",
   "natural": false,
   "fix": "The government should curb the use of plastic bags.",
   "explain_vi": "*curb* là ngoại động từ, không đi với *down* (khác với *cut down on*)."}
]
```
Nên có khoảng 40–60% câu tự nhiên, để học viên không đoán mò được.

### `rewrite` — Viết lại, dịch ý, ghép câu (tự kiểm tra rồi gửi thầy)
```json
"questions": [
  {"item": "incentivise",
   "source": "If companies get tax cuts, they will invest more in renewable energy.",
   "task_vi": "Viết lại câu, dùng *incentivise* với khung *incentivise sb to do sth*.",
   "must_use": [{"label": "incentivise", "pattern": "incentivi[sz]\\w*"},
                {"label": "… to + V", "pattern": "incentivi[sz]\\w*\\s+\\w+(\\s+\\w+){0,3}\\s+to\\s+\\w+"}],
   "models": ["Tax breaks could incentivise companies to invest more heavily in renewable energy."],
   "explain_vi": "..."}
]
```
Engine kiểm tra từng `must_use`. Sau đó hiện câu mẫu, và học viên tự đánh giá Đạt hoặc Chưa đạt. Toàn bộ câu viết của học viên được đưa vào báo cáo gửi thầy.

### `write` — Viết đoạn (Buổi 3 ngắn, Buổi 4 có bấm giờ)
```json
"task_en": "Write ONE body paragraph: ...",
"task_vi": "...",
"word_min": 150, "word_max": 200,
"timer_minutes": 12,
"target_min": 5,
"checklist": ["Mỗi từ đích được dùng đúng collocation", "Không có câu nào chứa quá 2 từ đích", "Có ít nhất 2 cấu trúc đã học"],
"model": "Đoạn mẫu có [[...]], chỉ hiện sau khi học viên bấm nộp.",
"model_note_vi": "Chỉ ra vì sao đoạn mẫu dùng từ tự nhiên."
```
Trong lúc học viên viết, các mục trong `meta.items` hiện thành chip và sáng lên khi được dùng. Bộ đếm từ và đồng hồ chạy theo thời gian thực.

### `reflect` — Tự đánh giá (cuối mỗi buổi)
Không cần trường riêng. Engine tự liệt kê `meta.items` với 3 mức: *Chưa nhớ* · *Nhớ nhưng chưa chắc cách dùng* · *Dùng được tự tin*.

---

## Blueprint 4 buổi (chu kỳ 7–12 mục)

Số câu ghi theo đơn vị **N = số mục của chu kỳ**. "1/mục" nghĩa là mỗi mục có 1 câu. Phút là ước lượng cho N = 8–10. Nếu N = 11–12, giảm số câu của các phần có dấu ✂.

### Buổi 1 — Ngày 1 · Nạp có chủ đích (Noticing → form–meaning → truy xuất có gợi ý)
| # | type | Nội dung | Số câu | Phút |
|---|---|---|---|---|
| 1 | `pretest` | Ý tiếng Việt → tự viết → so với câu band 8 | 3 mục tiêu biểu | 3 |
| 2 | `model_text` | Đoạn thân bài Task 2 (180–230 từ) chứa mọi mục, tô sáng. Có 2–3 câu hỏi chú ý về collocation hoặc nghĩa trong ngữ cảnh | 2–3 | 4 |
| 3 | `profiles` | Thẻ từ: đoán rồi lật | 1/mục | 8 |
| 4 | `match` | Mục ↔ định nghĩa tiếng Anh | 1/mục | 3 |
| 5 | `mcq` | Chọn collocation hoặc giới từ đúng (nhiễu bằng lỗi dịch thẳng) | 1/mục | 4 |
| 6 | `gap` | Điền từ, gợi ý chữ cái đầu, có chia dạng, ngữ cảnh mới | 1/mục | 5 |
| 7 | `reflect` | Tự đánh giá | — | 1 |
Không có `rewrite` hay `write` (TOPRA). Mỗi mục được truy xuất 3 lần (match, mcq, gap), cộng thêm các câu hỏi chú ý.

### Buổi 2 — Ngày 2 · Củng cố cách dùng (use: collocation, colligation, sắc thái, họ từ)
| # | type | Nội dung | Số câu | Phút |
|---|---|---|---|---|
| 1 | `gap` | Truy xuất khởi động: gợi ý chỉ là nghĩa tiếng Việt, không có chữ cái, `shuffle: true` | 1/mục | 4 |
| 2 | `mcq` | Phân biệt từ gần nghĩa (mục đích vs 2–3 từ gần nghĩa, sai sắc thái hoặc register) | 1/mục ✂ | 5 |
| 3 | `judge` | Câu tự nhiên hay không: lỗi collocation, giới từ, register, đối tượng | 1/mục | 5 |
| 4 | `gap` | Họ từ hoặc danh từ hóa (*mitigation, detriment, depletion*…). Chỉ dùng cho các mục có họ từ hữu ích, mục khác có thể bỏ | ~N/2 ✂ | 4 |
| 5 | `rewrite` | Viết lại câu band 6.5 thành câu band 8 bằng mục đích, có `must_use` cho cả khung ngữ pháp | 4–5 ✂ | 7 |
| 6 | `reflect` | | — | 1 |
Thêm 3–4 phút dư: dùng cho `mcq` collocation đợt 2 (các mục yếu, mỗi câu 2 chỗ trống) hoặc kéo dài phần `rewrite`. Mục nào không có trong phần họ từ phải có mặt trong `rewrite` hoặc `mcq` thêm, để đủ ≥ 3 lần truy xuất.

### Buổi 3 — Ngày 4 · Sản xuất có kiểm soát + cấu trúc nâng cao
| # | type | Nội dung | Số câu | Phút |
|---|---|---|---|---|
| 1 | `gap` | Truy xuất không gợi ý (`hint: ""`), `shuffle: true` | 1/mục | 4 |
| 2 | `structures` | 3–4 cấu trúc chọn từ structures.md | 3–4 | 4 |
| 3 | `rewrite` | Ghép 2 câu đơn bằng cấu trúc X và mục Y | 4–5 ✂ | 7 |
| 4 | `rewrite` | Dịch ý tiếng Việt sang câu Task 2 dùng mục đích (không gợi ý cấu trúc) | 3–4 ✂ | 5 |
| 5 | `mcq` | "Câu nào tự nhiên hơn?": phiên bản nhồi từ hoặc sai sắc thái vs phiên bản band 8 | N/2 | 3 |
| 6 | `write` | Câu chủ đề + 2–3 câu triển khai (70–100 từ), dùng ≥ 3 mục, không có bài mẫu | 1 | 6 |
| 7 | `reflect` | | — | 1 |
Mục nào chưa đủ 3 lần truy xuất (vì phần rewrite chỉ phủ một số mục) thì thêm vào phần mcq ở bước 5.

### Buổi 4 — Ngày 8 · Tự động hóa và chuyển giao
| # | type | Nội dung | Số câu | Phút |
|---|---|---|---|---|
| 1 | `gap` | Truy xuất tốc độ xen kẽ, không gợi ý. Có thêm mục của chu kỳ trước (`review_items`) nếu có | 1/mục (+ ôn) | 4 |
| 2 | `match` | Ý lập luận (tiếng Anh, diễn đạt đơn giản) ↔ mục phù hợp nhất. Học viên chọn từ cho ý | 1/mục | 3 |
| 3 | `rewrite` | Chuyển giao: dùng mục ở chủ đề Task 2 **khác** (giáo dục, y tế, đô thị…) | 4 ✂ | 6 |
| 4 | `write` | Đoạn thân bài 150–200 từ cho đề Task 2 mới cùng chủ đề, bấm giờ 13 phút, ≥ 5 mục, ≥ 2 cấu trúc, có bài mẫu hiện sau khi nộp | 1 | 14 |
| 5 | `reflect` | | — | 1 |
Mục nào không có trong phần chuyển giao phải xuất hiện ở bài viết hoặc ở một `mcq` nhỏ thêm vào, để đủ ≥ 3 lần truy xuất.

### Biến thể chu kỳ ≤ 6 mục (3 buổi: Ngày 1, 3, 7)
- Buổi 1 giữ nguyên.
- Buổi 2: gộp Buổi 2 và Buổi 3 (`gap` không gợi ý, `mcq` phân biệt, `judge`, `structures` 2 cấu trúc, `rewrite` ghép câu).
- Buổi 3: giống Buổi 4.

### Ôn xen kẽ (chu kỳ thứ 2 trở đi)
Ở Buổi 3 và Buổi 4, đầu phần `gap` khởi động thêm 4–6 câu cho `review_items`. Rút bớt các phần có dấu ✂ để giữ tổng 28–32 phút.
