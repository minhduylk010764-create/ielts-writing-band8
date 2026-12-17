"""Build the 4 sessions of a set from a compact per-item spec (same blueprint as sets A–D)."""
from common import *

def build(SET, prefix):
    items = SET["items"]            # list of dicts with item/pattern/vi + per-item exercise fields
    K = [it["item"] for it in items]
    ITEMS = [dict(item=it["item"], pattern=it["pattern"], vi=it["vi"]) for it in items]

    def meta(s, day, tvi, ten, ivi, ien, review=None):
        return dict(topic_en=SET["topic_en"], topic_vi=SET["topic_vi"], cycle=SET["id"], total_cycles=2, session=s,
                    total_sessions=4, day=day, title_vi=tvi, title_en=ten, theme=SET["theme"], intro_vi=ivi, intro_en=ien,
                    items=ITEMS, review_items=review or [])

    n = len(items)
    # ---------- S1 ----------
    s1 = [
        S("s1", "pretest", 3, "Bạn sẽ viết thế nào?", "Try it first",
          "Tự viết trước rồi so với câu band 8 giúp bạn thấy rõ mình đang thiếu từ nào.",
          "Viết nhanh mỗi ý bằng tiếng Anh, không tra từ, rồi bấm xem câu band 8.", "Write first, then reveal.",
          prompts=SET["pretest"]),
        S("s2", "model_text", 5, "Đọc lại bài mẫu (đã nâng cấp)", "Notice the items in context",
          "Đoạn văn dựa trên bài mẫu thầy gửi, đã sửa những chỗ chưa tự nhiên. Các mục được tô màu.",
          "Đọc kỹ, chú ý phần tô màu và từ đi kèm, rồi trả lời câu hỏi.", "Read and notice.",
          question_en=SET["question"], paragraphs=SET["paragraphs"], questions=SET["notice"]),
        S("s3", "profiles", round(n * 0.9), "Thẻ từ: đoán trước, lật sau", "Word cards: guess, then reveal",
          "Biết một mục ở mức band 8 nghĩa là biết collocation, khung ngữ pháp, register và bẫy cho người Việt.",
          "Đọc câu ví dụ, đoán nghĩa rồi mới lật thẻ.", "Read, guess, reveal.",
          cards=[dict(item=it["item"], **it["card"]) for it in items]),
        S("s4", "match", 3, "Nối từ với định nghĩa", "Match items and definitions",
          "Lần truy xuất đầu tiên: gắn hình thức với nghĩa bằng định nghĩa tiếng Anh.",
          "Chọn định nghĩa phù hợp, rồi bấm Kiểm tra.", "Match and check.", left_label="Item", right_label="Definition",
          pairs=[P(it["item"], it["item"], it["def"]) for it in items]),
        S("s5", "mcq", 4, "Chọn collocation đúng", "Choose the natural collocation",
          "Lỗi ở band 8 thường nằm ở từ đi kèm, giới từ và dạng từ.", "Chọn phương án tự nhiên nhất.", "Choose the most natural option.",
          questions=[Q(it["item"], *it["m1"]) for it in items]),
        S("s6", "gap", 5, "Điền từ (có gợi ý chữ cái đầu)", "Gap-fill with first-letter hints",
          "Tự gõ ra từ giúp nhớ đúng hình thức, nhất là chính tả và giới từ.", "Gõ đúng dạng rồi nhấn Enter.", "Type and press Enter.",
          questions=[G(it["item"], *it["g1"]) for it in items]),
        REFLECT("s7"),
    ]
    dump(f"{prefix}1.json", meta(1, 1, "Nạp có chủ đích", "Noticing & first retrieval", SET["intro_vi"], SET["intro_en"]), s1)

    # ---------- S2 ----------
    s2 = [
        S("s1", "gap", 5, "Gọi lại từ trí nhớ", "Retrieval warm-up",
          "Sau một ngày, nỗ lực nhớ lại chính là lúc trí nhớ được củng cố.", "Điền một mục của bộ. Gợi ý là nghĩa tiếng Việt.",
          "Vietnamese hints only.", shuffle=True, questions=[G(it["item"], *it["g2"]) for it in items]),
        S("s2", "mcq", 5, "Phân biệt chính xác", "Precision",
          "Band 8 cần dùng từ chính xác: biết khi nào **không** dùng một từ cũng quan trọng.",
          "Chọn phương án chính xác nhất. Đáp án đúng có khi không phải từ của bộ.", "Choose the most precise option.",
          questions=[Q(it["item"], *it["m2"]) for it in items]),
        S("s3", "judge", 6, "Câu này có tự nhiên không?", "Natural or not?",
          "Rất nhiều câu ở đây lấy từ chính những lỗi trong bài mẫu ban đầu.", "Quyết định câu có tự nhiên không.", "Natural or not?",
          questions=[J(it["item"], *it["j2"]) for it in items]),
        S("s4", "rewrite", 11, "Nâng câu band 6.5 lên band 8", "Upgrade the sentence",
          "Tự đặt từ vào câu của chính mình.", "Viết lại câu, bấm Kiểm tra, so với mẫu và tự đánh giá. Phần này sẽ được gửi cho thầy.",
          "Rewrite, check, compare.", questions=SET["rewrite2"]),
        REFLECT("s5"),
    ]
    dump(f"{prefix}2.json", meta(2, 2, "Củng cố cách dùng", "Consolidating use",
         "Không có thẻ từ. Tự gọi lại các mục rồi luyện collocation, sắc thái và tự viết câu.", "Retrieve, refine, write."), s2)

    # ---------- S3 ----------
    s3 = [
        S("s1", "gap", 6, "Gọi lại không gợi ý + ôn xen kẽ", "No-hint retrieval + review",
          "Trộn từ mới với từ cũ giúp bạn chọn đúng giữa nhiều lựa chọn.", "Điền một mục của bộ này hoặc của các bộ trước. Không có gợi ý.",
          "Fill in; no hints.", shuffle=True,
          questions=[G(it["item"], it["g3"][0], it["g3"][1], "", it["g3"][2]) for it in items] + SET.get("review3_q", [])),
        S("s2", "structures", 3, "Cấu trúc cho bộ này", "Structures", "Cấu trúc phục vụ lập luận, không phải để làm câu trông phức tạp.",
          "Đọc công thức, ví dụ và lỗi hay gặp.", "Study.", cards=SET["structures"]),
        S("s3", "rewrite", 7, "Ghép câu: từ + cấu trúc", "Combine: item + structure", "Xử lý cùng lúc từ vựng và ngữ pháp.",
          "Ghép theo đúng cấu trúc và từ được yêu cầu.", "Combine.", questions=SET["combine3"]),
        S("s4", "mcq", 4, "Câu nào tự nhiên hơn?", "Which version sounds more natural?", "Chính xác quan trọng hơn hoa mỹ.",
          "Chọn câu tốt hơn.", "Choose the better version.",
          questions=[Q(it["item"], "Chọn câu tự nhiên hơn:", [it["n3"][0], it["n3"][1]], it["n3"][2]) for it in items]),
        S("s5", "judge", 4, "Soát lỗi lần hai", "Natural or not? (round 2)", "Ngữ cảnh mới, lỗi tinh vi hơn.",
          "Quyết định câu có tự nhiên không.", "Natural or not?", shuffle=True, questions=[J(it["item"], *it["j3"]) for it in items]),
        S("s6", "write", 5, "Viết câu chủ đề + triển khai", "Topic sentence + development",
          "Bạn tự chọn từ và cấu trúc cho ý của chính mình.", "Viết 1 câu chủ đề và 2–3 câu triển khai. Thầy sẽ chấm phần này.",
          "Write; your teacher will mark this.", task_en=SET["write3"], task_vi=SET.get("write3_vi", ""),
          word_min=70, word_max=100, timer_minutes=6, target_min=3,
          checklist=["Dùng ≥ 3 mục của bộ, đúng collocation", "Có ≥ 1 cấu trúc của Phần 2", "Không câu nào chứa quá 2 mục"]),
        REFLECT("s7"),
    ]
    dump(f"{prefix}3.json", meta(3, 4, "Sản xuất có kiểm soát + cấu trúc", "Controlled production with structures",
         "Ghép các mục vào cấu trúc band 8, soát lỗi lần hai và viết đoạn ngắn.", "Combine, check, write.", SET.get("review3", [])), s3)

    # ---------- S4 ----------
    s4 = [
        S("s1", "gap", 5, "Gọi lại tốc độ", "Speed retrieval", "Gọi lại nhanh là dấu hiệu từ đã đi vào trí nhớ dài hạn.",
          "Điền một mục, không gợi ý, làm thật nhanh.", "Fast, no hints.", shuffle=True,
          questions=[G(it["item"], it["g4"][0], it["g4"][1], "", it["g4"][2]) for it in items] + SET.get("review4_q", [])),
        S("s2", "match", 3, "Chọn từ cho ý lập luận", "Match ideas to items", "Đi từ **ý** đến **từ**, đúng chiều bạn làm khi viết bài.",
          "Chọn mục phù hợp nhất cho mỗi ý.", "Match each idea to an item.", left_label="Idea", right_label="Best item",
          pairs=[P(it["item"], it["idea"], it["item"]) for it in items]),
        S("s3", "mcq", 4, "Chuyển giao sang chủ đề khác", "Transfer check", "Dùng từ ở chủ đề mới để từ trở nên linh hoạt.",
          "Chọn phương án đúng nhất.", "Choose the best option.", questions=[Q(it["item"], *it["m4"]) for it in items]),
        S("s4", "rewrite", 5, "Viết lại ở chủ đề mới", "Transfer rewrite", "Tự sản xuất ở ngữ cảnh mới.",
          "Viết lại bằng mục được yêu cầu.", "Rewrite with the required item.", questions=SET["transfer4"]),
        S("s5", "write", 14, "Viết đoạn thân bài có bấm giờ", "Timed body paragraph",
          "Bài kiểm tra cuối bộ: dùng từ đúng, nhanh và tự nhiên. Bài mẫu chỉ hiện ra sau khi nộp.",
          "Bấm ▶ Bấm giờ rồi viết. Nộp xong, tự soát theo checklist và so với bài mẫu. Thầy sẽ chấm đoạn này.", "Start the timer and write.",
          task_en=SET["write4"], task_vi="Dùng ít nhất 5 mục của bộ **một cách tự nhiên** và ít nhất 2 cấu trúc đã học.",
          word_min=150, word_max=200, timer_minutes=13, target_min=5,
          checklist=["Dùng ≥ 5 mục, đúng collocation", "Không câu nào chứa quá 2 mục", "Có ≥ 2 cấu trúc đã học", "Có 1 ý chính, giải thích và ví dụ"],
          model=SET["model4"], model_note_vi=SET["model4_note"]),
        REFLECT("s6"),
    ]
    dump(f"{prefix}4.json", meta(4, 8, "Tự động hóa và chuyển giao", "Automaticity & transfer",
         "Buổi cuối bộ: gọi lại nhanh, dùng ở chủ đề mới, và viết đoạn thân bài có bấm giờ.", "Final session.", SET.get("review4", [])), s4)
