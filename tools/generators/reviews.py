"""Cumulative review sessions R1–R7 and mock essays M1–M2."""
from common import S, G, RW, REFLECT, dump
import genA, genB, genC, genD, setE, setF, setG, setH, setI, setJ, setK

def items_of(mod):
    if hasattr(mod, "ITEMS"): return mod.ITEMS
    return [dict(item=i["item"], pattern=i["pattern"], vi=i["vi"]) for i in mod.I]
SETS = {"A": genA.ITEMS, "B": genB.ITEMS, "C": genC.ITEMS, "D": genD.ITEMS, "E": items_of(setE), "F": items_of(setF),
        "G": items_of(setG), "H": items_of(setH), "I": items_of(setI), "J": items_of(setJ), "K": items_of(setK)}
IDX = {it["item"]: it for v in SETS.values() for it in v}
def P(item): return IDX[item]["pattern"]

def meta(rid, title_vi, title_en, intro, items, theme="plum"):
    return dict(topic_en=f"Cumulative review {rid}", topic_vi="Ôn tập tổng hợp", cycle=rid, total_cycles=2, session=1, total_sessions=1,
                day=1, title_vi=title_vi, title_en=title_en, theme=theme, intro_vi=intro, intro_en="Cumulative, interleaved review.",
                items=items, review_items=[], review_session=True)

def open_recall(prompts):
    # prompts: (item, vi_idea, model)
    return [RW(it, vi, "Tự chọn khung hoặc từ phù hợp nhất trong các bộ đã học. Tên khung chỉ hiện ra sau khi bạn bấm Kiểm tra.",
               [(it, P(it))], [m], "So với khung mục tiêu. Nếu bạn dùng một từ khác cũng đúng thì vẫn tính là Đạt.") for it, vi, m in prompts]

def review(rid, sets, day_title, gaps, recall, write_task, prefix, theme="plum", minutes=(9, 7, 9)):
    items = [it for s in sets for it in SETS[s]]
    secs = [
        S("s1", "gap", minutes[0], "Gọi lại không gợi ý, trộn nhiều bộ", "Interleaved recall",
          "Hơn 1–2 tuần sau buổi học đầu, đây là lần ôn quan trọng nhất để từ không bị quên trước ngày thi.",
          f"Điền phần còn thiếu. Đáp án có thể thuộc bất kỳ bộ nào trong {', '.join(sets)}.", "Fill in; any set.", shuffle=True,
          questions=[G(it, t, a, "", e or "Nếu sai, hãy mở lại thẻ từ của bộ gốc ở trang Ôn lỗi.") for it, t, a, e in gaps]),
        S("s2", "rewrite", minutes[1], "Gọi lại mở: từ ý đến từ", "Open recall: idea → item",
          "Lúc viết bài thật, không ai đưa bạn danh sách từ. Ở đây bạn phải tự nhớ ra khung phù hợp.",
          "Đọc ý tiếng Việt, tự viết một câu Task 2 dùng khung bạn thấy hợp nhất, rồi bấm Kiểm tra.", "Write a Task 2 sentence; choose the item yourself.",
          questions=open_recall(recall)),
    ]
    if write_task:
        secs.append(S("s3", "write", minutes[2], "Viết đoạn ngắn, trộn từ nhiều bộ", "Mixed paragraph",
          "Sản xuất tự do với từ của nhiều bộ cùng lúc.", "Viết 120–150 từ. Các chip sẽ sáng lên khi bạn dùng đúng mục.", "Write 120–150 words.",
          task_en=write_task, word_min=120, word_max=150, timer_minutes=10, target_min=4,
          checklist=["Dùng ≥ 4 mục từ ít nhất 2 bộ khác nhau", "Không câu nào chứa quá 2 mục", "Đúng collocation và giới từ"]))
    secs.append(REFLECT("s9"))
    dump(f"{prefix}.json", meta(rid, day_title, "Cumulative review", f"Ôn tổng hợp các bộ {', '.join(sets)}: trộn lẫn, không gợi ý, gọi lại mở.", items, theme), secs)

# ---------------- R1: A + B ----------------
A_, B_ = genA, genB
review("R1", ["A", "B"], "Ôn tổng hợp A + B (Minimalism)",
 [(A_.K1, "Many airlines devote resources to luxury cabins ___ economy passengers.", "at the expense of", "Ôn A."),
  (A_.K2, "The case for a meat tax ___ on its environmental benefits.", "rests", "*The case for … rests on*."),
  (A_.K3, "Online learning was a sensible ___ to the demands of the lockdown.", "response", "*a sensible response to*."),
  (A_.K4, "Rural voices are often ___ in national debates.", "sidelined", "*be sidelined*."),
  (A_.K5, "Pitting freedom against safety is a ___ choice.", "false", "*a false choice*."),
  (A_.K6, "AI is set to ___ the translation industry.", "reshape", "*reshape an industry*."),
  (A_.K7, "Foreign tourists ___ demand for local crafts.", "drive", "*drive demand*."),
  (A_.K8, "Factories in remote areas face a shrinking ___ of skilled workers.", "pool", "*a shrinking pool of*."),
  ("play out / unfold in practice", "Rent caps often play ___ very differently in practice.", "out", "*play out in practice*."),
  ("prove its lasting value", "Handwritten notes continue to prove their ___ value.", "lasting", "*lasting value*."),
  ("navigate", "Newcomers struggle to ___ the visa system.", "navigate", "*navigate a system*."),
  ("weigh conflicting …", "Planners must ___ conflicting demands for land.", "weigh", "*weigh conflicting*."),
  ("test … against evidence", "Bold claims should be tested ___ evidence.", "against", "*test … against evidence*."),
  ("exercise sound judgment", "Teenagers must learn to ___ sound judgment online.", "exercise", "*exercise sound judgment*."),
  ("no less … than", "Rest is no less important ___ hard work.", "than", "*no less … than*.")],
 [(A_.K1, "Nhiều trường dồn thời gian cho luyện thi mà bỏ bê thể thao.", "Many schools devote most of their time to exam practice at the expense of sport."),
  (A_.K5, "Bắt người dân chọn giữa việc làm và môi trường là một sự lựa chọn sai lầm.", "Forcing people to choose between jobs and the environment is a false choice."),
  ("weigh conflicting …", "Chính phủ phải cân nhắc những lợi ích mâu thuẫn của người dân và doanh nghiệp.", "Governments must weigh the conflicting interests of residents and businesses."),
  ("play out / unfold in practice", "Chính sách này nghe hay trên lý thuyết nhưng thực tế diễn ra rất khác.", "The policy sounds good in theory but plays out very differently in practice."),
  ("no less … than", "Kỹ năng mềm quan trọng không kém điểm số.", "Soft skills are no less important than grades.")],
 "Some people think that governments should spend money on public services rather than on the arts. To what extent do you agree? Write ONE short paragraph using at least 4 items from sets A and B.", "r1")

# ---------------- R2: C + D ----------------
review("R2", ["C", "D"], "Ôn tổng hợp C + D (tiền bạc, giáo dục)",
 [("purely instrumental", "For many students, a degree has a purely ___ value.", "instrumental", "Ôn C."),
  ("personal autonomy", "A stable income brings greater personal ___.", "autonomy", ""),
  ("instil moral values", "Parents play a key role in ___ moral values in children.", ["instilling", "instiling"], "*instil … in*."),
  ("internal standards", "People with strong internal ___ behave well unsupervised.", "standards", ""),
  ("accountability", "Elections ensure the ___ of leaders.", "accountability", ""),
  ("ethical judgment", "AI researchers need sound ___ judgment.", "ethical", ""),
  ("erode social trust", "Corruption scandals ___ social trust.", "erode", ""),
  ("wipe out", "The crisis ___ out millions of jobs.", "wiped", ""),
  ("earning power", "Vocational training boosts ___ power.", "earning", ""),
  ("meet basic living costs", "Many students cannot ___ basic living costs.", ["meet", "cover"], ""),
  ("structured access to", "Libraries provide ___ access to knowledge.", "structured", "Ôn D."),
  ("cultivate technical competence", "Apprenticeships ___ technical competence.", "cultivate", ""),
  ("ease pressure on", "Telemedicine can ease ___ on hospitals.", "pressure", ""),
  ("well-intentioned", "Even ___ reforms can backfire.", "well-intentioned", ""),
  ("come at the expense of", "Speed should not come at the ___ of safety.", "expense", ""),
  ("elevate … above", "League tables ___ rankings above learning.", "elevate", ""),
  ("treat … as competing goals", "Don't treat growth and equality as ___ goals.", "competing", ""),
  ("put … above", "Some firms ___ profit above safety.", "put", ""),
  ("strengthen rather than undermine", "Exams should strengthen rather than ___ curiosity.", "undermine", ""),
  ("let alone", "Many graduates can't afford rent, ___ alone a house.", "let", "")],
 [("purely instrumental", "Với nhiều người, tiền chỉ có giá trị như một công cụ.", "For many people, the value of money is purely instrumental."),
  ("let alone", "Nhiều gia đình nông thôn còn không đủ tiền mua sách, nói gì đến máy tính.", "Many rural families cannot afford books, let alone computers."),
  ("come at the expense of", "Tăng trưởng nhanh thường phải đánh đổi bằng chất lượng không khí.", "Rapid growth often comes at the expense of air quality."),
  ("erode social trust", "Tin giả dần dần làm xói mòn niềm tin của xã hội.", "Fake news gradually erodes social trust.")],
 "Some people believe that schools should teach children about money management. Discuss. Write ONE short paragraph using at least 4 items from sets C and D.", "r2")

# ---------------- R3: E + F ----------------
review("R3", ["E", "F"], "Ôn tổng hợp E + F (tội phạm, chất lượng sống)",
 [("contemplate", "Several cities are ___ banning cars from their centres.", "contemplating", "Ôn E."),
  ("impose a curfew", "The government ___ a curfew after the riots.", "imposed", ""),
  ("a spike in", "There was a ___ in burglaries during the holidays.", "spike", ""),
  ("spark public outcry", "The verdict ___ public outcry.", ["sparked", "provoked", "triggered"], ""),
  ("deter … from", "Fines deter drivers ___ speeding.", "from", ""),
  ("questionable at best", "Its long-term benefits are questionable at ___.", "best", ""),
  ("engender a sense of", "Fair policing can ___ a sense of trust.", "engender", ""),
  ("proactive measures", "Schools should take ___ measures against bullying.", "proactive", ""),
  ("chaperone", "Pupils on trips must be ___ by teachers.", "chaperoned", ""),
  ("higher living standards", "Industrialisation raised living ___.", "standards", "Ôn F."),
  ("in material terms", "In ___ terms, life is better today.", "material", ""),
  ("below the poverty line", "Many pensioners live ___ the poverty line.", "below", ""),
  ("lawlessness", "The war left the region in a state of ___.", "lawlessness", ""),
  ("in the aggregate", "Small habits matter in the ___.", "aggregate", ""),
  ("a decent job with prospects", "Graduates struggle to find a ___ job with prospects.", "decent", ""),
  ("stunt growth", "Overprotective parenting can ___ a child's growth.", "stunt", ""),
  ("insular lifestyles", "Streaming may promote ___ lifestyles.", "insular", ""),
  ("feel disconnected and isolated from", "Migrants may feel isolated ___ local life.", "from", "")],
 [("deter … from", "Camera giao thông khiến tài xế không dám vượt đèn đỏ.", "Traffic cameras deter drivers from running red lights."),
  ("stunt growth", "Áp lực thi cử có thể kìm hãm sự phát triển cá nhân của học sinh.", "Exam pressure can stunt students' personal growth."),
  ("questionable at best", "Hiệu quả của lệnh cấm này rất đáng ngờ.", "The effectiveness of this ban is questionable at best."),
  ("in material terms", "Xét về vật chất, người trẻ ngày nay sung túc hơn thế hệ trước.", "In material terms, young people today are better off than previous generations.")],
 "Some people say that crime rates are falling because people today have better lives. Do you agree? Write ONE short paragraph using at least 4 items from sets E and F.", "r3")

# ---------------- R4: G + H ----------------
review("R4", ["G", "H"], "Ôn tổng hợp G + H (công nghệ, sách)",
 [("free up time", "Robot vacuums ___ up time for leisure.", "free", "Ôn G."),
  ("liberate … from", "Machines have liberated people ___ drudgery.", "from", ""),
  ("augmented by", "Cars ___ by AI can park themselves.", "augmented", ""),
  ("the integration of … into", "The ___ of AI into schools raises concerns.", "integration", ""),
  ("supposedly", "The ___ paperless office still prints a lot.", "supposedly", ""),
  ("dedicate … to", "More time is ___ to emails than to real work.", "dedicated", ""),
  ("work expands to fill the time available", "Work ___ to fill the time available.", "expands", ""),
  ("with regard to", "With ___ to work, little has changed.", "regard", ""),
  ("technology-based alternatives", "Podcasts are a ___ alternative to lectures.", ["technology-based", "digital"], "Ôn H."),
  ("a grasp of", "Games can deepen a child's ___ of maths.", "grasp", ""),
  ("prove difficult to", "The ban may ___ difficult to enforce.", "prove", ""),
  ("the acquisition of", "Reading aids the ___ of vocabulary.", "acquisition", ""),
  ("attention span", "Short videos shorten attention ___.", "spans", ""),
  ("attention to detail", "Editors need great attention to ___.", "detail", ""),
  ("be sidetracked by", "Students get ___ by notifications.", "sidetracked", ""),
  ("prolonged exposure to", "Prolonged ___ to screens harms sleep.", "exposure", ""),
  ("not without flaws", "The system is not ___ flaws.", "without", "")],
 [("work expands to fill the time available", "Công nghệ không cho ta thêm thời gian rảnh, vì công việc cứ phình ra lấp đầy thời gian.", "Technology has not given us more free time, because work expands to fill the time available."),
  ("prolonged exposure to", "Nhìn màn hình quá lâu có liên quan đến cận thị ở trẻ.", "Prolonged exposure to screens has been linked to short-sightedness in children."),
  ("liberate … from", "Máy giặt đã giải phóng phụ nữ khỏi hàng giờ lao động chân tay.", "Washing machines have liberated women from hours of manual labour."),
  ("not without flaws", "Học trực tuyến tiện lợi nhưng không phải không có khuyết điểm.", "Online learning is convenient but not without flaws.")],
 "Some people think that children should use computers instead of books at school. Do you agree? Write ONE short paragraph using at least 4 items from sets G and H.", "r4")

# ---------------- R5: I + J + K ----------------
review("R5", ["I", "J", "K"], "Ôn tổng hợp I + J + K",
 [("refrain from", "States should ___ from meddling in elections abroad.", "refrain", "Ôn I."),
  ("interfere in … affairs", "Foreign powers should not interfere ___ domestic politics.", "in", ""),
  ("take advantage of", "Scammers take ___ of tourists.", "advantage", ""),
  ("in the name of", "Rights are often curtailed in the ___ of security.", "name", ""),
  ("call into question", "The leak has called his honesty ___ question.", "into", ""),
  ("deleterious impact", "Sanctions have a ___ impact on civilians.", "deleterious", ""),
  ("under the guise of", "They traded weapons under the ___ of aid.", "guise", ""),
  ("go unchecked", "If left ___, corruption spreads.", "unchecked", ""),
  ("be subjected to", "Prisoners were ___ to abuse.", "subjected", ""),
  ("fuel misunderstandings", "Rude tourists ___ misunderstandings.", "fuel", "Ôn J."),
  ("breed irreconcilable differences", "Secrecy ___ mistrust.", "breeds", ""),
  ("perpetuate stereotypes", "Films can ___ stereotypes.", "perpetuate", ""),
  ("embrace other cultures", "Exchange students learn to ___ other cultures.", "embrace", ""),
  ("social etiquette", "Learn local ___ before you travel.", "etiquette", ""),
  ("an enriching experience", "A homestay is an ___ experience.", "enriching", ""),
  ("grow accustomed to", "Visitors grow ___ to the heat.", "accustomed", ""),
  ("cultural sensitivity", "Guides must show cultural ___.", "sensitivity", ""),
  ("cultural awareness", "Travel can raise cultural ___.", "awareness", ""),
  ("irreversible", "Some climate damage is already ___.", "irreversible", "Ôn K."),
  ("inflict damage on", "Storms ___ damage on the coast.", "inflicted", ""),
  ("habitat loss", "Logging causes ___ loss.", "habitat", ""),
  ("environmental degradation", "Mining accelerates environmental ___.", "degradation", ""),
  ("dwindling population", "Rhinos have a ___ population.", "dwindling", ""),
  ("forward-thinking policies", "___ policies prevent future crises.", "Forward-thinking", ""),
  ("breeding programmes", "Captive ___ programmes saved the oryx.", "breeding", ""),
  ("fragile ecosystems", "Coral reefs are ___ ecosystems.", "fragile", ""),
  ("thrive", "Protected areas let wildlife ___.", "thrive", ""),
  ("go extinct", "Many frogs may go ___.", "extinct", "")],
 [("go unchecked", "Nếu không được kiểm soát, nạn buôn người sẽ lan sang các nước khác.", "If left unchecked, human trafficking will spread to other countries."),
  ("perpetuate stereotypes", "Các bài đăng tiêu cực trên mạng khiến định kiến tồn tại dai dẳng.", "Negative online posts perpetuate stereotypes."),
  ("habitat loss", "Phá rừng là nguyên nhân chính khiến loài vật mất môi trường sống.", "Deforestation is the main cause of habitat loss.")],
 None, "r5", minutes=(13, 5, 0))

# ---------------- R6: open recall A–H ----------------
def openmix(rid, title, prompts, write_task, prefix):
    items = [IDX[p[0]] for p in prompts]
    secs = [S("s1", "rewrite", 16, "Gọi lại mở, trộn 8 bộ", "Open recall across sets",
              "Không có danh sách từ. Đây là cách sát nhất với lúc viết bài thi.",
              "Đọc ý tiếng Việt, tự chọn khung phù hợp nhất trong mọi bộ đã học rồi viết câu.", "Choose any item yourself.",
              shuffle=True, questions=open_recall(prompts)),
            S("s2", "write", 12, "Đoạn thân bài trộn từ", "Mixed body paragraph",
              "Sản xuất tự do, có bấm giờ.", "Viết 150–180 từ trong 12 phút.", "Write 150–180 words in 12 minutes.",
              task_en=write_task, word_min=150, word_max=180, timer_minutes=12, target_min=5,
              checklist=["Dùng ≥ 5 mục từ ≥ 3 bộ khác nhau", "Không câu nào chứa quá 2 mục", "Có ≥ 2 cấu trúc nâng cao"]),
            REFLECT("s9")]
    dump(f"{prefix}.json", meta(rid, title, "Open recall mix", "Gọi lại mở trên toàn bộ các bộ đã học: không gợi ý, tự chọn từ.", items, "amber"), secs)

openmix("R6", "Trộn A–H: gọi lại mở", [
  ("a false choice", "Bắt học sinh chọn giữa nghệ thuật và khoa học là một lựa chọn sai lầm.", "Forcing students to choose between the arts and the sciences is a false choice."),
  ("the case for … rests on", "Lập luận ủng hộ việc đánh thuế đồ uống có đường dựa trên dữ liệu y tế.", "The case for taxing sugary drinks rests on health data."),
  ("test … against evidence", "Người đọc nên kiểm chứng các tuyên bố về sức khỏe bằng bằng chứng.", "Readers should test health claims against evidence."),
  ("navigate", "Người lớn tuổi khó xoay xở với các dịch vụ công trực tuyến.", "Older people struggle to navigate online public services."),
  ("accountability", "Các công ty công nghệ phải chịu trách nhiệm về thuật toán của mình.", "Tech companies must be held accountable for their algorithms."),
  ("elevate … above", "Xã hội đề cao thành tích thi cử lên trên sự sáng tạo.", "Society elevates exam results above creativity."),
  ("spark public outcry", "Kế hoạch đóng cửa bệnh viện đã gây làn sóng phẫn nộ.", "The plan to close the hospital sparked public outcry."),
  ("proactive measures", "Thành phố nên chủ động phòng ngừa thay vì đợi khủng hoảng xảy ra.", "Cities should take proactive measures rather than wait for a crisis."),
  ("insular lifestyles", "Điện thoại khiến lối sống của người trẻ ngày càng khép kín.", "Smartphones promote increasingly insular lifestyles among young people."),
  ("free up time", "Máy rửa bát giúp gia đình có thêm thời gian bên nhau.", "Dishwashers free up time for families to spend together."),
  ("attention span", "Video ngắn làm giảm khả năng tập trung của trẻ.", "Short videos shorten children's attention spans."),
  ("supposedly", "Thời gian được cho là tiết kiệm thường bị dùng cho thêm việc.", "The supposedly saved time is often spent on more work.")],
 "Some people believe that technology has made our lives more complicated. To what extent do you agree or disagree? Write ONE body paragraph.", "r6")

openmix("R7", "Tổng ôn cuối: gọi lại mở A–K", [
  ("devote … at the expense of", "Nhiều chính phủ dồn tiền cho quốc phòng mà bỏ bê giáo dục.", "Many governments devote vast sums to defence at the expense of education."),
  ("exercise sound judgment", "Người dùng mạng cần phán đoán sáng suốt trước khi chia sẻ tin tức.", "Internet users need to exercise sound judgment before sharing news."),
  ("let alone", "Nhiều người lao động không đủ tiền thuê nhà, nói gì đến tiết kiệm.", "Many workers cannot afford rent, let alone save money."),
  ("strengthen rather than undermine", "Công nghệ nên củng cố chứ không làm suy yếu giáo dục.", "Technology should strengthen rather than undermine education."),
  ("deter … from", "Án phạt nặng có thể khiến người trẻ không dám phạm tội.", "Harsh sentences may deter young people from committing crimes."),
  ("below the poverty line", "Một phần năm trẻ em vẫn sống dưới mức nghèo.", "A fifth of children still live below the poverty line."),
  ("prove difficult to", "Lệnh cấm điện thoại trong trường hóa ra khó thực thi.", "The school phone ban proved difficult to enforce."),
  ("call into question", "Bằng chứng mới khiến lời giải thích chính thức bị nghi ngờ.", "New evidence has called the official explanation into question."),
  ("take advantage of", "Một số nước giàu lợi dụng các nước nghèo để lấy tài nguyên giá rẻ.", "Some rich countries take advantage of poorer ones to obtain cheap resources."),
  ("embrace other cultures", "Du lịch giúp người trẻ cởi mở đón nhận văn hóa khác.", "Travel helps young people embrace other cultures."),
  ("irreversible", "Một số thiệt hại đối với rạn san hô là không thể đảo ngược.", "Some damage to coral reefs is irreversible."),
  ("thrive", "Khi được bảo vệ, các loài hoang dã có thể sinh sôi trở lại.", "When protected, wildlife can thrive again.")],
 "Some people think that governments should focus on solving problems in their own country rather than helping other nations. To what extent do you agree or disagree? Write ONE body paragraph.", "r7")

# ---------------- Mock essays ----------------
def mock(mid, prompt, items, model, note, prefix, day_title):
    its = [IDX[i] for i in items]
    secs = [S("s1", "write", 40, "Bài Task 2 hoàn chỉnh, bấm giờ 40 phút", "Full Task 2 essay — 40 minutes",
              "Thi thử điều kiện thật: lập dàn ý 5 phút, viết 30 phút, soát lỗi 5 phút. Bài mẫu chỉ hiện ra sau khi nộp.",
              "Bấm ▶ Bấm giờ. Viết tối thiểu 250 từ. Các chip gợi ý những khung hợp với đề này; dùng khi tự nhiên, không ép.",
              "Start the timer. 250+ words. Use frames only where they fit.", task_en=prompt,
              word_min=250, word_max=320, timer_minutes=40, target_min=6,
              checklist=["Mở bài nêu rõ quan điểm", "Mỗi đoạn thân bài có 1 ý chính, có giải thích và ví dụ", "Dùng ≥ 6 khung đã học một cách tự nhiên",
                         "Không câu nào chứa quá 2 khung", "Có ≥ 3 cấu trúc nâng cao khác nhau", "Kết bài nhắc lại quan điểm, không thêm ý mới", "Soát lỗi giới từ và số ít / số nhiều"],
              model=model, model_note_vi=note),
            REFLECT("s9")]
    m = meta(mid, day_title, "Mock Task 2", "Bài thi thử Task 2 hoàn chỉnh. Gửi bài cho thầy (hoặc tự chấm theo checklist).", its, "slate")
    m["topic_en"] = f"Mock essay {mid}"; m["topic_vi"] = "Thi thử Task 2"; m["mock"] = True
    dump(f"{prefix}.json", m, secs)

mock("M1", "Some people believe that the government should spend money on helping people in their own country rather than on international aid. To what extent do you agree or disagree?",
 ["the case for … rests on", "a false choice", "come at the expense of", "below the poverty line", "take advantage of", "go unchecked", "a sensible response to the demands of", "deleterious impact", "strengthen rather than undermine", "in the name of"],
 "Whether wealthy nations should prioritise their own citizens over foreign aid is a contentious issue. While I accept that domestic needs must come first, I believe that cutting international assistance altogether would be both short-sighted and morally questionable.\n\n[[The case for]] focusing on domestic spending [[rests on]] a compelling observation: even in prosperous countries, millions of people live [[below the poverty line]], and public services such as hospitals and schools are often underfunded. Seen in this light, redirecting resources towards struggling households appears to be [[a sensible response to the demands of]] an electorate facing rising living costs. Moreover, aid budgets have sometimes been misused, with corrupt officials [[taking advantage of]] donations [[in the name of]] development.\n\nNevertheless, framing the debate as domestic welfare versus foreign aid presents [[a false choice]]. Aid typically accounts for less than one per cent of national budgets in donor countries, so eliminating it would do little to improve services at home, yet withdrawing it could have a [[deleterious impact]] on millions of people abroad. Furthermore, global problems such as pandemics, climate change and organised crime do not respect borders; if they [[go unchecked]] in poorer regions, they inevitably spread to wealthier ones. Well-targeted aid, therefore, can [[strengthen rather than undermine]] a donor country's own security and prosperity. Domestic investment should not [[come at the expense of]] these shared interests.\n\nIn conclusion, although governments are right to address poverty at home, they should continue to fund carefully monitored international aid, as both goals ultimately serve their citizens.",
 "Bài mẫu khoảng 290 từ, dùng 10 khung của 5 bộ, không câu nào có quá 2 khung. Cấu trúc bài: mở bài nêu quan điểm cân bằng → thân bài 1 trình bày lý lẽ phía bên kia (*The case for … rests on*) → thân bài 2 bác bỏ bằng *a false choice* cộng số liệu và hệ quả → kết bài.", "m1", "Thi thử Task 2 số 1")

mock("M2", "Many people believe that the main purpose of education is to prepare students for work, while others think it should help students develop as individuals. Discuss both views and give your own opinion.",
 ["earning power", "cultivate technical competence", "a decent job with prospects", "elevate … above", "attention span", "instil moral values", "exercise sound judgment", "navigate", "treat … as competing goals", "no less … than"],
 "The purpose of education has long been debated. Some argue that schools should primarily equip young people for employment, whereas others believe their role is to nurture well-rounded individuals. In my view, these aims are complementary rather than contradictory.\n\nThose who emphasise employability make a persuasive point. In competitive economies, a university degree significantly boosts a graduate's [[earning power]], and vocational courses [[cultivate technical competence]] that employers urgently need. Without such skills, young people may struggle to secure [[a decent job with prospects]], which can trap them in low-paid, insecure work. From this perspective, schools have a duty to align their curricula with the demands of the labour market.\n\nHowever, [[elevating]] employability [[above]] all other goals risks producing workers who are technically capable but poorly prepared for life. Education also shapes character: it [[instils moral values]], encourages empathy and teaches students to [[exercise sound judgment]] when facing difficult choices. These qualities are increasingly vital in a world where young people must [[navigate]] misinformation, ethical dilemmas and rapid technological change. Indeed, many employers now complain that graduates lack creativity, communication skills and a sufficient [[attention span]] to tackle complex problems, precisely the abilities that a broad education develops.\n\nIn conclusion, it would be a mistake to [[treat]] career preparation and personal development [[as competing goals]]. Personal growth is [[no less]] important [[than]] professional training, and a well-designed curriculum can achieve both.",
 "Bài mẫu khoảng 285 từ, dùng 10 khung của 6 bộ. Dạng *Discuss both views*: thân bài 1 trình bày quan điểm thứ nhất một cách công bằng, thân bài 2 trình bày quan điểm thứ hai cộng ý của người viết, kết bài dùng *treat … as competing goals* và *no less … than* để chốt.", "m2", "Thi thử Task 2 số 2")
print("ok reviews")
