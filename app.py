from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# ======================== 数据层 ========================
QUESTIONS = [
    # E/I 维度 5题
    {"id": 1,  "dim": "EI", "text": "参加聚会时，你通常：",
     "opts": ["主动结识新朋友，感到充满活力", "看心情，有时活跃有时安静", "更喜欢和熟悉的人待在一起"],
     "scores": [("E", 2), ("E", 0), ("I", 2)]},
    {"id": 2,  "dim": "EI", "text": "空闲时间你更想：",
     "opts": ["约朋友出去玩", "看当天状态再决定", "一个人安静地待着"],
     "scores": [("E", 2), ("E", 0), ("I", 2)]},
    {"id": 3,  "dim": "EI", "text": "面对新的社交场合，你：",
     "opts": ["感到兴奋，期待认识新朋友", "有点紧张但也能慢慢适应", "有些紧张，需要时间适应"],
     "scores": [("E", 2), ("E", 0), ("I", 2)]},
    {"id": 4,  "dim": "EI", "text": "你更享受：",
     "opts": ["团队合作，共同完成目标", "看任务类型，两种都行", "独自钻研，深度思考"],
     "scores": [("E", 2), ("E", 0), ("I", 2)]},
    {"id": 5,  "dim": "EI", "text": "和朋友交流时，你倾向于：",
     "opts": ["想到什么就说什么", "视对象和场合而定", "先在脑中组织好语言再说"],
     "scores": [("E", 2), ("E", 0), ("I", 2)]},
    # S/N 维度 5题
    {"id": 6,  "dim": "SN", "text": "你更看重：",
     "opts": ["具体的事实和细节", "两者都很重要", "整体的可能性和未来趋势"],
     "scores": [("S", 2), ("S", 0), ("N", 2)]},
    {"id": 7,  "dim": "SN", "text": "学习新知识时，你喜欢：",
     "opts": ["从实际案例和实践入手", "理论和实践结合最好", "先理解理论框架和概念"],
     "scores": [("S", 2), ("S", 0), ("N", 2)]},
    {"id": 8,  "dim": "SN", "text": "解决问题时你更倾向于：",
     "opts": ["依靠经验和方法论", "综合经验和灵感的判断", "相信直觉和灵感"],
     "scores": [("S", 2), ("S", 0), ("N", 2)]},
    {"id": 9,  "dim": "SN", "text": "读一本书时你更在意：",
     "opts": ["故事情节和具体描写", "情节和内涵都很吸引我", "书中的隐喻和深层含义"],
     "scores": [("S", 2), ("S", 0), ("N", 2)]},
    {"id": 10, "dim": "SN", "text": "描述一件事时你习惯：",
     "opts": ["按时间顺序，讲清楚来龙去脉", "看事情复杂程度而定", "跳跃式表达，先说重点和感悟"],
     "scores": [("S", 2), ("S", 0), ("N", 2)]},
    # T/F 维度 5题
    {"id": 11, "dim": "TF", "text": "做重要决定时，你更依赖：",
     "opts": ["逻辑分析和客观事实", "理性和感性各占一半", "内心感受和价值观"],
     "scores": [("T", 2), ("T", 0), ("F", 2)]},
    {"id": 12, "dim": "TF", "text": "朋友向你倾诉烦恼，你通常会：",
     "opts": ["帮他分析问题，给出解决建议", "先共情再分析，两者兼顾", "先共情安慰，让他感到被理解"],
     "scores": [("T", 2), ("T", 0), ("F", 2)]},
    {"id": 13, "dim": "TF", "text": "别人认为你更偏向：",
     "opts": ["理性冷静，就事论事", "看情况，可理性也可感性", "情感丰富，重视和谐"],
     "scores": [("T", 2), ("T", 0), ("F", 2)]},
    {"id": 14, "dim": "TF", "text": "面对批评时你更在意：",
     "opts": ["批评内容是否合理准确", "内容与语气我都会在意", "对方的语气和态度是否友善"],
     "scores": [("T", 2), ("T", 0), ("F", 2)]},
    {"id": 15, "dim": "TF", "text": "你更欣赏哪一种领导风格：",
     "opts": ["赏罚分明，以结果为导向", "两者结合、灵活变通", "以人为本，重视团队氛围"],
     "scores": [("T", 2), ("T", 0), ("F", 2)]},
    # J/P 维度 5题
    {"id": 16, "dim": "JP", "text": "对于日常安排，你倾向于：",
     "opts": ["提前制定计划并按计划执行", "有计划但保留调整空间", "保留弹性，见机行事"],
     "scores": [("J", 2), ("J", 0), ("P", 2)]},
    {"id": 17, "dim": "JP", "text": "工作或学习时你更喜欢：",
     "opts": ["有清晰的截止日期和阶段性目标", "大致规划即可，保持一定自由度", "自由探索，随着进度调整方向"],
     "scores": [("J", 2), ("J", 0), ("P", 2)]},
    {"id": 18, "dim": "JP", "text": "收拾房间或整理文件时：",
     "opts": ["喜欢井井有条，每样物品有固定位置", "大概整洁就好，不必太严苛", "随意摆放，能大概找到就行"],
     "scores": [("J", 2), ("J", 0), ("P", 2)]},
    {"id": 19, "dim": "JP", "text": "面对多任务时，你通常：",
     "opts": ["列出优先级，逐项完成", "灵活切换，穿插推进", "一起推进，哪个顺手做哪个"],
     "scores": [("J", 2), ("J", 0), ("P", 2)]},
    {"id": 20, "dim": "JP", "text": "旅行时你更倾向于：",
     "opts": ["提前做好详细攻略", "大致规划，随走随调", "随心所欲，走到哪玩到哪"],
     "scores": [("J", 2), ("J", 0), ("P", 2)]},
]

# MBTI 类型描述
DESCRIPTIONS = {
    "ISTJ": {"name": "物流师", "desc": "务实严谨、责任心强，喜欢有条理的生活。你注重事实和逻辑，是值得信赖的实干家。安静而认真，行事可靠，一丝不苟地把每一件事做到位。"},
    "ISFJ": {"name": "守卫者", "desc": "温暖细腻、忠于职守，默默守护身边的人和事。你观察力敏锐，总能注意到他人的需求，是团队中最稳定的力量。"},
    "INFJ": {"name": "提倡者", "desc": "理想主义而富有洞察力，你相信人性的美好，渴望让世界变得更好。安静的外表下藏着深刻的思想和坚定的信念。"},
    "INTJ": {"name": "建筑师", "desc": "战略思维、独立自信，你擅长从宏观视角规划未来。不被他人左右，对知识有无尽的渴望，是天生的改革者。"},
    "ISTP": {"name": "鉴赏家", "desc": "冷静务实、擅长动手，你享受分析事物如何运作。在危机中保持镇定，喜欢用行动证明一切，是天生的解决问题者。"},
    "ISFP": {"name": "探险家", "desc": "温柔而富有艺术气质，你用独特的审美感知世界。不喜欢冲突，乐于在安静的环境中创造美的事物。"},
    "INFP": {"name": "调停者", "desc": "内心丰富的理想主义者，你追寻生命的真谛和意义。善良而富有创造力，总是能看到每个人身上的闪光点。"},
    "INTP": {"name": "逻辑学家", "desc": "思维敏捷、好奇心旺盛，你喜欢探究事物的本质。对知识有无限渴求，享受在思考中发现新的可能性。"},
    "ESTP": {"name": "企业家", "desc": "精力充沛、敢于冒险，你享受活在当下的快感。善于随机应变，是天生的推销员和谈判高手。"},
    "ESFP": {"name": "表演者", "desc": "热情开朗、感染力强，你是人群中的快乐源泉。享受即兴发挥，用乐观的态度感染周围的每一个人。"},
    "ENFP": {"name": "竞选者", "desc": "充满想象力和热情，你善于在看似无关的事物间建立联系。热爱探索可能性，永远是朋友中的灵感源泉。"},
    "ENTP": {"name": "辩论家", "desc": "聪明好奇、思维灵活，你喜欢在思想的交锋中寻找真理。不畏惧挑战传统，享受智力上的刺激。"},
    "ESTJ": {"name": "总经理", "desc": "高效务实、决策果断，你是天生的组织者。信奉规则与秩序，能把混乱的局面变得井井有条。"},
    "ESFJ": {"name": "执政官", "desc": "热心周到、善于照顾他人，你天生就是社群的粘合剂。重视传统与和谐，让每个身处其中的人都感到温暖。"},
    "ENFJ": {"name": "主人公", "desc": "富有魅力、乐于助人，你用真诚和远见引领他人成长。相信每个人都有潜力，也是最好的倾听者和导师。"},
    "ENTJ": {"name": "指挥官", "desc": "果断勇敢、目标明确，你天生具有领导气质。不畏艰难，擅长制定战略并推动团队向目标前进。"}
}


def calculate_result(answers):
    """根据答案列表计算 MBTI 结果"""
    scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}
    for i, ans in enumerate(answers):
        if i < len(QUESTIONS) and 0 <= ans < 3:
            dim, val = QUESTIONS[i]["scores"][ans]
            scores[dim] += val

    type_code = ""
    type_code += "E" if scores["E"] >= scores["I"] else "I"
    type_code += "S" if scores["S"] >= scores["N"] else "N"
    type_code += "T" if scores["T"] >= scores["F"] else "F"
    type_code += "J" if scores["J"] >= scores["P"] else "P"

    info = DESCRIPTIONS.get(type_code, {"name": "未知类型", "desc": "你的性格类型比较独特。"})

    dims = [
        {"label": "外向 / 内向", "left": "E 外向", "right": "I 内向", "left_score": scores["E"], "right_score": scores["I"],
         "direction": "left" if scores["E"] >= scores["I"] else "right",
         "percentage": round(max(scores["E"], scores["I"]) / (scores["E"] + scores["I"]) * 100) if (scores["E"] + scores["I"]) > 0 else 50},
        {"label": "感觉 / 直觉", "left": "S 感觉", "right": "N 直觉", "left_score": scores["S"], "right_score": scores["N"],
         "direction": "left" if scores["S"] >= scores["N"] else "right",
         "percentage": round(max(scores["S"], scores["N"]) / (scores["S"] + scores["N"]) * 100) if (scores["S"] + scores["N"]) > 0 else 50},
        {"label": "思考 / 情感", "left": "T 思考", "right": "F 情感", "left_score": scores["T"], "right_score": scores["F"],
         "direction": "left" if scores["T"] >= scores["F"] else "right",
         "percentage": round(max(scores["T"], scores["F"]) / (scores["T"] + scores["F"]) * 100) if (scores["T"] + scores["F"]) > 0 else 50},
        {"label": "判断 / 感知", "left": "J 判断", "right": "P 感知", "left_score": scores["J"], "right_score": scores["P"],
         "direction": "left" if scores["J"] >= scores["P"] else "right",
         "percentage": round(max(scores["J"], scores["P"]) / (scores["J"] + scores["P"]) * 100) if (scores["J"] + scores["P"]) > 0 else 50},
    ]

    return {"type": type_code, "name": info["name"], "desc": info["desc"], "dims": dims}


# ======================== 路由 ========================
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/questions")
def get_questions():
    """返回题目列表（不含答案）"""
    qs = [{"id": q["id"], "dim": q["dim"], "text": q["text"], "opts": q["opts"]} for q in QUESTIONS]
    return jsonify({"questions": qs, "total": len(qs)})


@app.route("/api/submit", methods=["POST"])
def submit():
    data = request.get_json()
    answers = data.get("answers", [])
    if len(answers) != len(QUESTIONS):
        return jsonify({"error": f"请回答所有 {len(QUESTIONS)} 道题"}), 400

    # 验证答案范围
    for i, a in enumerate(answers):
        if not isinstance(a, int) or a < 0 or a > 2:
            return jsonify({"error": f"第 {i + 1} 题答案无效"}), 400

    result = calculate_result(answers)
    return jsonify(result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
