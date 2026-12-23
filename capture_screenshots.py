# -*- coding: utf-8 -*-
"""
自动运行界面并保存运行截图（负责人：党超凡）
运行方式：
    python docs/image_sources/capture_screenshots.py

说明：脚本会短暂打开程序窗口并自动截图，然后关闭窗口。
"""

import os
import sys
import time
import ctypes
import tkinter as tk
from ctypes import wintypes

from PIL import ImageGrab

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.normpath(os.path.join(HERE, "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from main import ConverterApp  # noqa: E402

SHOT_DIR = os.path.normpath(os.path.join(HERE, "..", "screenshots"))


def save_window_shot(root, filename):
    """截取程序窗口（包括标题栏）。"""
    root.update_idletasks()
    root.update()
    time.sleep(0.25)
    root.update()

    # 先截整屏，再按 Windows 的显示缩放比例裁出窗口区域。
    # 这样在 125% / 150% 缩放的电脑上也能截到完整窗口。
    screen = ImageGrab.grab()
    scale_x = screen.width / root.winfo_screenwidth()
    scale_y = screen.height / root.winfo_screenheight()

    parent = ctypes.windll.user32.GetParent(root.winfo_id())
    bbox = None

    # DWM 的“扩展边框”正好是看得见的窗口区域，不含透明阴影边距。
    rect = wintypes.RECT()
    try:
        result = ctypes.windll.dwmapi.DwmGetWindowAttribute(
            wintypes.HWND(parent), 9, ctypes.byref(rect), ctypes.sizeof(rect)
        )
        if result == 0:
            bbox = (rect.left, rect.top, rect.right, rect.bottom)
    except Exception:
        pass

    if bbox is None:
        rect = wintypes.RECT()
        ctypes.windll.user32.GetWindowRect(wintypes.HWND(parent), ctypes.byref(rect))
        bbox = (
            int(rect.left * scale_x),
            int(rect.top * scale_y),
            int(rect.right * scale_x),
            int(rect.bottom * scale_y),
        )

    left = max(0, bbox[0])
    top = max(0, bbox[1])
    right = min(screen.width, bbox[2])
    bottom = min(screen.height, bbox[3])

    image = screen.crop((left, top, right, bottom))
    path = os.path.join(SHOT_DIR, filename)
    image.save(path, "PNG")
    print("已保存：", path)


def main():
    os.makedirs(SHOT_DIR, exist_ok=True)

    root = tk.Tk()
    app = ConverterApp(root)
    root.geometry("940x780+120+45")
    root.attributes("-topmost", True)
    root.update()
    time.sleep(0.3)

    # 01 主界面
    save_window_shot(root, "01_main.png")

    scenarios = [
        ("十进制 → 二进制", "13", "02_dec2bin.png"),
        ("十进制 → 八进制", "61", "03_dec2oct.png"),
        ("十进制 → 十六进制", "255", "04_dec2hex.png"),
        ("二进制 → 十进制", "1011", "05_bin2dec.png"),
        ("八进制 → 十进制", "75", "06_oct2dec.png"),
        ("十六进制 → 十进制", "A3F", "07_hex2dec.png"),
    ]

    for conversion, value, filename in scenarios:
        app.conversion_var.set(conversion)
        app._on_conversion_changed()
        app.input_var.set(value)
        app.convert()
        root.update()
        root.update()
        save_window_shot(root, filename)

    # 08 错误提示
    app.conversion_var.set("二进制 → 十进制")
    app._on_conversion_changed()
    app.input_var.set("102")
    app.convert()
    root.update()
    save_window_shot(root, "08_error.png")

    root.destroy()


if __name__ == "__main__":
    main()
