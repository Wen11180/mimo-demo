"""智能翻译 Demo —— 展示 MiMo 的多语言翻译能力"""

from mimo_client import get_client

SAMPLE_TEXTS = {
    "技术文档": """
    Retrieval-Augmented Generation (RAG) is a technique that enhances
    large language models by retrieving relevant documents from a knowledge
    base before generating responses. This approach significantly reduces
    hallucinations and improves factual accuracy.
    """,
    "商务邮件": """
    Dear Team, I'm pleased to announce that our Q2 results have exceeded
    expectations. Revenue grew by 23% year-over-year, and our customer
    satisfaction score reached an all-time high of 94. Let's keep up the
    momentum in Q3.
    """,
    "日常对话": """
    I've been thinking about learning Rust lately. It seems like a great
    language for systems programming, but the learning curve looks pretty
    steep. Do you have any tips for getting started?
    """,
}

TRANSLATION_TASKS = [
    ("中译英", "请将以下中文翻译成自然流畅的英文：\n\n人工智能正在深刻改变我们的生活方式。从智能助手到自动驾驶，从医疗诊断到金融风控，AI技术已经渗透到社会的各个角落。然而，随着技术的快速发展，我们也需要认真思考AI伦理和安全性问题。"),
    ("英译中", f"请将以下英文翻译成自然流畅的中文：\n\n{SAMPLE_TEXTS['技术文档']}"),
    ("多语种", "请将以下英文分别翻译成中文、日文、韩文，用三个段落呈现：\n\nMachine learning is the study of computer algorithms that improve automatically through experience. It is seen as a subset of artificial intelligence."),
]


def translator_demo():
    client = get_client()

    print("=" * 60)
    print("🌐 MiMo 智能翻译 Demo")
    print("=" * 60)

    for task_name, content in TRANSLATION_TASKS:
        print(f"\n📝 任务 [{task_name}]")
        print("-" * 40)

        messages = [
            {"role": "system", "content": "你是一个专业翻译，翻译准确、自然、符合目标语言习惯。"},
            {"role": "user", "content": content},
        ]

        # 使用流式输出展示翻译过程
        for chunk in client.chat_stream(messages, temperature=0.3):
            print(chunk, end="", flush=True)

        print()

    print("=" * 60)
    print("✅ 智能翻译 Demo 完成！")
    print("=" * 60)


if __name__ == "__main__":
    translator_demo()
