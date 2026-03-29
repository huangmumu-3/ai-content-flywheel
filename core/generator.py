"""内容生成器 - 支持多模型"""

import os
import json
import requests
from typing import Dict, Optional


class ContentGenerator:
    """AI内容生成器"""
    
    def __init__(self, config: dict):
        self.config = config
        self.text_api = config.get("text_api", "deepseek")
        self.image_api = config.get("image_api", "siliconflow")
        
        # API Keys
        self.deepseek_key = os.environ.get(
            "DEEPSEEK_API_KEY", 
            config.get("deepseek_api_key", "")
        )
        self.siliconflow_key = os.environ.get(
            "SILICONFLOW_API_KEY",
            config.get("siliconflow_api_key", "")
        )
    
    async def generate_text(self, topic: str, style: str = "default",
                           word_count: int = 500, context: str = "") -> dict:
        """生成文本内容"""
        
        # 读取提示词模板
        prompt_path = os.path.join(
            os.path.dirname(__file__), 
            "../prompts", 
            f"{self.text_api}_template.txt"
        )
        
        if os.path.exists(prompt_path):
            with open(prompt_path) as f:
                template = f.read()
        else:
            template = self._get_default_template(style)
        
        # 填充模板
        prompt = template.format(
            topic=topic,
            word_count=word_count,
            context=context
        )
        
        # 调用 API
        if self.text_api == "deepseek":
            return await self._call_deepseek(prompt)
        else:
            return await self._call_openai(prompt)
    
    async def _call_deepseek(self, prompt: str) -> dict:
        """调用 DeepSeek API"""
        response = requests.post(
            "https://api.deepseek.com/chat/completions",
            headers={
                "Authorization": f"Bearer {self.deepseek_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "deepseek-chat",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7
            },
            timeout=60
        )
        
        result = response.json()
        content = result["choices"][0]["message"]["content"]
        
        # 解析标题和正文
        lines = content.split("\n")
        title = lines[0].replace("*", "").strip()
        if "标题" in title:
            title = title.split("：", 1)[-1].strip()
        
        body = "\n".join(lines[1:]).replace("*", "").strip()
        
        return {"title": title, "body": body}
    
    async def _call_openai(self, prompt: str) -> dict:
        """调用 OpenAI API"""
        # 类似实现...
        return {"title": "", "body": ""}
    
    async def generate_image(self, topic: str) -> dict:
        """生成图片"""
        
        # 读取图片提示词模板
        prompt_path = os.path.join(
            os.path.dirname(__file__),
            "../prompts",
            "image_template.txt"
        )
        
        if os.path.exists(prompt_path):
            with open(prompt_path) as f:
                template = f.read()
        else:
            template = "小红书封面图，主题：{topic}。清新风格，高质量，正方形构图。"
        
        image_prompt = template.format(topic=topic)
        
        # 调用 SiliconFlow
        response = requests.post(
            "https://api.siliconflow.cn/v1/images/generations",
            headers={
                "Authorization": f"Bearer {self.siliconflow_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "Kwai-Kolors/Kolors",
                "prompt": image_prompt,
                "size": "1024x1024",
                "n": 1
            },
            timeout=120
        )
        
        result = response.json()
        image_url = result["data"][0]["url"]
        
        # 下载图片
        image_data = requests.get(image_url, timeout=60)
        
        # 保存图片
        output_dir = os.path.join(os.path.dirname(__file__), "../output")
        os.makedirs(output_dir, exist_ok=True)
        
        import hashlib
        filename = hashlib.md5(topic.encode()).hexdigest()[:8] + ".png"
        image_path = os.path.join(output_dir, filename)
        
        with open(image_path, "wb") as f:
            f.write(image_data.content)
        
        return {"path": image_path, "url": image_url}
    
    def _get_default_template(self, style: str) -> str:
        """获取默认提示词模板"""
        templates = {
            "default": """请以"{topic}"为主题，写一篇约{word_count}字的{style}内容。

要求：
1. 标题吸引人，含数字和情绪词
2. 开头有强力钩子
3. 正文结构清晰，分段说明
4. 结尾有互动 CTA

请直接输出内容：""",
            "xhs": """你是一个小红书爆款写手，请以"{topic}"为主题，写一篇 {word_count} 字左右的笔记。

要求：
1. 标题15-20字，含Emoji
2. 开头直击痛点或疑问
3. 每段有具体数字
4. 话题标签5-8个
5. 结尾有互动问题

请直接输出内容：""",
        }
        return templates.get(style, templates["default"])


class ImageGenerator:
    """图片生成器"""
    
    def __init__(self, config: dict):
        self.config = config
        self.api_key = config.get("siliconflow_api_key", "")
    
    async def generate(self, prompt: str, size: str = "1024x1024") -> dict:
        """生成图片"""
        # 与 ContentGenerator.generate_image 类似
        pass
