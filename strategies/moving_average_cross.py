"""双均线策略。"""

from __future__ import annotations

from strategies.base import BaseStrategy, StrategyContext


class MovingAverageCrossStrategy(BaseStrategy):
    """短均线上穿长均线买入，下穿卖出。"""

    @property
    def name(self) -> str:
        return "moving_average_cross"

    def on_bar(self, close_prices: list[float], context: StrategyContext) -> str:
        short_window = int(self.params.get("short_window", 5))
        long_window = int(self.params.get("long_window", 20))

        if len(close_prices) < long_window:
            return "hold"

        short_ma = sum(close_prices[-short_window:]) / short_window
        long_ma = sum(close_prices[-long_window:]) / long_window

        if short_ma > long_ma:
            return "buy"
        if short_ma < long_ma:
            return "sell"
        return "hold"
