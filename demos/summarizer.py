"""文档总结 Demo —— 展示 MiMo 的长文本理解和摘要能力"""

from mimo_client import get_client

LONG_ARTICLE = """
小米 MiMo-V2.5 系列模型于 2026 年 4 月 28 日正式开源，采用 MIT 开源协议，
支持商用部署和二次训练，无需额外授权。

在架构方面，MiMo-V2.5 采用了先进的 Mixture of Experts (MoE) 架构，
能够在推理时仅激活部分参数，从而在保持高性能的同时大幅降低计算成本。
其中旗舰型号 MiMo-V2.5-Pro 拥有超过 1 万亿总参数，上下文窗口达到
100 万 token，原生支持文本、图像、视频、音频等多种模态的输入和输出。

在性能评测方面，MiMo-V2.5-Pro 在多个主流基准测试中表现优异。
在 MMLU-Pro 测试中取得了 81.2 分的成绩，在 MATH-500 数学推理测试中
达到 96.8 分，在 HumanEval 代码生成测试中获得 93.9 分。这些成绩使其
跻身全球顶尖开源模型之列，与 GPT-4o、Claude 4 Sonnet 等闭源模型
处于同一梯队。

在中文能力方面，MiMo-V2.5 系列表现尤为突出。得益于小米在中文语料上的
深度优化，模型在中文理解、生成、翻译等任务上的表现超越了多数国际模型。
在 C-Eval 和 CMMLU 等中文基准测试中，MiMo-V2.5-Pro 均取得了领先成绩。

在开发者生态方面，小米同步启动了 MiMo Orbit 百万亿 Token 激励计划，
在 30 天内向全球 AI 开发者免费发放 100 万亿 Token。同时，模型 API 完全
兼容 OpenAI 协议，开发者可以使用现有的 OpenAI SDK 无缝切换，极大降低了
迁移成本。

在应用场景方面，MiMo-V2.5 适用于代码生成与审查、内容创作与翻译、
数据分析与报告、智能客服与对话系统、教育培训与知识问答、以及多模态
内容理解等多种场景。凭借其开源、高性能、低成本的特点，MiMo-V2.5 正在
成为 AI 应用开发者的重要选择之一。
"""


def summarizer_demo():
    client = get_client()

    print("=" * 60)
    print("📄 MiMo 文档总结 Demo")
    print("=" * 60)

    print(f"\n📖 原文长度：{len(LONG_ARTICLE)} 字符")
    print("-" * 40)
    print(LONG_ARTICLE.strip())
    print("-" * 40)

    # 任务 1：一句话总结
    messages = [
        {"role": "system", "content": "你是一个专业的内容分析师，请按要求总结文本。用中文回答。"},
        {"role": "user", "content": f"请用一句话总结以下内容的核心要点：\n\n{LONG_ARTICLE}"},
    ]
    print("\n📌 一句话总结：")
    result = client.chat(messages, temperature=0.3)
    print(result)

    # 任务 2：结构化摘要
    messages = [
        {"role": "system", "content": "你是一个专业的内容分析师，请按要求总结文本。用中文回答。"},
        {
            "role": "user",
            "content": f"请用 Markdown 列表形式，提取以下内容的 5 个关键信息点：\n\n{LONG_ARTICLE}",
        },
    ]
    print("\n📌 关键信息点：")
    result = client.chat(messages, temperature=0.3)
    print(result)

    # 任务 3：生成 TL;DR + 标签
    messages = [
        {"role": "system", "content": "你是一个专业的内容分析师，请按要求总结文本。用中文回答。"},
        {
            "role": "user",
            "content": f"请为以下内容生成：1) 一个 TL;DR（太长不看版）2) 3-5 个关键词标签\n\n{LONG_ARTICLE}",
        },
    ]
    print("\n📌 TL;DR + 标签：")
    result = client.chat(messages, temperature=0.3)
    print(result)

    print("=" * 60)
    print("✅ 文档总结 Demo 完成！")
    print("=" * 60)


if __name__ == "__main__":
    summarizer_demo()
