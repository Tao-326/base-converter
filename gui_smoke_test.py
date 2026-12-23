# -*- coding: utf-8 -*-
"""
界面冒烟测试（负责人：党超凡）
运行方式：
    python tests/gui_smoke_test.py

脚本会自动创建程序窗口，逐项模拟输入并检查界面显示的结果。
窗口会隐藏运行，不会长时间停留在屏幕上；如果需要在屏幕上查看，可删除
root.withdraw() 这一行。
"""

import os
import sys
import tkinter as tk

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from main import ConverterApp  # noqa: E402


def run_case(app, conversion, value, expect_result, expect_status_part=None):
    """设置转换类型和输入，点击转换，检查结果。"""
    app.conversion_var.set(conversion)
    app._on_conversion_changed()
    app.input_var.set(value)
    app.convert()

    result = app.result_var.get()
    status = app.status_var.get()
    steps = app.steps_text.get("1.0", "end").strip()

    passed = result == expect_result
    if expect_status_part is not None:
        passed = passed and (expect_status_part in status)

    print(
        f"[{'通过' if passed else '失败'}] {conversion} | 输入={value!r} | "
        f"结果={result!r} | 状态={status}"
    )
    if not passed:
        print("      步骤区内容：", steps.replace("\n", " / ")[:200])
    return passed


def main():
    root = tk.Tk()
    root.withdraw()  # 测试时不显示窗口；想去掉可整行删除
    app = ConverterApp(root)
    root.update_idletasks()

    success = True

    # 六种转换的正常示例
    success &= run_case(app, "十进制 → 二进制", "13", "1101")
    success &= run_case(app, "十进制 → 八进制", "61", "75")
    success &= run_case(app, "十进制 → 十六进制", "255", "FF")
    success &= run_case(app, "二进制 → 十进制", "1011", "11")
    success &= run_case(app, "八进制 → 十进制", "75", "61")
    success &= run_case(app, "十六进制 → 十进制", "A3F", "2623")

    # 边界：0、前导 0、十六进制小写
    success &= run_case(app, "十进制 → 二进制", "0", "0")
    success &= run_case(app, "十进制 → 八进制", "0", "0")
    success &= run_case(app, "十进制 → 十六进制", "0", "0")
    success &= run_case(app, "二进制 → 十进制", "0000", "0")
    success &= run_case(app, "十六进制 → 十进制", "ff", "255")

    # 非法输入
    success &= run_case(
        app, "二进制 → 十进制", "102", "转换失败", "二进制只能包含 0 和 1"
    )
    success &= run_case(app, "十进制 → 二进制", "", "转换失败", "输入不能为空")
    success &= run_case(
        app, "二进制 → 十进制", "1 011", "转换失败", "不能包含空格"
    )
    success &= run_case(app, "十进制 → 二进制", "-5", "转换失败", "暂不支持负数")
    success &= run_case(
        app, "十进制 → 二进制", "1" * 17, "转换失败", "最多支持 16 位"
    )
    success &= run_case(app, "八进制 → 十进制", "8", "转换失败", "八进制只能包含")
    success &= run_case(
        app, "十六进制 → 十进制", "G", "转换失败", "十六进制只能包含"
    )

    # “填入示例”按钮
    app.conversion_var.set("十进制 → 十六进制")
    app._on_conversion_changed()
    app.fill_example()
    fill_ok = app.result_var.get() == "FF" and app.input_var.get() == "255"
    print(f"[{'通过' if fill_ok else '失败'}] “填入示例”按钮（十进制 → 十六进制）")
    success &= fill_ok

    root.destroy()

    print("-" * 60)
    print("界面冒烟测试结果：", "全部通过" if success else "存在失败项")
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
