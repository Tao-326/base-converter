# -*- coding: utf-8 -*-
"""
王一达负责的转换模块
====================
功能：
1. oct_to_dec(text)：八进制 → 十进制（按权展开）
2. hex_to_dec(text)：十六进制 → 十进制（按权展开，A~F 表示 10~15）

统一约定：
- 输入 text 是由主程序校验过的非负整数字符串；
- 返回 (结果字符串, 步骤列表)。
"""

from typing import List, Tuple

_SUPERSCRIPT_TABLE = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def _superscript(number: int) -> str:
    """把整数转成上标形式，例如 10 -> ¹⁰，用来显示 16² 这样的权。"""
    return str(number).translate(_SUPERSCRIPT_TABLE)


def _weighted_sum(text: str, base: int, digits: List[int]) -> Tuple[str, List[str]]:
    """按权展开的公共实现。"""
    length = len(digits)

    if all(digit == 0 for digit in digits):
        name = "八进制" if base == 8 else "十六进制"
        return "0", [f"输入的{name}数每一位都是 0，转换结果就是 0。"]

    steps: List[str] = []

    # 十六进制中用了 A~F 时，先把字母换成数字，方便看懂。
    if base == 16:
        letter_values = {}
        for char, value in zip(text.upper(), digits):
            if char.isalpha():
                letter_values.setdefault(char, value)
        if letter_values:
            mapping = "，".join(f"{char}={value}" for char, value in letter_values.items())
            steps.append("先把字母换成对应数字：" + mapping)

    terms: List[str] = []
    values: List[str] = []
    total = 0

    for index, digit in enumerate(digits):
        exponent = length - 1 - index
        weight = base ** exponent
        terms.append(f"{digit}×{base}{_superscript(exponent)}")
        values.append(str(digit * weight))
        total += digit * weight

    steps.append("按权展开：" + " + ".join(terms))
    steps.append("= " + " + ".join(values))
    steps.append("= " + str(total))
    return str(total), steps


def oct_to_dec(text: str) -> Tuple[str, List[str]]:
    """八进制 → 十进制：按权展开。"""
    clean = text.strip()
    digits = [int(ch) for ch in clean]
    return _weighted_sum(clean, 8, digits)


def hex_to_dec(text: str) -> Tuple[str, List[str]]:
    """十六进制 → 十进制：按权展开，A~F 分别表示 10~15。"""
    clean = text.strip().upper()
    digits = [int(ch, 16) for ch in clean]
    return _weighted_sum(clean, 16, digits)
