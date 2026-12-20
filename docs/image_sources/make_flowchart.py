# -*- coding: utf-8 -*-
"""
生成设计文档里的程序流程图（负责人：王一达）
运行方式：
    python docs/image_sources/make_flowchart.py

需要 Pillow 库（pip install pillow），使用 Windows 自带的“微软雅黑”字体。
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "flow.png"))

WIDTH, HEIGHT = 1400, 1360
BG = "#ffffff"
TEXT = "#1f2d3d"
ARROW = "#44566c"

FONT_REGULAR = "C:/Windows/Fonts/msyh.ttc"
FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REGULAR, size)


def center_text(draw, center, text, text_font, fill=TEXT, spacing=8):
    draw.multiline_text(
        center, text, font=text_font, fill=fill, anchor="mm", align="center", spacing=spacing
    )


def rounded_box(draw, box, fill, outline, radius=18, width=4):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def arrow(draw, start, end, color=ARROW, width=5, head=18):
    """画一条直线箭头。"""
    x1, y1 = start
    x2, y2 = end
    draw.line((x1, y1, x2, y2), fill=color, width=width)
    import math

    angle = math.atan2(y2 - y1, x2 - x1)
    left = (
        x2 - head * math.cos(angle) + head * 0.55 * math.sin(angle),
        y2 - head * math.sin(angle) - head * 0.55 * math.cos(angle),
    )
    right = (
        x2 - head * math.cos(angle) - head * 0.55 * math.sin(angle),
        y2 - head * math.sin(angle) + head * 0.55 * math.cos(angle),
    )
    draw.polygon([(x2, y2), left, right], fill=color)


def polyline_arrow(draw, points, color=ARROW, width=5, head=18):
    """画一条折线箭头。"""
    for a, b in zip(points[:-2], points[1:-1]):
        draw.line((a, b), fill=color, width=width)
    if len(points) >= 2:
        arrow(draw, points[-2], points[-1], color=color, width=width, head=head)


def main():
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)

    # 标题
    center_text(draw, (WIDTH // 2, 58), "进位制转换步骤演示器 程序流程图", font(42, True), fill="#173f73")
    center_text(
        draw,
        (WIDTH // 2, 118),
        "负责人：王一达  ｜  小组：进制转换小组",
        font(22),
        fill="#5b6b7f",
    )

    # 主流程列的中心 x 坐标
    cx = 620

    # 开始
    rounded_box(draw, (cx - 110, 160, cx + 110, 224), "#e8f5e9", "#2e7d32")
    center_text(draw, (cx, 192), "开始", font(26, True))

    # 输入
    rounded_box(draw, (cx - 290, 280, cx + 290, 350), "#eaf2ff", "#2f6fb5")
    center_text(draw, (cx, 315), "显示主界面：选择转换类型并输入数字", font(25))

    # 点击按钮
    rounded_box(draw, (cx - 190, 406, cx + 190, 470), "#eaf2ff", "#2f6fb5")
    center_text(draw, (cx, 438), "点击“开始转换”按钮", font(25))

    # 判断菱形
    dy = 590
    diamond = [
        (cx, dy - 88),
        (cx + 215, dy),
        (cx, dy + 88),
        (cx - 215, dy),
    ]
    draw.polygon(diamond, fill="#fff4e0", outline="#c77800", width=4)
    center_text(draw, (cx, dy - 12), "输入是否合法？", font(27, True))
    center_text(draw, (cx, dy + 28), "（非空、字符范围、位数）", font(18), fill="#7a5a00")

    # 错误提示
    rounded_box(draw, (900, 535, 1220, 645), "#fdecec", "#c62828")
    center_text(draw, (1060, 575), "显示错误提示", font(25, True))
    center_text(draw, (1060, 612), "（中文说明原因）", font(20), fill="#8a2b2b")

    # 调用转换函数
    rounded_box(draw, (cx - 300, 730, cx + 300, 820), "#eaf2ff", "#2f6fb5")
    center_text(draw, (cx, 758), "调用对应的转换函数", font(26, True))
    center_text(draw, (cx, 795), "（徐浩 / 王子运 / 王一达 分别编写的模块）", font(18), fill="#587089")

    # 显示结果
    rounded_box(draw, (cx - 170, 872, cx + 170, 936), "#eaf2ff", "#2f6fb5")
    center_text(draw, (cx, 904), "显示转换结果", font(25))

    # 显示步骤
    rounded_box(draw, (cx - 320, 990, cx + 320, 1078), "#eaf2ff", "#2f6fb5")
    center_text(draw, (cx, 1016), "显示每一步计算过程", font(26, True))
    center_text(draw, (cx, 1052), "除基取余、逆序排列  /  按权展开", font(19), fill="#587089")

    # 结束
    rounded_box(draw, (cx - 110, 1132, cx + 110, 1196), "#e8f5e9", "#2e7d32")
    center_text(draw, (cx, 1164), "结束", font(26, True))

    # 主流程箭头
    arrow(draw, (cx, 224), (cx, 280))
    arrow(draw, (cx, 350), (cx, 406))
    arrow(draw, (cx, 470), (cx, dy - 88))
    arrow(draw, (cx, dy + 88), (cx, 730))
    center_text(draw, (cx + 24, 690), "是", font(22, True), fill="#2e7d32")
    arrow(draw, (cx, 820), (cx, 872))
    arrow(draw, (cx, 936), (cx, 990))
    arrow(draw, (cx, 1078), (cx, 1132))

    # 判断为“否” → 错误提示
    arrow(draw, (cx + 215, dy), (900, dy), color="#c62828")
    center_text(draw, (858, dy - 26), "否", font(22, True), fill="#c62828")

    # 错误提示 → 返回输入：沿右侧折线返回
    polyline_arrow(
        draw,
        [(1220, 590), (1320, 590), (1320, 315), (910, 315)],
        color="#c62828",
    )
    center_text(draw, (1115, 288), "修改后重新输入", font(19), fill="#c62828")

    # 底部说明
    center_text(
        draw,
        (WIDTH // 2, 1275),
        "6 种转换：十进制→二进制/八进制/十六进制；二进制/八进制/十六进制→十进制",
        font(22),
        fill="#33475b",
    )
    center_text(
        draw,
        (WIDTH // 2, 1315),
        "图形界面：Python 标准库 Tkinter  ｜  输入校验由主程序统一完成",
        font(19),
        fill="#7a8a9c",
    )

    image.save(OUT, "PNG")
    print("已生成：", OUT)


if __name__ == "__main__":
    main()
