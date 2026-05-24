"""代码审查 Demo —— 展示 MiMo 的代码理解和分析能力"""

from mimo_client import get_client


SAMPLE_CODE = '''
def calculate_total(items):
    total = 0
    for item in items:
        if item["price"] > 0:
            total = total + item["price"] * item.get("quantity", 1)
        else:
            print("警告：发现负价格")
    return total

def get_user_by_id(user_id):
    # 从数据库查询用户
    query = "SELECT * FROM users WHERE id = " + user_id
    return execute_query(query)

def execute_query(sql):
    import sqlite3
    conn = sqlite3.connect("app.db")
    return conn.execute(sql).fetchall()
'''


def code_review_demo():
    client = get_client()

    print("=" * 60)
    print("🔍 MiMo 代码审查 Demo")
    print("=" * 60)

    messages = [
        {
            "role": "system",
            "content": """你是一个资深代码审查专家。请审查用户提供的代码，从以下维度分析：
1. 潜在的 Bug
2. 安全漏洞
3. 代码风格和可读性问题
4. 改进建议（给出修改后的代码）

请用中文回答，每个问题标注严重程度（🔴严重 🟡中等 🟢轻微）。""",
        },
        {
            "role": "user",
            "content": f"请审查以下 Python 代码：\n```python\n{SAMPLE_CODE}\n```",
        },
    ]

    print("\n📋 提交审查的代码：")
    print("-" * 40)
    print(SAMPLE_CODE)
    print("-" * 40)

    print("\n⏳ 正在审查中...\n")

    # 流式输出审查结果
    print("📊 审查结果：")
    print("=" * 60)
    for chunk in client.chat_stream(messages):
        print(chunk, end="", flush=True)

    print("\n" + "=" * 60)
    print("✅ 代码审查 Demo 完成！")
    print("=" * 60)


if __name__ == "__main__":
    code_review_demo()
