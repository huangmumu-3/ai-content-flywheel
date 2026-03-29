"""RAG 知识库模块"""

import os
from pathlib import Path
from typing import Dict, List


class KnowledgeBase:
    """知识库管理"""
    
    def __init__(self, kb_path: str = None):
        if kb_path is None:
            kb_path = Path(__file__).parent.parent / "prompts" / "knowledge_base.txt"
        
        self.kb_path = str(kb_path)
        self._ensure_exists()
    
    def _ensure_exists(self):
        """确保知识库文件存在"""
        if not os.path.exists(self.kb_path):
            Path(self.kb_path).parent.mkdir(parents=True, exist_ok=True)
            with open(self.kb_path, "w") as f:
                f.write(self._get_default_knowledge())
    
    def _get_default_knowledge(self) -> str:
        """获取默认知识库内容"""
        return """# AI内容创作知识库

## 铁律
1. 标题必须在前5字包含核心关键词
2. 开头必须有强力钩子（疑问句或数据）
3. 每段必须包含具体数字
4. 结尾CTA必须具体化

## 钩子
1. 数字+利益点（"这3个方法"）
2. 身份标签+痛点（"大学生，XX"）
3. 争议性观点（"我决定XX"）

## 避坑
1. 标题不超20字
2. 正文不超1000字
3. 不使用括号修饰
"""

    def get_context(self) -> str:
        """获取知识库上下文"""
        if os.path.exists(self.kb_path):
            with open(self.kb_path) as f:
                return f.read()
        return ""
    
    def add_entry(self, category: str, content: str):
        """添加知识库条目"""
        with open(self.kb_path, "a") as f:
            f.write(f"\n## {category}\n")
            f.write(f"{content}\n")
    
    def update_from_evolution(self, evolution_log: dict):
        """从进化记录更新知识库"""
        suggestions = evolution_log.get("suggestions", {})
        
        # 添加新铁律
        for iron in suggestions.get("new_irons", []):
            self.add_entry("铁律", iron)
        
        # 添加新钩子
        for hook in suggestions.get("new_hooks", []):
            self.add_entry("钩子", hook)
        
        # 添加新避坑
        for pitfall in suggestions.get("new_pitfalls", []):
            self.add_entry("避坑", pitfall)
