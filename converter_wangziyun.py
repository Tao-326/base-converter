# -*- coding: utf-8 -*-
"""
王子运负责的转换模块
====================
功能：
1. dec_to_hex(text)：十进制 → 十六进制（除 16 取余、逆序排列）
2. bin_to_dec(text)：二进制 → 十进制（按权展开）

统一约定：
- 输入 text 是由主程序校验过的非负整数字符串；
- 返回 (结果字符串, 步骤列表)。
"""

from typing import List, Tuple

_HEX_DIGITS = "0123456789ABCDEF"
_SUPERSCRIPT_TABLE = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def _superscript(number: int) -> str:
    """把整数转成上标形式，例如 10 -> ¹⁰，用来显示 2³ 这样的权。"""
    return str(number).translate(_SUPERSCRIPT_TABLE)


def dec_to_hex(text: str) -> Tuple[str, List[str]]:
    """十进制 → 十六进制：除 16 取余，余数 10~15 用 A~F 表示，最后逆序排列。"""
    number = int(text, 10)

    if number == 0:
        return "0", ["0 的十六进制表示就是 0，不需要继续除。"]

    steps: List[str] = []
    remainders: List[str] = []
    current = number

    while current > 0:
        quotient, remainder = divmod(current, 16)
        digit = _HEX_DIGITS[remainder]
        if remainder >= 10:
            steps.append(
                f"{current} ÷ 16 = {quotient} 余 {remainder}，{remainder} 对应字母 {digit}"
            )
        else:
            steps.append(f"{current} ÷ 16 = {quotient} 余 {remainder}")
        remainders.append(digit)
        current = quotient

    result = "".join(reversed(remainders))
    steps.append("把余数从下往上读：" + result)
    return result, steps


def bin_to_dec(text: str) -> Tuple[str, List[str]]:
    """二进制 → 十进制：把每一位乘以对应的权，再相加。"""
    clean = text.strip().upper()
    digits = [int(ch) for ch in clean]
    length = len(digits)

    if all(digit == 0 for digit in digits):
        return "0", ["输入的二进制数每一位都是 0，转换结果就是 0。"]

    terms: List[str] = []
    values: List[str] = []
    total = 0

    for index, digit in enumerate(digits):
        exponent = length - 1 - index
        weight = 2 ** exponent
        terms.append(f"{digit}×2{_superscript(exponent)}")
        values.append(str(digit * weight))
        total += digit * weight

    steps = [
        "按权展开：" + " + ".join(terms),
        "= " + " + ".join(values),
        "= " + str(total),
    ]
    return str(total), steps
