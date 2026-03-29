"""进化引擎"""

import json
from typing import Dict, List


class EvolutionEngine:
    """内容进化引擎"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key
    
    def analyze(self, extreme_samples: dict) -> dict:
        """
        分析极值样本，生成进化建议
        
        Args:
            extreme_samples: 包含 top 和 bottom 列表的字典
        
        Returns:
            dict: 进化建议
        """
        top = extreme_samples.get("top", [])
        bottom = extreme_samples.get("bottom", [])
        
        # 分析高分特征
        high_score_patterns = self._analyze_patterns(top, "high")
        
        # 分析低分特征
        low_score_patterns = self._analyze_patterns(bottom, "low")
        
        # 生成建议
        suggestions = {
            "new_irons": self._generate_irons(high_score_patterns, low_score_patterns),
            "new_hooks": self._generate_hooks(high_score_patterns),
            "new_pitfalls": self._generate_pitfalls(low_score_patterns),
        }
        
        return {
            "high_patterns": high_score_patterns,
            "low_patterns": low_score_patterns,
            "suggestions": suggestions
        }
    
    def _analyze_patterns(self, samples: List[dict], score_type: str) -> dict:
        """分析样本模式"""
        if not samples:
            return {}
        
        patterns = {
            "score_type": score_type,
            "count": len(samples),
            "avg_likes": sum(s.get("likes", 0) for s in samples) / len(samples),
            "avg_collects": sum(s.get("collects", 0) for s in samples) / len(samples),
            "avg_comments": sum(s.get("comments", 0) for s in samples) / len(samples),
            "topics": [s.get("topic", "") for s in samples if s.get("topic")],
            "titles": [s.get("title", "") for s in samples if s.get("title")],
        }
        
        return patterns
    
    def _generate_irons(self, high: dict, low: dict) -> List[str]:
        """生成新铁律"""
        irons = []
        
        # 基于数据分析
        if high.get("avg_collects", 0) > 3:
            irons.append("内容必须包含可操作的干货清单，提升收藏率")
        
        if high.get("avg_comments", 0) > 3:
            irons.append("结尾CTA必须具体化，提出有争议或具体的问题")
        
        if low.get("avg_likes", 0) < 5:
            irons.append("标题必须在前5字包含核心关键词或身份标签")
        
        return irons
    
    def _generate_hooks(self, high: dict) -> List[str]:
        """生成新钩子"""
        hooks = []
        
        # 分析高分标题
        titles = high.get("titles", [])
        if titles:
            # 提取数字
            has_numbers = any(any(c.isdigit() for c in t) for t in titles)
            if has_numbers:
                hooks.append("标题含数字能显著提升点击率")
        
        return hooks
    
    def _generate_pitfalls(self, low: dict) -> List[str]:
        """生成避坑指南"""
        pitfalls = []
        
        if low.get("avg_comments", 0) == 0:
            pitfalls.append("避免泛泛的CTA，如'评论区聊聊'")
        
        if low.get("avg_collects", 0) == 0:
            pitfalls.append("避免纯理论，要提供可操作的具体建议")
        
        return pitfalls
    
    def generate_prompt_evolution(self, suggestions: dict) -> str:
        """生成进化后的提示词"""
        prompt = """
## 进化记录（自动生成）

### 新增铁律
"""
        for iron in suggestions.get("new_irons", []):
            prompt += f"- {iron}\n"
        
        prompt += """
### 新增钩子
"""
        for hook in suggestions.get("new_hooks", []):
            prompt += f"- {hook}\n"
        
        prompt += """
### 新增避坑
"""
        for pitfall in suggestions.get("new_pitfalls", []):
            prompt += f"- {pitfall}\n"
        
        return prompt
