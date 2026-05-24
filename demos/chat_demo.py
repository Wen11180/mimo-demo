"""基础对话 Demo —— 展示 MiMo 的多轮对话能力"""

from mimo_client import get_client


def chat_demo():
    client = get_client()

    print("=" * 60)
    print("🤖 MiMo 多轮对话 Demo")
    print("=" * 60)

    # 系统提示词设定 AI 角色
    messages = [
        {"role": "system", "content": "你是一个专业的技术顾问，擅长用简洁清晰的方式解释复杂概念。请用中文回答。"},
    ]

    questions = [
        "请用一句话解释什么是大语言模型？",
        "那它和传统搜索引擎有什么本质区别？",
        "如果一个初学者想学 AI 开发，你推荐哪三门课？",
    ]

    for i, q in enumerate(questions, 1):
        messages.append({"role": "user", "content": q})
        print(f"\n👤 用户 [{i}]: {q}")
        print("-" * 40)

        reply = client.chat(messages)
        messages.append({"role": "assistant", "content": reply})
        print(f"🤖 MiMo [{i}]: {reply}")

    print("\n" + "=" * 60)
    print("✅ 多轮对话 Demo 完成！MiMo 保持了上下文一致性。")
    print("=" * 60)


if __name__ == "__main__":
    chat_demo()
