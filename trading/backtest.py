"""回测模块示例。"""

from __future__ import annotations

from dataclasses import dataclass

from strategies import BaseStrategy, StrategyContext


@dataclass(slots=True)
class BacktestResult:
    total_bars: int
    buy_signals: int
    sell_signals: int


class BacktestRunner:
    """在回测中执行可插拔策略。"""

    def __init__(self, strategy: BaseStrategy, symbol: str) -> None:
        self.strategy = strategy
        self.symbol = symbol

    def run(self, close_prices: list[float]) -> BacktestResult:
        buy_signals = 0
        sell_signals = 0
        for idx in range(len(close_prices)):
            context = StrategyContext(symbol=self.symbol, bar_index=idx)
            signal = self.strategy.on_bar(close_prices[: idx + 1], context)
            if signal == "buy":
                buy_signals += 1
            elif signal == "sell":
                sell_signals += 1

        return BacktestResult(
            total_bars=len(close_prices),
            buy_signals=buy_signals,
            sell_signals=sell_signals,
        )
