# -*- coding: utf-8 -*-
"""
进位制转换步骤演示器 —— 主程序
================================
负责人：组长

主要工作：
1. 创建图形界面（只使用 Python 自带的 Tkinter，不需要安装第三方库）；
2. 提供 6 种进制转换的选择；
3. 对用户输入做统一校验；
4. 调用三位同学编写的转换函数，把结果和每一步计算过程显示出来。

运行方式：
    python main.py
"""

import tkinter as tk
from tkinter import ttk

import converter_wangyida
import converter_wangziyun
import converter_xuhao

# 项目协作信息（冲突演练时，两位同学会同时修改下面这一行）
PROJECT_NOTE = "版本：v1.1 ｜ 说明：初始版本（徐浩：完善步骤区滚动提示；王一达：补充按权展开步骤说明）"
# 每种进制允许输入哪些字符（十六进制同时接受大小写）
ALLOWED_CHARS = {
    2: "01",
    8: "01234567",
    10: "0123456789",
    16: "0123456789ABCDEFabcdef",
}

BASE_NAMES = {2: "二进制", 8: "八进制", 10: "十进制", 16: "十六进制"}
ALLOWED_DESC = {
    2: "0 和 1",
    8: "0~7",
    10: "0~9",
    16: "0~9、A~F（大小写都可以）",
}
MAX_INPUT_LENGTH = 16

CONVERSIONS = {
    "十进制 → 二进制": {
        "source_base": 10,
        "convert": converter_xuhao.dec_to_bin,
        "method": "除基取余、逆序排列",
        "example": "13",
    },
    "十进制 → 八进制": {
        "source_base": 10,
        "convert": converter_xuhao.dec_to_oct,
        "method": "除基取余、逆序排列",
        "example": "61",
    },
    "十进制 → 十六进制": {
        "source_base": 10,
        "convert": converter_wangziyun.dec_to_hex,
        "method": "除基取余、逆序排列",
        "example": "255",
    },
    "二进制 → 十进制": {
        "source_base": 2,
        "convert": converter_wangziyun.bin_to_dec,
        "method": "按权展开",
        "example": "1011",
    },
    "八进制 → 十进制": {
        "source_base": 8,
        "convert": converter_wangyida.oct_to_dec,
        "method": "按权展开",
        "example": "75",
    },
    "十六进制 → 十进制": {
        "source_base": 16,
        "convert": converter_wangyida.hex_to_dec,
        "method": "按权展开",
        "example": "A3F",
    },
}

DEFAULT_CONVERSION = "十进制 → 二进制"


def validate_input(raw_text, source_base):
    """校验用户输入。

    返回 (整理后的文本, 错误信息)：
    - 校验通过时，错误信息为 None；
    - 校验不通过时，整理后的文本为 None，错误信息是给用户看的中文提示。
    """
    if raw_text is None:
        return None, "输入不能为空，请先输入要转换的数。"

    text = raw_text.strip()
    if not text:
        return None, "输入不能为空，请先输入要转换的数。"

    if any(char.isspace() for char in text):
        return None, "输入中不能包含空格，请去掉空格后再试。"

    if text.startswith("-"):
        return None, "暂不支持负数，请输入非负整数。"

    if text.startswith("+"):
        return None, "请不要输入“+”号，直接输入数字即可。"

    if len(text) > MAX_INPUT_LENGTH:
        return None, f"输入太长啦，最多支持 {MAX_INPUT_LENGTH} 位。"

    allowed = ALLOWED_CHARS[source_base]
    for char in text:
        if char not in allowed:
            return None, (
                f"{BASE_NAMES[source_base]}只能包含 {ALLOWED_DESC[source_base]}，"
                f"你输入的“{char}”不合法。"
            )

    return text, None


class ConverterApp:
    """图形界面主窗口。"""

    def __init__(self, root):
        self.root = root
        self.root.title("进制转换步骤演示器")
        self.root.geometry("940x780")
        self.root.minsize(820, 640)
        self.root.configure(bg="#eef2f8")

        self.conversion_var = tk.StringVar(value=DEFAULT_CONVERSION)
        self.input_var = tk.StringVar()
        self.result_var = tk.StringVar(value="—")
        self.result_type_var = tk.StringVar(value="")
        self.status_var = tk.StringVar(value="")

        self._configure_style()
        self._build_ui()
        self.root.bind("<Return>", lambda event: self.convert())
        self._refresh_hint()
        self._set_steps(
            ["程序已经准备好。", "① 选择转换类型   ② 输入数字   ③ 点击“开始转换”"],
            tag="muted",
        )
        self.entry.focus_set()

    # ------------------------------------------------------------------
    # 界面搭建
    # ------------------------------------------------------------------
    def _configure_style(self):
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TCombobox", padding=6)

    def _build_ui(self):
        # 顶部标题栏
        header = tk.Frame(self.root, bg="#173f73", height=94)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(
            header,
            text="进位制转换步骤演示器",
            bg="#173f73",
            fg="white",
            font=("微软雅黑", 21, "bold"),
        ).pack(anchor="w", padx=26, pady=(14, 0))
        tk.Label(
            header,
            text="除基取余 · 逆序排列  ｜  按权展开 · 逐步显示",
            bg="#173f73",
            fg="#cfe0f5",
            font=("微软雅黑", 10),
        ).pack(anchor="w", padx=28, pady=(2, 0))

        container = tk.Frame(self.root, bg="#eef2f8")
        container.pack(fill="both", expand=True, padx=18, pady=14)

        # 输入区
        control = tk.Frame(
            container, bg="white", highlightbackground="#d8e0ec", highlightthickness=1
        )
        control.pack(fill="x")
        control.columnconfigure(1, weight=1)

        tk.Label(
            control,
            text="转换类型",
            bg="white",
            fg="#2b3a4d",
            font=("微软雅黑", 10, "bold"),
        ).grid(row=0, column=0, sticky="w", padx=(18, 10), pady=(14, 6))

        self.combo = ttk.Combobox(
            control,
            textvariable=self.conversion_var,
            values=list(CONVERSIONS.keys()),
            state="readonly",
            font=("微软雅黑", 11),
        )
        self.combo.grid(row=0, column=1, sticky="ew", padx=(0, 12), pady=(14, 6))
        self.combo.bind("<<ComboboxSelected>>", self._on_conversion_changed)

        self.method_label = tk.Label(
            control, text="", bg="white", fg="#587089", font=("微软雅黑", 9)
        )
        self.method_label.grid(row=0, column=2, sticky="w", padx=(0, 16), pady=(14, 6))

        tk.Label(
            control,
            text="输入数字",
            bg="white",
            fg="#2b3a4d",
            font=("微软雅黑", 10, "bold"),
        ).grid(row=1, column=0, sticky="w", padx=(18, 10), pady=6)

        self.entry = tk.Entry(
            control,
            textvariable=self.input_var,
            font=("Consolas", 14),
            relief="flat",
            bg="#f3f6fb",
            highlightthickness=1,
            highlightbackground="#cfdaea",
            highlightcolor="#1f4e8c",
        )
        self.entry.grid(row=1, column=1, sticky="ew", padx=(0, 12), pady=6, ipady=6)

        button_frame = tk.Frame(control, bg="white")
        button_frame.grid(row=1, column=2, sticky="e", padx=(0, 16), pady=6)

        tk.Button(
            button_frame,
            text="开始转换",
            command=self.convert,
            bg="#1f4e8c",
            fg="white",
            activebackground="#163e73",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            font=("微软雅黑", 10, "bold"),
            padx=18,
            pady=7,
            bd=0,
        ).pack(side="left")

        tk.Button(
            button_frame,
            text="填入示例",
            command=self.fill_example,
            bg="#e8eef7",
            fg="#24476f",
            activebackground="#d8e4f2",
            relief="flat",
            cursor="hand2",
            font=("微软雅黑", 10),
            padx=12,
            pady=7,
            bd=0,
        ).pack(side="left", padx=(8, 0))

        self.hint_label = tk.Label(
            control,
            text="",
            bg="white",
            fg="#7a5a00",
            font=("微软雅黑", 9),
            anchor="w",
            justify="left",
        )
        self.hint_label.grid(
            row=2, column=0, columnspan=3, sticky="w", padx=18, pady=(2, 12)
        )

        # 结果区
        result_card = tk.Frame(
            container, bg="white", highlightbackground="#d8e0ec", highlightthickness=1
        )
        result_card.pack(fill="x", pady=(12, 0))

        tk.Label(
            result_card,
            text="转换结果",
            bg="white",
            fg="#2b3a4d",
            font=("微软雅黑", 10, "bold"),
        ).pack(anchor="w", padx=18, pady=(10, 0))

        top_row = tk.Frame(result_card, bg="white")
        top_row.pack(fill="x", padx=18, pady=(0, 4))

        self.result_label = tk.Label(
            top_row,
            textvariable=self.result_var,
            bg="white",
            fg="#173f73",
            font=("Consolas", 26, "bold"),
        )
        self.result_label.pack(side="left")

        tk.Label(
            top_row,
            textvariable=self.result_type_var,
            bg="white",
            fg="#68819b",
            font=("微软雅黑", 9),
        ).pack(side="right", pady=(12, 0))

        self.status_label = tk.Label(
            result_card,
            textvariable=self.status_var,
            bg="white",
            fg="#2e7d32",
            font=("微软雅黑", 9),
            anchor="w",
            justify="left",
        )
        self.status_label.pack(fill="x", padx=18, pady=(0, 12))

        # 步骤区
        steps_card = tk.Frame(
            container, bg="white", highlightbackground="#d8e0ec", highlightthickness=1
        )
        steps_card.pack(fill="both", expand=True, pady=(12, 0))

        steps_title = tk.Frame(steps_card, bg="white")
        steps_title.pack(fill="x", padx=18, pady=(10, 4))
        tk.Label(
            steps_title,
            text="计算步骤",
            bg="white",
            fg="#173f73",
            font=("微软雅黑", 11, "bold"),
        ).pack(side="left")
        tk.Label(
            steps_title,
            text="每一步都会显示在下面",
            bg="white",
            fg="#8a9ab0",
            font=("微软雅黑", 9),
        ).pack(side="right")

        text_frame = tk.Frame(steps_card, bg="white")
        text_frame.pack(fill="both", expand=True, padx=18, pady=(0, 14))

        self.steps_text = tk.Text(
            text_frame,
            height=12,
            wrap="word",
            state="disabled",
            bg="#f7f9fc",
            fg="#233447",
            relief="flat",
            padx=14,
            pady=12,
            spacing1=2,
            spacing3=2,
            font=("微软雅黑", 11),
            highlightthickness=1,
            highlightbackground="#e1e8f2",
        )
        self.steps_text.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            text_frame, orient="vertical", command=self.steps_text.yview
        )
        scrollbar.pack(side="right", fill="y")
        self.steps_text.configure(yscrollcommand=scrollbar.set)
        self.steps_text.tag_configure("error", foreground="#c62828")
        self.steps_text.tag_configure("muted", foreground="#8a9ab0")

    # ------------------------------------------------------------------
    # 界面逻辑
    # ------------------------------------------------------------------
    def _refresh_hint(self):
        name = self.conversion_var.get()
        spec = CONVERSIONS[name]
        base = spec["source_base"]
        self.method_label.config(text=f"方法：{spec['method']}")
        self.hint_label.config(
            text=(
                f"输入范围：{BASE_NAMES[base]}（{ALLOWED_DESC[base]}），"
                f"最多 {MAX_INPUT_LENGTH} 位；示例：{spec['example']}。"
            )
        )
        self.result_type_var.set(f"转换类型：{name}")

    def _on_conversion_changed(self, event=None):
        """切换转换类型时，清空上一次的输入和结果。"""
        self.input_var.set("")
        self.result_var.set("—")
        self.result_label.config(fg="#173f73")
        self.status_var.set("请选择转换类型，输入一个非负整数后点击“开始转换”。")
        self.status_label.config(fg="#587089")
        self._set_steps(["等待输入……"], tag="muted")
        self._refresh_hint()
        self.entry.focus_set()

    def _set_steps(self, lines, tag=None):
        """把若干行文字写入步骤显示区。"""
        self.steps_text.configure(state="normal")
        self.steps_text.delete("1.0", "end")
        for index, line in enumerate(lines):
            if index:
                self.steps_text.insert("end", "\n")
            self.steps_text.insert("end", line, tag if tag else ())
        self.steps_text.configure(state="disabled")
        self.steps_text.see("1.0")

    def fill_example(self):
        """填入当前转换类型的示例数字，并立即转换。"""
        spec = CONVERSIONS[self.conversion_var.get()]
        self.input_var.set(spec["example"])
        self.convert()

    def convert(self):
        """点击“开始转换”或按回车后执行。"""
        name = self.conversion_var.get()
        spec = CONVERSIONS[name]
        clean_text, error = validate_input(self.input_var.get(), spec["source_base"])

        if error is not None:
            self.result_var.set("转换失败")
            self.result_label.config(fg="#c62828")
            self.status_var.set("错误：" + error)
            self.status_label.config(fg="#c62828")
            self._set_steps(
                ["[输入有误] " + error, "请修改输入后重新点击“开始转换”。"],
                tag="error",
            )
            self.entry.focus_set()
            return

        try:
            result, steps = spec["convert"](clean_text)
        except Exception as exc:  # 防止某一位同学的函数出错导致整个程序闪退
            self.result_var.set("转换失败")
            self.result_label.config(fg="#c62828")
            self.status_var.set(f"程序内部出现错误：{exc}")
            self.status_label.config(fg="#c62828")
            self._set_steps(
                ["转换函数运行失败，请把下面这条信息发给组长：", str(exc)], tag="error"
            )
            return

        self.result_var.set(result)
        self.result_label.config(fg="#173f73")
        self.status_var.set(f"转换完成，采用方法：{spec['method']}。")
        self.status_label.config(fg="#2e7d32")
        self._set_steps(steps)

    def _set_status(self, text, color="#587089"):
        self.status_var.set(text)
        self.status_label.config(fg=color)


def main():
    root = tk.Tk()
    ConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
