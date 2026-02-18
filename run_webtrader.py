"""vn.py 4.3.0 + WebTrader 启动脚本。"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from vnpy.event import EventEngine
from vnpy.trader.engine import MainEngine

from vnpy_ctp import CtpGateway
from vnpy_webtrader import WebTraderApp, start_server


def load_settings(path: Path) -> dict[str, Any]:
    """加载 JSON 配置文件。"""
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def create_main_engine() -> tuple[MainEngine, EventEngine]:
    """创建主引擎并注册网关和 WebTrader 应用。"""
    event_engine = EventEngine()
    main_engine = MainEngine(event_engine)

    main_engine.add_gateway(CtpGateway)
    main_engine.add_app(WebTraderApp)

    return main_engine, event_engine


def run(config_path: Path) -> None:
    """按配置启动 WebTrader。"""
    settings = load_settings(config_path)

    host = settings.get("host", "0.0.0.0")
    port = int(settings.get("port", 9999))
    gateway_name = settings.get("gateway", "CTP")
    connect_setting = settings.get("connect_setting", {})

    main_engine, event_engine = create_main_engine()

    if connect_setting:
        main_engine.connect(connect_setting, gateway_name)

    print(f"WebTrader 启动中: http://{host}:{port}")
    start_server(main_engine, event_engine, host=host, port=port)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="使用 vn.py 4.3.0 启动支持 WebTrader WebUI 的量化交易服务"
    )
    parser.add_argument(
        "-c",
        "--config",
        type=Path,
        default=Path("config/webtrader_settings.json"),
        help="JSON 配置文件路径",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run(args.config)


if __name__ == "__main__":
    main()
