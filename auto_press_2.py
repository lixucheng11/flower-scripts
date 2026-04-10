#!/usr/bin/env python3
"""
随机间隔输入数字键 2。

- foreground 模式：向当前前台窗口输入（需要窗口获得焦点）
- background 模式（Windows）：向指定窗口发送按键消息（窗口可在后台）
"""

from __future__ import annotations

import argparse
import random
import time
import ctypes
from ctypes import wintypes

import pyautogui

WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
VK_2 = 0x32


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="按随机间隔自动输入数字 2（默认 16-21 秒）"
    )
    parser.add_argument("--min-interval", type=float, default=16.0, help="最小间隔秒数")
    parser.add_argument("--max-interval", type=float, default=21.0, help="最大间隔秒数")
    parser.add_argument("--startup-delay", type=float, default=3.0, help="启动等待秒数")
    parser.add_argument(
        "--mode",
        choices=["foreground", "background"],
        default="foreground",
        help="输入模式：foreground(前台) / background(后台，仅 Windows)",
    )
    parser.add_argument(
        "--window-title",
        default="",
        help="background 模式下的目标窗口标题（必须精确匹配）",
    )
    return parser.parse_args()


def validate_args(args: argparse.Namespace) -> None:
    if args.min_interval <= 0 or args.max_interval <= 0:
        raise ValueError("间隔必须大于 0")
    if args.min_interval > args.max_interval:
        raise ValueError("min-interval 不能大于 max-interval")
    if args.mode == "background" and not args.window_title.strip():
        raise ValueError("background 模式必须提供 --window-title")


def find_window_by_title(title: str) -> int:
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    user32.FindWindowW.restype = wintypes.HWND
    user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
    hwnd = user32.FindWindowW(None, title)
    return int(hwnd)


def send_key_2_to_window(hwnd: int) -> None:
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    user32.PostMessageW.restype = wintypes.BOOL
    user32.PostMessageW.argtypes = [
        wintypes.HWND,
        wintypes.UINT,
        wintypes.WPARAM,
        wintypes.LPARAM,
    ]

    # 发送按下与弹起消息
    user32.PostMessageW(hwnd, WM_KEYDOWN, VK_2, 0)
    user32.PostMessageW(hwnd, WM_KEYUP, VK_2, 0)


def press_key(args: argparse.Namespace) -> None:
    if args.mode == "foreground":
        pyautogui.press("2")
        return

    hwnd = find_window_by_title(args.window_title)
    if hwnd == 0:
        raise RuntimeError(
            f"未找到窗口: '{args.window_title}'。请确认标题完全一致（区分空格与符号）。"
        )
    send_key_2_to_window(hwnd)


def main() -> None:
    args = parse_args()
    validate_args(args)

    print(f"脚本将在 {args.startup_delay:.1f} 秒后启动。")
    if args.mode == "foreground":
        print("模式: foreground（请切换到目标窗口）")
    else:
        print(f"模式: background，目标窗口标题: {args.window_title}")

    time.sleep(args.startup_delay)

    print(
        f"开始运行：每次 {args.min_interval:.1f}~{args.max_interval:.1f} 秒随机输入一次 2。按 Ctrl+C 停止。"
    )
    while True:
        wait_seconds = random.uniform(args.min_interval, args.max_interval)
        time.sleep(wait_seconds)
        press_key(args)
        print(f"[{time.strftime('%H:%M:%S')}] 已输入 2，间隔 {wait_seconds:.2f}s")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n已停止。")
