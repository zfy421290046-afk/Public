class KOLEvaluator:
    """
    达人账号快速评估器
    输入各维度得分或数据，自动计算加权总分并给出评级。
    """
    WEIGHTS = {
        'business_match': 0.25,
        'fan_portrait': 0.30,
        'data_health': 0.20,
        'content_quality': 0.15,
        'cooperation': 0.10
    }

    SCORING_GUIDE = {
        'business_match': {
            5: "垂直领域专家",
            4: "强相关领域达人",
            3: "泛生活场景达人",
            2: "弱相关领域",
            1: "完全不相关领域"
        },
        'content_quality': {
            5: "视频制作精良",
            4: "内容质感较好",
            3: "内容质量合格",
            2: "内容粗糙",
            1: "内容低质"
        }
    }

    def __init__(self, kol_name):
        self.kol_name = kol_name
        self.scores = {}

    def set_objective_score(self, dimension, value):
        self.scores[dimension] = min(max(value, 1), 5)

    def set_subjective_score(self, dimension, value):
        self.scores[dimension] = min(max(value, 1), 5)

    def calculate_total_score(self):
        total = 0.0
        for dim, weight in self.WEIGHTS.items():
            total += self.scores.get(dim, 0) * weight
        return round(total, 2)

    def get_evaluation(self):
        total = self.calculate_total_score()
        if total >= 4.5:
            rating = "S（重点推荐）"
        elif total >= 4.0:
            rating = "A（推荐）"
        elif total >= 3.0:
            rating = "B（备选）"
        else:
            rating = "C（不推荐）"
        return {
            "达人名称": self.kol_name,
            "各维度得分": self.scores,
            "加权总分": total,
            "推荐等级": rating
        }


if __name__ == "__main__":
    evaluator = KOLEvaluator("示例达人")
    evaluator.set_objective_score('fan_portrait', 4.2)
    evaluator.set_objective_score('data_health', 4.5)
    evaluator.set_subjective_score('business_match', 4)
    evaluator.set_subjective_score('content_quality', 5)
    evaluator.set_subjective_score('cooperation', 3)

    result = evaluator.get_evaluation()
    print(result)

