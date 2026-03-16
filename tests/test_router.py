import pytest

from app.services.router import route_agent


@pytest.mark.parametrize(
    "query,expected",
    [
        ("我想咨询一下劳动合同问题", "legal"),
        ("公司违反劳动法怎么办", "legal"),
        ("去成都旅游有哪些必打卡的景点", "travel"),
        ("广州有哪些好吃的本地美食", "travel"),
        ("今天天气不错，陪我聊聊天", "main"),
    ],
)
def test_route_agent_basic(query: str, expected: str) -> None:
    assert route_agent(query) == expected

