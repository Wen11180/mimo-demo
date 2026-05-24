"""MiMo API 客户端封装 —— 兼容 OpenAI SDK"""

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class MiMoClient:
    """小米 MiMo 大模型 API 客户端"""

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        model: str | None = None,
    ):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "")
        self.base_url = base_url or os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
        self.model = model or os.getenv("MIMO_MODEL", "mimo-v2.5-pro")

        if not self.api_key:
            raise ValueError("请设置 MIMO_API_KEY 环境变量或在初始化时传入 api_key")

        self.client = OpenAI(
            base_url=self.base_url,
            api_key=self.api_key,
        )

    def chat(self, messages: list[dict], temperature: float = 0.7, max_tokens: int = 4096) -> str:
        """发送对话请求，返回回复文本"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content or ""

    def chat_stream(self, messages: list[dict], temperature: float = 0.7, max_tokens: int = 4096):
        """流式对话，逐块返回内容"""
        stream = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=True,
        )
        for chunk in stream:
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content


# 全局单例
_client: MiMoClient | None = None


def get_client() -> MiMoClient:
    global _client
    if _client is None:
        _client = MiMoClient()
    return _client
