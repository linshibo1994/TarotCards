"""
AI 解读服务 - 支持多供应商
"""
from __future__ import annotations

import json
import logging
import re
from typing import Any, Dict, List

import httpx
from openai import AsyncOpenAI, BadRequestError
from anthropic import AsyncAnthropic

from app.config import Settings

# 配置日志
logger = logging.getLogger(__name__)

# 全局客户端缓存（按 provider+model+base_url 做单例）
_client_cache: Dict[str, Any] = {}


class AIService:
    """AI 塔罗牌解读服务，支持 OpenAI / Anthropic / OpenAI 兼容供应商"""

    _JSON_CODE_BLOCK_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.S)

    def __init__(self, settings: Settings):
        self.settings = settings
        self.provider = (settings.AI_PROVIDER or "openai").lower()
        self.model = settings.AI_MODEL
        self.api_key = settings.AI_API_KEY
        self.base_url = settings.AI_BASE_URL.strip() or None
        self.max_tokens = settings.AI_MAX_TOKENS
        self.temperature = settings.AI_TEMPERATURE

        self.client = self._init_client()

    def _init_client(self) -> Any:
        """根据供应商初始化客户端（带缓存优化）"""
        # 无有效 API Key 时直接返回 None，后续走降级
        if not self.api_key:
            return None

        # 生成缓存 key
        cache_key = f"{self.provider}:{self.model}:{self.base_url or ''}"

        if cache_key in _client_cache:
            logger.debug(f"复用已缓存的 AI 客户端: {cache_key}")
            return _client_cache[cache_key]

        # OpenAI/兼容供应商改用 httpx，避免 SDK proxies 问题
        if self.provider in ("openai", "custom"):
            _client_cache[cache_key] = None
            logger.info(f"已选择 httpx 直接调用 {self.provider} 接口: model={self.model}")
            return None

        if self.provider == "anthropic":
            kwargs: Dict[str, Any] = {"api_key": self.api_key}
            # Anthropic SDK 0.18.0+ 支持 base_url 参数
            if self.base_url:
                try:
                    kwargs["base_url"] = self.base_url
                except TypeError:
                    logger.warning(f"Anthropic SDK 不支持 base_url 参数，已忽略: {self.base_url}")
            client = AsyncAnthropic(**kwargs)
            _client_cache[cache_key] = client
            logger.info(f"已创建 Anthropic 客户端: model={self.model}")
            return client

        raise ValueError(f"不支持的 AI_PROVIDER: {self.provider}")

    async def generate_interpretation(
        self,
        cards_info: List[Dict[str, Any]],
        spread_info: Dict[str, Any],
        question: str,
    ) -> Dict[str, Any]:
        """生成塔罗牌解读（统一入口）"""
        # 无可用 API Key 或显式关闭时直接返回降级解读，避免网络调用失败
        if not self.api_key or self.provider in ("offline", "disabled", "mock"):
            logger.warning("AI 服务未配置有效 API_KEY，使用降级解读")
            return self._fallback_interpretation(cards_info, spread_info)

        system_prompt = self._build_system_prompt()
        user_prompt = self._build_user_prompt(cards_info, spread_info, question)

        try:
            if self.provider in ("openai", "custom"):
                return await self._openai_interpret(system_prompt, user_prompt)
            if self.provider == "anthropic":
                return await self._anthropic_interpret(system_prompt, user_prompt)
            raise ValueError(f"不支持的 AI_PROVIDER: {self.provider}")
        except Exception as e:
            logger.error(
                f"AI 解读失败 - provider={self.provider}, model={self.model}, "
                f"error_type={type(e).__name__}, error={str(e)[:200]}"
            )
            return self._fallback_interpretation(cards_info, spread_info)

    async def _openai_interpret(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> Dict[str, Any]:
        """OpenAI / OpenAI 兼容供应商解读（带 response_format 自动重试）"""
        if not self.api_key:
            return self._fallback_interpretation([], {})  # 已在外层处理，这里兜底

        base = self.base_url.rstrip("/") if self.base_url else "https://api.openai.com/v1"
        url = f"{base}/chat/completions"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
        }
        # 默认要求返回 JSON 对象，兼容不支持 response_format 的供应商会自动降级
        payload_with_format = dict(payload, response_format={"type": "json_object"})

        async with httpx.AsyncClient(timeout=80) as client:
            resp = await client.post(url, json=payload_with_format, headers=headers)
            # 个别兼容供应商不支持 response_format，出现 400 时回退到普通调用
            if resp.status_code == 400 and "response_format" in resp.text:
                logger.warning("供应商不支持 response_format，已降级为普通请求")
                resp = await client.post(url, json=payload, headers=headers)
            if resp.status_code >= 400:
                body = resp.text[:200]
                # 模型不可用时尝试降级模型一次
                if "model_not_found" in body or resp.status_code in (404, 503):
                    alt_model = "gpt-3.5-turbo"
                    payload_with_format["model"] = alt_model
                    payload["model"] = alt_model
                    logger.warning(f"模型 {self.model} 不可用，尝试降级为 {alt_model}")
                    resp = await client.post(url, json=payload_with_format, headers=headers)
                if resp.status_code >= 400:
                    raise ValueError(f"OpenAI 请求失败 status={resp.status_code}, body={resp.text[:200]}")
            data = resp.json()
            choices = data.get("choices") or []
            if not choices:
                raise ValueError("OpenAI 返回空 choices")
            content = (choices[0].get("message", {}).get("content") or "").strip()

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            logger.warning("OpenAI 返回的内容不是标准 JSON，尝试提取")
            try:
                content = self._extract_json(content)
                return json.loads(content)
            except json.JSONDecodeError:
                logger.warning("无法从响应中提取有效 JSON，返回原文包装")
                return {
                    "summary": content or "AI 返回了非结构化文本，请手动查看原文。",
                    "card_readings": [],
                    "advice": "",
                    "raw_text": content,
                    "is_raw_text": True,
                }

    async def _anthropic_interpret(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> Dict[str, Any]:
        """Anthropic Claude 解读（增强 JSON 解析健壮性）"""
        message = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}],
        )

        # 提取文本内容
        raw_text = ""
        if getattr(message, "content", None):
            first_block = message.content[0]
            raw_text = getattr(first_block, "text", str(first_block))
        else:
            raw_text = str(message)

        # 尝试多种方式解析 JSON
        json_text = raw_text.strip()

        # 第一次尝试：直接解析
        try:
            return json.loads(json_text)
        except json.JSONDecodeError:
            pass

        # 第二次尝试：提取 Markdown 代码块中的 JSON
        try:
            json_text = self._extract_json(json_text)
            return json.loads(json_text)
        except json.JSONDecodeError:
            pass

        # 第三次尝试：查找首尾大括号
        try:
            json_text = self._extract_json_by_braces(json_text)
            return json.loads(json_text)
        except json.JSONDecodeError as e:
            logger.error(f"Anthropic 返回内容无法解析为 JSON: {raw_text[:500]}")
            raise ValueError(f"无法从 Anthropic 响应中提取有效 JSON: {e}")

    def _build_system_prompt(self) -> str:
        """构建塔罗占卜师系统提示词"""
        return """你是一位经验丰富的塔罗师,擅长为用户提供专业、温暖、有建设性的塔罗牌解读。
你的解读应该：
1. 结合牌面的正逆位和传统含义
2. 联系用户的具体问题
3. 分析牌与牌之间的关系和整体能量
4. 给出积极、有启发性的建议
5. 语言优美、富有感染力

请严格只输出 JSON，不要输出任何 Markdown、代码块或额外说明。
输出格式为 JSON:
{
  "summary": "整体解读内容（200-300字）",
  "card_readings": [
    {"position": 1, "reading": "单张牌解读（100-150字）"}
  ],
  "advice": "建议和指引（100-150字）"
}"""

    def _build_user_prompt(
        self,
        cards_info: List[Dict[str, Any]],
        spread_info: Dict[str, Any],
        question: str,
    ) -> str:
        """构建用户提示词（包含牌面信息）"""
        positions = spread_info.get("positions") or []

        cards_description_parts: List[str] = []
        for i, card_data in enumerate(cards_info, 1):
            card = card_data.get("card") or {}
            is_reversed = bool(card_data.get("is_reversed"))
            position_info = positions[i - 1] if i - 1 < len(positions) else {}
            pos_meaning = position_info.get("meaning", "未知含义")

            part_lines = [
                f"位置 {i} - {pos_meaning}:",
                f"牌名: {card.get('name_cn', '')} ({card.get('name_en', '')})",
                f"状态: {'逆位' if is_reversed else '正位'}",
            ]

            meaning = card.get("reversed_meaning") if is_reversed else card.get("upright_meaning")
            if isinstance(meaning, dict):
                keywords = meaning.get("keywords") or []
                if keywords:
                    part_lines.append(f"关键词: {', '.join(keywords)}")

            cards_description_parts.append("\n".join(part_lines))

        cards_description = "\n\n".join(cards_description_parts)

        return f"""牌阵: {spread_info.get('display_name', '')}
用户问题: {question if question else '未指定具体问题'}

抽取的牌面:
{cards_description}

请根据以上信息给出完整的塔罗牌解读。"""

    def _extract_json(self, text: str) -> str:
        """从输出中提取 JSON（兼容 Markdown 代码块）"""
        text = text.strip()

        # 尝试提取 ```json {...} ``` 或 ``` {...} ```
        m = self._JSON_CODE_BLOCK_RE.search(text)
        if m:
            return m.group(1).strip()

        # 尝试提取 { ... }
        return self._extract_json_by_braces(text)

    def _extract_json_by_braces(self, text: str) -> str:
        """通过大括号匹配提取 JSON（支持嵌套）"""
        start = text.find("{")
        if start == -1:
            return text

        # 简单栈匹配，找到完整的 JSON 对象
        brace_count = 0
        in_string = False
        escape_next = False

        for i in range(start, len(text)):
            char = text[i]

            if escape_next:
                escape_next = False
                continue

            if char == '\\':
                escape_next = True
                continue

            if char == '"' and not in_string:
                in_string = True
            elif char == '"' and in_string:
                in_string = False
            elif char == '{' and not in_string:
                brace_count += 1
            elif char == '}' and not in_string:
                brace_count -= 1
                if brace_count == 0:
                    return text[start:i+1].strip()

        # 如果没有找到完整匹配，返回原文本
        return text

    def _fallback_interpretation(
        self,
        cards_info: List[Dict[str, Any]],
        spread_info: Dict[str, Any],
    ) -> Dict[str, Any]:
        """AI 调用失败时的降级解读方案"""
        card_readings: List[Dict[str, Any]] = []

        for i, card_data in enumerate(cards_info, 1):
            card = card_data.get("card") or {}
            is_reversed = bool(card_data.get("is_reversed"))
            meaning = card.get("reversed_meaning") if is_reversed else card.get("upright_meaning")

            general = "暂无解读"
            if isinstance(meaning, dict):
                general = meaning.get("general", general)

            card_readings.append(
                {
                    "position": i,
                    "reading": f"{card.get('name_cn', '')}{'逆位' if is_reversed else '正位'}: {general}",
                }
            )

        return {
            "summary": f"您抽取了{len(cards_info)}张牌，每张牌都有其独特的含义和启示。",
            "card_readings": card_readings,
            "advice": "建议您结合自身情况，深入思考每张牌带来的信息。",
            "is_fallback": True,  # 标记为降级解读
        }


def get_ai_service(settings: Settings) -> AIService:
    """AIService 工厂函数，按当前配置创建服务实例"""
    return AIService(settings)


class FollowUpService:
    """追问对话服务"""

    def __init__(self, settings: Settings):
        self.settings = settings
        self.provider = (settings.AI_PROVIDER or "openai").lower()
        self.model = settings.AI_MODEL
        self.api_key = settings.AI_API_KEY
        self.base_url = settings.AI_BASE_URL.strip() or None
        self.max_tokens = settings.AI_MAX_TOKENS
        self.temperature = settings.AI_TEMPERATURE

        self.client = self._init_client()

    def _init_client(self) -> Any:
        """初始化 AI 客户端"""
        # 无有效 API Key 或显式关闭时，不创建客户端
        if not self.api_key or self.provider in ("offline", "disabled", "mock"):
            return None

        cache_key = f"{self.provider}:{self.model}:{self.base_url or ''}"

        if cache_key in _client_cache:
            return _client_cache[cache_key]

        if self.provider in ("openai", "custom"):
            kwargs: Dict[str, Any] = {"api_key": self.api_key}
            if self.base_url:
                kwargs["base_url"] = self.base_url
            client = AsyncOpenAI(**kwargs)
            _client_cache[cache_key] = client
            return client

        if self.provider == "anthropic":
            kwargs: Dict[str, Any] = {"api_key": self.api_key}
            if self.base_url:
                try:
                    kwargs["base_url"] = self.base_url
                except TypeError:
                    pass
            client = AsyncAnthropic(**kwargs)
            _client_cache[cache_key] = client
            return client

        raise ValueError(f"不支持的 AI_PROVIDER: {self.provider}")

    async def generate_followup_response(
        self,
        reading_context: Dict[str, Any],
        conversation_history: List[Dict[str, str]],
        new_question: str,
    ) -> str:
        """生成追问回复"""
        if not self.api_key or self.provider in ("offline", "disabled", "mock"):
            return self._fallback_followup(reading_context, new_question)
        system_prompt = self._build_followup_system_prompt(reading_context)
        messages = self._build_conversation_messages(conversation_history, new_question)

        try:
            if self.provider in ("openai", "custom"):
                return await self._openai_followup(system_prompt, messages)
            if self.provider == "anthropic":
                return await self._anthropic_followup(system_prompt, messages)
            raise ValueError(f"不支持的 AI_PROVIDER: {self.provider}")
        except Exception as e:
            logger.error(f"追问回复生成失败: {e}")
            return "抱歉，我暂时无法回答这个问题。请稍后再试，或者换一种方式提问。"

    async def _openai_followup(
        self,
        system_prompt: str,
        messages: List[Dict[str, str]],
    ) -> str:
        """OpenAI 追问回复"""
        if not self.api_key:
            return self._fallback_followup({}, messages[-1]["content"] if messages else "")

        base = self.base_url.rstrip("/") if self.base_url else "https://api.openai.com/v1"
        url = f"{base}/chat/completions"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        full_messages = [{"role": "system", "content": system_prompt}] + messages
        payload = {
            "model": self.model,
            "messages": full_messages,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
        }

        async with httpx.AsyncClient(timeout=80) as client:
            resp = await client.post(url, json=payload, headers=headers)
            if resp.status_code >= 400:
                body = resp.text[:200]
                if "model_not_found" in body or resp.status_code in (404, 503):
                    alt_model = "gpt-3.5-turbo"
                    payload["model"] = alt_model
                    logger.warning(f"模型 {self.model} 不可用，追问降级为 {alt_model}")
                    resp = await client.post(url, json=payload, headers=headers)
                if resp.status_code >= 400:
                    raise ValueError(f"OpenAI 请求失败 status={resp.status_code}, body={resp.text[:200]}")
            data = resp.json()
            choices = data.get("choices") or []
            if not choices:
                raise ValueError("OpenAI 返回空 choices")
            return (choices[0].get("message", {}).get("content") or "").strip()

    async def _anthropic_followup(
        self,
        system_prompt: str,
        messages: List[Dict[str, str]],
    ) -> str:
        """Anthropic 追问回复"""
        message = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            system=system_prompt,
            messages=messages,
        )

        if getattr(message, "content", None):
            first_block = message.content[0]
            return getattr(first_block, "text", str(first_block))
        return str(message)

    def _fallback_followup(self, reading_context: Dict[str, Any], new_question: str) -> str:
        """无可用 AI 时的追问降级回复"""
        spread_name = reading_context.get("spread_name") or "牌阵"
        return f"当前未配置可用的 AI 服务。基于{spread_name}的牌面背景，建议您结合之前的解读思考：{new_question}。保持耐心，倾听内心的声音。"

    def _build_followup_system_prompt(self, reading_context: Dict[str, Any]) -> str:
        """构建追问系统提示词"""
        cards_info = reading_context.get("cards", [])
        spread_name = reading_context.get("spread_name", "塔罗牌阵")
        original_question = reading_context.get("question", "")
        interpretation = reading_context.get("interpretation", {})

        cards_desc = []
        for card in cards_info:
            status = "逆位" if card.get("is_reversed") else "正位"
            cards_desc.append(f"- {card.get('name', '')}({status}): {card.get('position_meaning', '')}")

        cards_text = "\n".join(cards_desc) if cards_desc else "无牌面信息"

        return f"""你是一位专业的塔罗师，正在与用户进行占卜后的深入对话。

当前占卜背景：
- 牌阵：{spread_name}
- 用户原始问题：{original_question or '未指定'}
- 抽取的牌面：
{cards_text}

之前的解读摘要：{interpretation.get('summary', '无')}

请根据以上占卜背景，结合用户的追问，给出专业、温暖、有建设性的回答。
回答要求：
1. 紧密结合已抽取的牌面含义
2. 回答用户的具体问题
3. 提供实际可行的建议
4. 语言温和有感染力
5. 回答长度控制在 150-300 字"""

    def _build_conversation_messages(
        self,
        history: List[Dict[str, str]],
        new_question: str,
    ) -> List[Dict[str, str]]:
        """构建对话消息列表"""
        messages = []
        for msg in history:
            messages.append({
                "role": msg.get("role", "user"),
                "content": msg.get("content", "")
            })
        messages.append({"role": "user", "content": new_question})
        return messages


def get_followup_service(settings: Settings) -> FollowUpService:
    """FollowUpService 工厂函数"""
    return FollowUpService(settings)
