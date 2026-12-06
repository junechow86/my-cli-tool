# my-cli-tool

一个轻量的 Python 命令行工具箱，目前包含 `hello` 和 `add` 两个子命令。

## 安装

```bash
pip install -e .
# 需要跑测试时
pip install -e ".[dev]"
```

## 使用

```bash
my-cli-tool hello            # Hello, world!
my-cli-tool hello doubao     # Hello, doubao!
my-cli-tool add 1 2 3        # 6
my-cli-tool --version
```

不安装也可以直接运行：

```bash
PYTHONPATH=src python -m my_cli_tool hello
```

## 测试

```bash
pytest -q
```

## 目录结构

```
my-cli-tool/
├── pyproject.toml
├── src/my_cli_tool/
│   ├── __init__.py
│   ├── __main__.py
│   └── cli.py
└── tests/test_cli.py
```
