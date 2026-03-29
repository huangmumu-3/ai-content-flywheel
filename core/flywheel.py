#!/usr/bin/env python3
"""
AI Content Automation Flywheel - 通用内容自动生成与发布系统

一个可以自我进化的AI内容创作系统，支持：
- 多平台内容生成（小红书、抖音、公众号、B站等）
- 数据驱动的持续优化
- 自动化的内容发布
- 自我进化的提示词系统

Usage:
    python -m core.flywheel --platform xhs --topic "你的主题"
    python -m core.flywheel --platform douyin --topic "你的主题"
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Optional

# 添加项目根目录到路径
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from core.generator import ContentGenerator
from core.publisher import PlatformPublisher
from core.evaluator import ContentEvaluator
from core.evolution import EvolutionEngine
from core.database import ContentDatabase
from core.rag import KnowledgeBase


class Flywheel:
    """AI内容飞轮主类"""
    
    def __init__(self, platform: str, config_path: Optional[str] = None):
        self.platform = platform
        self.config = self._load_config(platform, config_path)
        
        # 初始化各模块
        self.generator = ContentGenerator(self.config)
        self.publisher = PlatformPublisher(platform)
        self.evaluator = ContentEvaluator()
        self.evolution = EvolutionEngine()
        self.database = ContentDatabase()
        self.knowledge_base = KnowledgeBase()
    
    def _load_config(self, platform: str, config_path: Optional[str]) -> dict:
        """加载配置"""
        if config_path and os.path.exists(config_path):
            with open(config_path) as f:
                return json.load(f)
        
        # 默认配置
        default_configs = {
            "xhs": "config/xhs_config.json",
            "douyin": "config/douyin_config.json",
            "公众号": "config/wechat_config.json",
            "bilibili": "config/bilibili_config.json",
        }
        
        config_file = default_configs.get(platform, "config/default_config.json")
        full_path = PROJECT_ROOT / config_file
        
        if os.path.exists(full_path):
            with open(full_path) as f:
                return json.load(f)
        
        return {}
    
    async def generate(self, topic: str, style: str = "default", 
                      word_count: int = 500) -> dict:
        """生成内容"""
        print(f"\n🚀 Step 1/3: 生成{self.platform}内容...")
        
        # 注入知识库
        context = self.knowledge_base.get_context()
        
        # 生成文案
        text = await self.generator.generate_text(
            topic=topic,
            style=style,
            word_count=word_count,
            context=context
        )
        
        # 生成图片
        image = await self.generator.generate_image(topic=topic)
        
        return {
            "topic": topic,
            "title": text.get("title", ""),
            "body": text.get("body", ""),
            "image_path": image.get("path", ""),
            "image_url": image.get("url", ""),
        }
    
    async def publish(self, content: dict, dry_run: bool = False) -> dict:
        """发布内容"""
        print(f"\n📤 Step 2/3: 发布到{self.platform}...")
        
        if dry_run:
            print("  ⚠️ 模拟发布模式")
            return {"status": "dry_run", "content": content}
        
        result = await self.publisher.publish(content)
        return result
    
    def evaluate(self, content_id: str, metrics: dict) -> dict:
        """评估内容"""
        print(f"\n📊 Step 3/3: 评估内容效果...")
        
        score = self.evaluator.calculate_score(metrics)
        
        # 存入数据库
        self.database.save_evaluation(content_id, metrics, score)
        
        return score
    
    def evolve(self, force: bool = False) -> dict:
        """触发进化"""
        print(f"\n🧬 触发进化引擎...")
        
        # 检查是否满足进化条件
        if not force:
            stats = self.database.get_stats()
            if stats.get("total", 0) < 5:
                return {"status": "skipped", "reason": "数据不足"}
        
        # 分析极值样本
        extremes = self.database.get_extreme_samples()
        
        # 生成进化建议
        evolution = self.evolution.analyze(extremes)
        
        return evolution
    
    async def run(self, topic: str, publish: bool = True, 
                  dry_run: bool = False) -> dict:
        """运行完整飞轮"""
        result = {
            "topic": topic,
            "platform": self.platform,
            "steps": {}
        }
        
        # 1. 生成内容
        content = await self.generate(topic)
        result["steps"]["generate"] = content
        
        # 2. 发布内容
        if publish:
            publish_result = await self.publish(content, dry_run)
            result["steps"]["publish"] = publish_result
            
            # 3. 评估（如果发布成功）
            if publish_result.get("status") == "success":
                # 模拟数据（实际应该从平台API获取）
                metrics = {
                    "likes": 0,
                    "collects": 0,
                    "comments": 0,
                }
                score = self.evaluate(topic, metrics)
                result["steps"]["evaluate"] = {"score": score}
        
        return result


async def main():
    parser = argparse.ArgumentParser(
        description="AI Content Automation Flywheel"
    )
    parser.add_argument(
        "--platform", "-p",
        default="xhs",
        choices=["xhs", "douyin", "公众号", "bilibili"],
        help="目标平台"
    )
    parser.add_argument(
        "--topic", "-t",
        required=True,
        help="内容主题"
    )
    parser.add_argument(
        "--style", "-s",
        default="default",
        help="内容风格"
    )
    parser.add_argument(
        "--word-count",
        type=int,
        default=500,
        help="字数"
    )
    parser.add_argument(
        "--no-publish",
        action="store_true",
        help="仅生成，不发布"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="模拟发布"
    )
    parser.add_argument(
        "--config",
        help="自定义配置文件"
    )
    parser.add_argument(
        "--evolve",
        action="store_true",
        help="触发进化"
    )
    
    args = parser.parse_args()
    
    # 初始化飞轮
    flywheel = Flywheel(args.platform, args.config)
    
    # 运行
    result = await flywheel.run(
        topic=args.topic,
        publish=not args.no_publish,
        dry_run=args.dry_run
    )
    
    # 进化
    if args.evolve:
        evolution = flywheel.evolve()
        result["evolution"] = evolution
    
    print(f"\n{'='*50}")
    print(f"✅ 飞轮运行完成！")
    print(f"{'='*50}")
    
    return result


if __name__ == "__main__":
    asyncio.run(main())
