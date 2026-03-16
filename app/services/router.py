from __future__ import annotations

import re

LEGAL_KEYWORDS = ["法律", "合同", "诉讼", "仲裁", "赔偿", "劳动法", "违约", "律师"]
TRAVEL_KEYWORDS = ["旅游", "景点", "美食", "打卡", "必打卡", "游玩", "吃什么"]


def route_agent(query: str) -> str:
    """
    Simple rule-based routing:
    - if contains legal-related keywords -> legal
    - elif contains travel-related keywords -> travel
    - else -> main
    """
    normalized = re.sub(r"\s+", "", query.lower())

    if any(kw in normalized for kw in LEGAL_KEYWORDS):
        return "legal"
    if any(kw in normalized for kw in TRAVEL_KEYWORDS):
        return "travel"
    return "main"

