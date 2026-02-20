"""策略注册与实例化。"""

from __future__ import annotations

from typing import Type

from strategies.base import BaseStrategy
from strategies.breakout import BreakoutStrategy
from strategies.moving_average_cross import MovingAverageCrossStrategy
from strategies.rsi_reversion import RsiReversionStrategy

STRATEGY_REGISTRY: dict[str, Type[BaseStrategy]] = {
    "moving_average_cross": MovingAverageCrossStrategy,
    "rsi_reversion": RsiReversionStrategy,
    "breakout": BreakoutStrategy,
}


def create_strategy(name: str, params: dict) -> BaseStrategy:
    """根据名称创建策略。"""
    strategy_cls = STRATEGY_REGISTRY.get(name)
    if not strategy_cls:
        available = ", ".join(sorted(STRATEGY_REGISTRY.keys()))
        raise ValueError(f"未知策略: {name}，可选策略: {available}")
    return strategy_cls(params)
