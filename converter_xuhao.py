# -*- coding: utf-8 -*-
"""
徐浩负责的转换模块
====================
功能：
1. dec_to_bin(text)：十进制 → 二进制
2. dec_to_oct(text)：十进制 → 八进制

统一约定：
- 输入 text 是由主程序校验过的非负整数字符串；
- 返回 (结果字符串, 步骤列表)，步骤列表中的每一项是界面里要显示的一行文字。
"""

from typing import List, Tuple


def _convert_by_division(text: str, base: int, base_name: str) -> Tuple[str, List[str]]:
    """通用实现：除基取余、逆序排列。

    例如 13 转二进制：
    13 ÷ 2 = 6 余 1
    6  ÷ 2 = 3 余 0
    3  ÷ 2 = 1 余 1
    1  ÷ 2 = 0 余 1
    把余数从下往上读，得到 1101。
    """
    number = int(text, 10)

    # 特殊情况：0 不需要做除法，转换结果仍然是 0。
    if number == 0:
        return "0", [f"0 的{base_name}表示就是 0，不需要继续除。"]

    steps: List[str] = []
    remainders: List[str] = []
    current = number

    while current > 0:
        quotient, remainder = divmod(current, base)
        steps.append(f"{current} ÷ {base} = {quotient} 余 {remainder}")
        remainders.append(str(remainder))
        current = quotient

    result = "".join(reversed(remainders))
    steps.append("把余数从下往上读：" + result)
    return result, steps


def dec_to_bin(text: str) -> Tuple[str, List[str]]:
    """把十进制字符串转换为二进制字符串，并返回计算步骤。"""
    return _convert_by_division(text, 2, "二进制")


def dec_to_oct(text: str) -> Tuple[str, List[str]]:
    """把十进制字符串转换为八进制字符串，并返回计算步骤。"""
    return _convert_by_division(text, 8, "八进制")
