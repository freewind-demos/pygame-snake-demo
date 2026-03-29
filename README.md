# Pygame 贪吃蛇 Demo

## 简介

用 **Python 3** 与 **Pygame 2** 实现桌面窗口版贪吃蛇，单文件 `main.py`，逻辑与其它 Demo 一致。

## 本机如何运行

需要 **Python 3.10+**（建议 3.11+）。在本目录执行：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

macOS / Linux 若已全局安装 pygame，也可直接 `python3 main.py`。

操作：**方向键** 与 **WASD**；Game Over 后 **空格** 重开；窗口关闭即退出。

## 概念说明

主循环里 `clock.tick(60)` 返回上一帧耗时（毫秒），累加到 `acc` 控制移动间隔。键盘用 `KEYDOWN` 事件改向，避免长按连续触发多方向（与 Godot 版思路一致）。

## 注意事项

若系统无可用字体，`SysFont` 可能回退到默认字体，属正常现象。首次 `pip install pygame` 若编译较慢，可使用带 wheel 的 Python 版本。

## 完整讲解（中文）

Pygame 是最直接的「Python 游戏循环」：`事件 → 更新状态 → 填充背景 → 画矩形 → flip`。贪吃蛇状态仍是列表 + 方向 + 定时步进。若你熟悉 Python 而不想碰 Rust/TS，从这个 Demo 对照其它仓库最省力。
