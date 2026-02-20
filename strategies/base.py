"""策略基类定义。"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class StrategyContext:
    """策略运行时上下文。"""

    symbol: str
    bar_index: int


class BaseStrategy(ABC):
    """策略抽象类，统一回测和模拟盘调用方式。"""

    def __init__(self, params: dict[str, Any]) -> None:
        self.params = params

    @property
    @abstractmethod
    def name(self) -> str:
        """策略名称。"""

    @abstractmethod
    def on_bar(self, close_prices: list[float], context: StrategyContext) -> str:
        """每根 K 线触发，返回 buy/sell/hold。"""
