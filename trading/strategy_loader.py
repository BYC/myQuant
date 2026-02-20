"""策略配置加载器。"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from strategies import BaseStrategy, create_strategy


DEFAULT_STRATEGY_CONFIG = Path("config/strategy_profiles.json")


def load_strategy(
    strategy_name: str,
    profile_name: str,
    config_path: Path = DEFAULT_STRATEGY_CONFIG,
) -> BaseStrategy:
    """从统一配置中加载策略参数，并实例化策略。"""
    with config_path.open("r", encoding="utf-8") as f:
        config: dict[str, Any] = json.load(f)

    strategy_configs = config.get("strategies", {})
    named_strategy = strategy_configs.get(strategy_name)
    if not named_strategy:
        raise ValueError(f"配置文件中不存在策略: {strategy_name}")

    profiles = named_strategy.get("profiles", {})
    params = profiles.get(profile_name)
    if not params:
        raise ValueError(f"策略 {strategy_name} 下不存在参数模板: {profile_name}")

    return create_strategy(strategy_name, params)
