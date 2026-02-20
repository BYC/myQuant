"""策略回测运行示例。"""

from __future__ import annotations

import argparse
from pathlib import Path

from trading import BacktestRunner, load_strategy


SAMPLE_CLOSES = [
    100, 101, 102, 101, 100, 99, 98, 99, 100, 101,
    103, 104, 102, 101, 100, 102, 104, 106, 105, 104,
    107, 109, 108, 106, 105, 104, 102, 100, 101, 103,
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="运行策略回测")
    parser.add_argument("--strategy", required=True, help="策略名称")
    parser.add_argument("--profile", required=True, help="策略参数模板")
    parser.add_argument("--symbol", default="rb2401", help="交易标的")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config/strategy_profiles.json"),
        help="策略配置文件",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    strategy = load_strategy(args.strategy, args.profile, args.config)
    runner = BacktestRunner(strategy=strategy, symbol=args.symbol)
    result = runner.run(SAMPLE_CLOSES)

    print(f"[Backtest] strategy={strategy.name} bars={result.total_bars}")
    print(f"buy_signals={result.buy_signals}, sell_signals={result.sell_signals}")


if __name__ == "__main__":
    main()
