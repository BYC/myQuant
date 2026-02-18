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

编辑 `config/webtrader_settings.json`：

- `host`: WebUI 监听地址
- `port`: WebUI 监听端口
- `gateway`: 网关名称（默认 CTP）
- `connect_setting`: 网关连接参数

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

## 4. 项目结构

```text
.
├── config/
│   └── webtrader_settings.json
├── requirements.txt
├── run_webtrader.py
└── README.md
```

## 5. 后续扩展建议

- 增加日志与异常告警（如企业微信/钉钉通知）
- 接入策略应用（CTA、Portfolio、Option 等）
- 通过 Docker/系统服务（systemd/supervisor）实现守护运行
