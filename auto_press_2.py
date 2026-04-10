#!/usr/bin/env python3
"""
随机间隔按下数字键 2。

用途：在前台活动窗口中，以随机间隔模拟键盘按键，
默认间隔区间为 16~21 秒，可通过命令行参数调整。
"""

from __future__ import annotations

import argparse
import random
import time

import pyautogui


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="按随机间隔自动输入数字 2（默认 16-21 秒）"
    )
    parser.add_argument(
        "--min-interval",
        type=float,
        default=16.0,
        help="最小间隔秒数（默认: 16）",
    )
    parser.add_argument(
        "--max-interval",
        type=float,
        default=21.0,
        help="最大间隔秒数（默认: 21）",
    )
    parser.add_argument(
        "--startup-delay",
        type=float,
        default=3.0,
        help="启动后等待秒数，用于切换到目标窗口（默认: 3）",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.min_interval <= 0 or args.max_interval <= 0:
        raise ValueError("间隔必须大于 0")
    if args.min_interval > args.max_interval:
        raise ValueError("min-interval 不能大于 max-interval")

    print(
        f"脚本将于 {args.startup_delay:.1f} 秒后开始。"
        "请在此期间切换到你要接收按键的窗口。"
    )
    time.sleep(args.startup_delay)

    print(
        f"开始运行：每次将在 {args.min_interval:.1f}~{args.max_interval:.1f} 秒后按一次 2。"
        "按 Ctrl+C 停止。"
    )

    while True:
        wait_seconds = random.uniform(args.min_interval, args.max_interval)
        time.sleep(wait_seconds)
        pyautogui.press("2")
        print(f"[{time.strftime('%H:%M:%S')}] 已输入 2，间隔 {wait_seconds:.2f}s")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n已停止。")
