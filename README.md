# MiMo API Demo

🚀 小米 MiMo 大模型 API 多场景能力演示项目

本项目展示了 **小米 MiMo-V2.5-Pro** 大语言模型在多个实际场景中的表现，完全兼容 OpenAI SDK，开箱即用。

## 功能 Demo

| Demo | 说明 | 展示能力 |
|------|------|----------|
| 多轮对话 | 上下文感知的连续对话 | 语义理解、上下文记忆 |
| 代码审查 | Python 代码安全与质量审查 | 代码分析、漏洞检测、优化建议 |
| 智能翻译 | 中英日韩多语种互译 | 多语言能力、领域翻译 |
| 文档总结 | 长文本摘要与信息提取 | 长上下文理解、结构化输出 |

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key

从 [小米 MiMo 开放平台](https://platform.xiaomimimo.com/console/plan-manage) 获取 API Key。

```bash
cp .env.example .env
# 编辑 .env 填入你的 API Key
```

### 3. 运行 Demo

```bash
# 交互式菜单
python main.py

# 或直接运行指定 Demo
python main.py chat        # 多轮对话
python main.py review      # 代码审查
python main.py translate   # 智能翻译
python main.py summarize   # 文档总结
python main.py all         # 全部运行
```

## 关于 MiMo 模型

- **模型**: MiMo-V2.5-Pro（万亿参数 MoE 架构）
- **上下文窗口**: 1,000,000 tokens
- **开源协议**: MIT（支持商用、二次训练）
- **多模态**: 原生支持文本 / 图像 / 视频 / 音频
- **API 兼容**: 完全兼容 OpenAI SDK，零成本迁移

## 项目结构

```
mimo-demo/
├── main.py              # 主入口（交互式菜单）
├── mimo_client.py       # MiMo API 客户端封装
├── requirements.txt     # Python 依赖
├── .env.example         # 环境变量模板
├── README.md
└── demos/
    ├── chat_demo.py     # 多轮对话 Demo
    ├── code_review.py   # 代码审查 Demo
    ├── translator.py    # 智能翻译 Demo
    └── summarizer.py    # 文档总结 Demo
```

## License

MIT
