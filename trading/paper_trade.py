"""模拟盘模块示例。"""

from __future__ import annotations

from dataclasses import dataclass

from strategies import BaseStrategy, StrategyContext


@dataclass(slots=True)
class PaperTradeState:
    position: int = 0
    trades: int = 0


class PaperTradeRunner:
    """在模拟盘中执行可插拔策略。"""

    def __init__(self, strategy: BaseStrategy, symbol: str) -> None:
        self.strategy = strategy
        self.symbol = symbol

    def on_tick_series(self, close_prices: list[float]) -> PaperTradeState:
        state = PaperTradeState()
        for idx in range(len(close_prices)):
            context = StrategyContext(symbol=self.symbol, bar_index=idx)
            signal = self.strategy.on_bar(close_prices[: idx + 1], context)
            if signal == "buy" and state.position <= 0:
                state.position = 1
                state.trades += 1
            elif signal == "sell" and state.position >= 0:
                state.position = -1
                state.trades += 1
        return state
