"""MiMo API Demo —— 多场景 AI 能力展示

用法：
    python main.py              # 交互式菜单
    python main.py chat         # 多轮对话
    python main.py review       # 代码审查
    python main.py translate    # 智能翻译
    python main.py summarize    # 文档总结
    python main.py all          # 运行全部 Demo
"""

import sys
from demos.chat_demo import chat_demo
from demos.code_review import code_review_demo
from demos.translator import translator_demo
from demos.summarizer import summarizer_demo


DEMOS = {
    "chat": ("多轮对话", chat_demo),
    "review": ("代码审查", code_review_demo),
    "translate": ("智能翻译", translator_demo),
    "summarize": ("文档总结", summarizer_demo),
}


def show_menu():
    print("""
╔══════════════════════════════════════════════════════╗
║           🚀 MiMo API Demo 展示中心                  ║
║         小米 MiMo 大模型能力全景演示                   ║
╚══════════════════════════════════════════════════════╝

请选择要运行的 Demo：
  [1] 多轮对话    —— 上下文理解与对话连贯性
  [2] 代码审查    —— 代码分析、Bug 检测与安全审计
  [3] 智能翻译    —— 中英日韩多语种翻译
  [4] 文档总结    —— 长文本摘要与信息提取
  [5] 全部运行    —— 依次运行所有 Demo
  [0] 退出

当前模型：MiMo-V2.5-Pro（1M 上下文 / MIT 开源）
""")


def main():
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in DEMOS:
            name, func = DEMOS[arg]
            print(f"\n运行 Demo: {name}")
            func()
        elif arg == "all":
            for name, func in DEMOS.values():
                print(f"\n{'=' * 60}")
                print(f"  运行: {name}")
                print("=" * 60)
                func()
                print()
            print("🎉 全部 Demo 运行完毕！")
        else:
            print(f"未知参数: {arg}，可用选项: {list(DEMOS.keys())} / all")
        return

    while True:
        show_menu()
        choice = input("请输入选项 [0-5]: ").strip()

        if choice == "0":
            print("👋 再见！")
            break
        elif choice == "1":
            chat_demo()
        elif choice == "2":
            code_review_demo()
        elif choice == "3":
            translator_demo()
        elif choice == "4":
            summarizer_demo()
        elif choice == "5":
            for name, func in DEMOS.values():
                print(f"\n{'=' * 60}")
                print(f"  运行: {name}")
                print("=" * 60)
                func()
                print()
            print("🎉 全部 Demo 运行完毕！")
        else:
            print("❌ 无效选项，请输入 0-5")

        input("\n按回车键继续...")


if __name__ == "__main__":
    main()
