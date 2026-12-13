import json

def S(id, type, minutes, title_vi, title_en, purpose_vi, instructions_vi, instructions_en, **kw):
    d = dict(id=id, type=type, minutes=minutes, title_vi=title_vi, title_en=title_en,
             purpose_vi=purpose_vi, instructions_vi=instructions_vi, instructions_en=instructions_en)
    d.update(kw)
    return d

def G(item, text, answers, hint, explain):
    return dict(item=item, text=text, answers=answers if isinstance(answers, list) else [answers], hint=hint, explain_vi=explain)

def Q(item, q, options, explain, answer=0):
    return dict(item=item, q=q, options=options, answer=answer, explain_vi=explain)

def J(item, sentence, natural, explain, fix=None):
    d = dict(item=item, sentence=sentence, natural=natural, explain_vi=explain)
    if fix: d["fix"] = fix
    return d

def RW(item, source, task, must, models, explain):
    return dict(item=item, source=source, task_vi=task,
                must_use=[dict(label=l, pattern=p) for l, p in must], models=models, explain_vi=explain)

def P(item, left, right):
    return dict(item=item, left=left, right=right)

def REFLECT(id):
    return S(id, "reflect", 1, "Tự đánh giá", "Self-rating",
             "Thầy dùng kết quả này để biết khung nào cần ôn thêm. Buổi sau bạn vẫn ôn đủ mọi khung.",
             "Chọn mức độ trung thực cho từng khung.", "Rate each frame honestly.")

def dump(path, meta, sections):
    json.dump(dict(meta=meta, sections=sections), open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
