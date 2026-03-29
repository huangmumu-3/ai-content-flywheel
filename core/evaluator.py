"""内容评估器"""

from typing import Dict


class ContentEvaluator:
    """内容效果评估器"""
    
    # 权重配置
    WEIGHTS = {
        "likes": 1,      # 点赞
        "collects": 10,  # 收藏（高权重）
        "comments": 5,   # 评论
        "shares": 8,     # 分享
        "views": 0.01,  # 浏览（低权重）
    }
    
    def __init__(self, weights: Dict[str, float] = None):
        self.weights = weights or self.WEIGHTS
    
    def calculate_score(self, metrics: dict) -> float:
        """
        计算内容得分
        
        Args:
            metrics: 互动数据，如 {"likes": 10, "collects": 5, "comments": 3}
        
        Returns:
            float: 综合得分
        """
        score = 0
        for key, weight in self.weights.items():
            value = metrics.get(key, 0)
            score += value * weight
        
        return score
    
    def get_rating(self, score: float) -> str:
        """根据得分获取评级"""
        if score >= 100:
            return "⭐⭐⭐⭐⭐ 爆款"
        elif score >= 50:
            return "⭐⭐⭐⭐ 优质"
        elif score >= 20:
            return "⭐⭐⭐ 普通"
        elif score >= 10:
            return "⭐⭐ 待优化"
        else:
            return "⭐ 需改进"
    
    def analyze_metrics(self, metrics: dict) -> dict:
        """分析指标，找出优势和改进点"""
        score = self.calculate_score(metrics)
        rating = self.get_rating(score)
        
        analysis = {
            "score": score,
            "rating": rating,
            "metrics": metrics,
            "strengths": [],
            "weaknesses": [],
            "suggestions": []
        }
        
        # 分析优势
        if metrics.get("likes", 0) / max(metrics.get("views", 1), 1) > 0.1:
            analysis["strengths"].append("点赞率高，内容受欢迎")
        
        if metrics.get("collects", 0) / max(metrics.get("likes", 1), 1) > 0.3:
            analysis["strengths"].append("收藏率高，内容有价值")
        
        if metrics.get("comments", 0) > 5:
            analysis["strengths"].append("评论活跃，话题引发讨论")
        
        # 分析劣势
        if metrics.get("likes", 0) < 5:
            analysis["weaknesses"].append("点赞少，标题或开头不够吸引")
        
        if metrics.get("collects", 0) == 0 and metrics.get("likes", 0) > 10:
            analysis["weaknesses"].append("无收藏，内容缺乏实用价值")
        
        if metrics.get("comments", 0) == 0:
            analysis["weaknesses"].append("无评论，结尾 CTA 不够具体")
        
        # 建议
        if "点赞少" in str(analysis["weaknesses"]):
            analysis["suggestions"].append("优化标题，增加数字或情绪词")
        
        if "无收藏" in str(analysis["weaknesses"]):
            analysis["suggestions"].append("增加可操作的干货内容")
        
        if "无评论" in str(analysis["weaknesses"]):
            analysis["suggestions"].append("结尾 CTA 问题要具体化")
        
        return analysis
