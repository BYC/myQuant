"""RSI 均值回归策略。"""

from __future__ import annotations

from strategies.base import BaseStrategy, StrategyContext


class RsiReversionStrategy(BaseStrategy):
    """RSI 超卖买入，超买卖出。"""

    @property
    def name(self) -> str:
        return "rsi_reversion"

    def on_bar(self, close_prices: list[float], context: StrategyContext) -> str:
        period = int(self.params.get("period", 14))
        oversold = float(self.params.get("oversold", 30))
        overbought = float(self.params.get("overbought", 70))

        if len(close_prices) <= period:
            return "hold"

        gains = 0.0
        losses = 0.0
        recent = close_prices[-(period + 1) :]
        for i in range(1, len(recent)):
            diff = recent[i] - recent[i - 1]
            if diff > 0:
                gains += diff
            else:
                losses -= diff

        avg_gain = gains / period
        avg_loss = losses / period
        if avg_loss == 0:
            rsi = 100
        else:
            rs = avg_gain / avg_loss
            rsi = 100 - (100 / (1 + rs))

        if rsi <= oversold:
            return "buy"
        if rsi >= overbought:
            return "sell"
        return "hold"
