# auto press 2 script

一个简单的 Python 脚本：在前台窗口中随机间隔输入数字 `2`。

## 安装

```bash
python -m pip install pyautogui
```

## 运行

默认 16~21 秒随机一次：

```bash
python auto_press_2.py
```

自定义间隔：

```bash
python auto_press_2.py --min-interval 16 --max-interval 21 --startup-delay 5
```

> 启动后会先等待 `startup-delay` 秒，方便你切到目标窗口。
> 停止脚本请按 `Ctrl+C`。
