"""唐奇安通道突破策略。"""

from __future__ import annotations

from strategies.base import BaseStrategy, StrategyContext


class BreakoutStrategy(BaseStrategy):
    """突破近期高点买入，跌破近期低点卖出。"""

    @property
    def name(self) -> str:
        return "breakout"

    def on_bar(self, close_prices: list[float], context: StrategyContext) -> str:
        window = int(self.params.get("window", 20))

        if len(close_prices) <= window:
            return "hold"

        current = close_prices[-1]
        history = close_prices[-(window + 1) : -1]
        upper = max(history)
        lower = min(history)

        if current > upper:
            return "buy"
        if current < lower:
            return "sell"
        return "hold"
