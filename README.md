# myQuant（vn.py 4.3.0 + WebTrader）

这是一个基于 **vn.py 4.3.0** 的量化交易程序骨架，支持通过 **WebTrader WebUI** 进行交易与监控。

## 1. 环境准备

- Python 3.10（建议）
- 可用的 CTP 柜台连接参数（或替换为你实际使用的网关）

安装依赖：

```bash
pip install -r requirements.txt
```

## 2. 配置

### 2.1 WebTrader 配置

编辑 `config/webtrader_settings.json`：

- `host`: WebUI 监听地址
- `port`: WebUI 监听端口
- `gateway`: 网关名称（默认 CTP）
- `connect_setting`: 网关连接参数

### 2.2 策略配置

编辑 `config/strategy_profiles.json`：

- 每个策略单独维护参数模板（profile）
- 回测和模拟盘通过 `strategy + profile` 的方式进行选择加载

内置策略：

- `moving_average_cross`：双均线策略
- `rsi_reversion`：RSI 均值回归策略
- `breakout`：通道突破策略

> 默认示例使用 `vnpy_ctp.CtpGateway`，如需替换其他网关，可在 `run_webtrader.py` 中替换 `add_gateway` 的网关类，并调整配置字段。

## 3. 启动 WebTrader

```bash
python run_webtrader.py
```

指定配置文件：

```bash
python run_webtrader.py --config config/webtrader_settings.json
```

启动后访问：

```text
http://127.0.0.1:9999
```

## 4. 策略运行示例

回测：

```bash
python run_backtest.py --strategy moving_average_cross --profile intraday_fast
```

模拟盘：

```bash
python run_paper_trade.py --strategy rsi_reversion --profile default
```

## 5. 项目结构

```text
.
├── config/
│   ├── strategy_profiles.json
│   └── webtrader_settings.json
├── strategies/
│   ├── base.py
│   ├── breakout.py
│   ├── moving_average_cross.py
│   ├── registry.py
│   └── rsi_reversion.py
├── trading/
│   ├── backtest.py
│   ├── paper_trade.py
│   └── strategy_loader.py
├── run_backtest.py
├── run_paper_trade.py
├── run_webtrader.py
└── README.md
```

## 6. 后续扩展建议

- 接入 vn.py CTA 实盘模块，让策略信号直连订单执行
- 将策略参数和行情源接入数据库，实现动态调参与回放
- 增加日志与异常告警（如企业微信/钉钉通知）
