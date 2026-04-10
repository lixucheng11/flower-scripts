# auto press 2 script

一个简单的 Python 脚本：随机间隔输入数字 `2`。

支持两种模式：
- `foreground`：输入到当前前台窗口（默认）
- `background`：输入到指定窗口（仅 Windows，窗口可不在前台）

## 安装

```bash
python -m pip install pyautogui
```

## 运行

### 1) 前台模式（默认）

```bash
python auto_press_2.py --min-interval 16 --max-interval 21
```

### 2) 后台模式（Windows）

> 必须提供**精确匹配**的窗口标题。

```bash
python auto_press_2.py --mode background --window-title "目标窗口标题" --min-interval 16 --max-interval 21
```

## 让脚本本身后台运行

### Windows (PowerShell)

```powershell
Start-Process python -ArgumentList 'auto_press_2.py --mode background --window-title "目标窗口标题" --min-interval 16 --max-interval 21' -WindowStyle Hidden
```

### Linux/macOS

```bash
nohup python auto_press_2.py --min-interval 16 --max-interval 21 > auto_press.log 2>&1 &
```

停止后台进程：

```bash
pkill -f auto_press_2.py
```
