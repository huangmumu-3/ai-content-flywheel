# 🤖 AI 内容自动生成飞轮系统

> 一个可以自我进化的 AI 内容创作与发布系统

## ✨ 特性

- 🌀 **自我进化**: 基于数据反馈自动优化提示词，持续提升内容质量
- 🌐 **多平台支持**: 小红书、抖音、公众号、B站一键发布
- 🤖 **AI 驱动**: DeepSeek + SiliconFlow 双引擎，内容图片全自动化
- 📊 **数据分析**: 实时追踪内容效果，智能评估得分
- 🔄 **飞轮模式**: 生成 → 发布 → 评估 → 进化 → 优化，闭环自动化

## 🚀 快速开始

### 安装

```bash
# 克隆项目
git clone https://github.com/yourusername/ai-content-flywheel.git
cd ai-content-flywheel

# 创建虚拟环境
python -m venv .venv
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 配置

```bash
# 复制配置模板
cp config/template.json config/config.json

# 编辑配置，填入你的 API Key
# - DEEPSEEK_API_KEY: DeepSeek API
# - SILICONFLOW_API_KEY: SiliconFlow API
```

### 运行

```bash
# 生成并发布到小红书
python -m core.flywheel --platform xhs --topic "AI工具推荐"

# 仅生成内容，不发布
python -m core.flywheel --platform xhs --topic "AI工具推荐" --no-publish

# 模拟发布
python -m core.flywheel --platform xhs --topic "AI工具推荐" --dry-run

# 触发进化分析
python -m core.flywheel --platform xhs --topic "AI工具推荐" --evolve
```

## 📁 项目结构

```
ai-content-flywheel/
├── core/                    # 核心模块
│   ├── flywheel.py         # 飞轮主程序
│   ├── generator.py        # 内容生成器
│   ├── publisher.py        # 平台发布器
│   ├── evaluator.py        # 效果评估器
│   ├── evolution.py        # 进化引擎
│   ├── database.py         # 数据存储
│   └── rag.py              # 知识库
├── platforms/              # 平台配置
├── prompts/               # 提示词模板
├── config/                # 配置文件
├── data/                  # 数据存储
└── output/                # 输出内容
```

## 🧮 飞轮工作原理

1. **生成**: AI 根据主题和知识库生成内容
2. **发布**: 自动发布到目标平台
3. **评估**: 收集数据，计算得分
4. **进化**: 分析极值样本，生成优化建议
5. **优化**: 更新知识库，下次生成更好

## 📊 数据驱动的进化

系统会自动分析你的内容数据：

- **高分内容**: 分析为什么能获得高赞、高收藏
- **低分内容**: 诊断问题所在
- **进化建议**: 自动生成新的铁律、钩子、避坑指南

## 适用场景

| 场景 | 说明 |
|------|------|
| 小红书种草 | 生成种草文案 + 配图，自动发布 |
| 短视频脚本 | 生成短视频脚本，批量产出 |
| 公众号文章 | 生成公众号推文，配图自动生成 |
| B站投稿 | 生成B站文案，自动化发布 |

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License
