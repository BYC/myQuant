"""策略模拟盘运行示例。"""

from __future__ import annotations

import argparse
from pathlib import Path

from trading import PaperTradeRunner, load_strategy


SAMPLE_CLOSES = [
    100, 100.5, 101, 101.5, 101, 100.8, 100.2, 99.8, 99.2, 98.9,
    99.1, 99.5, 100.2, 101, 101.8, 102.5, 103, 102.2, 101.6, 101,
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="运行策略模拟盘")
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
    runner = PaperTradeRunner(strategy=strategy, symbol=args.symbol)
    state = runner.on_tick_series(SAMPLE_CLOSES)

    print(f"[PaperTrade] strategy={strategy.name} final_position={state.position}")
    print(f"simulated_trades={state.trades}")


if __name__ == "__main__":
    main()
