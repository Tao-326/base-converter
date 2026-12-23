# -*- coding: utf-8 -*-
"""
自动化测试（负责人：党超凡 / 复核：组长）
运行方式：
    python tests/test_converters.py

测试内容：
1. 六种进制转换的结果是否正确；
2. 步骤文字是否包含关键的计算过程；
3. 输入校验是否能拦住空输入、非法字符、负数、超长输入；
4. 十进制转换后再转回来，结果是否一致。
"""

import os
import sys
import unittest

# 把项目根目录加入模块搜索路径，保证从任意目录运行都能导入
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import converter_wangyida
import converter_wangziyun
import converter_xuhao
import main as main_module


class TestXuhaoConverters(unittest.TestCase):
    """徐浩：十进制 → 二进制 / 八进制，除基取余、逆序排列。"""

    def test_dec_to_bin_13(self):
        result, steps = converter_xuhao.dec_to_bin("13")
        self.assertEqual(result, "1101")
        self.assertEqual(steps[0], "13 ÷ 2 = 6 余 1")
        self.assertEqual(steps[-1], "把余数从下往上读：1101")
        self.assertEqual(len(steps), 5)

    def test_dec_to_bin_255(self):
        result, _ = converter_xuhao.dec_to_bin("255")
        self.assertEqual(result, "11111111")

    def test_dec_to_oct_61(self):
        result, steps = converter_xuhao.dec_to_oct("61")
        self.assertEqual(result, "75")
        self.assertIn("61 ÷ 8 = 7 余 5", steps)
        self.assertIn("7 ÷ 8 = 0 余 7", steps)
        self.assertEqual(steps[-1], "把余数从下往上读：75")

    def test_zero(self):
        self.assertEqual(converter_xuhao.dec_to_bin("0")[0], "0")
        self.assertEqual(converter_xuhao.dec_to_oct("0")[0], "0")


class TestWangziyunConverters(unittest.TestCase):
    """王子运：十进制 → 十六进制、二进制 → 十进制（按权展开）。"""

    def test_dec_to_hex_255(self):
        result, steps = converter_wangziyun.dec_to_hex("255")
        self.assertEqual(result, "FF")
        self.assertIn("255 ÷ 16 = 15 余 15，15 对应字母 F", steps)
        self.assertIn("15 ÷ 16 = 0 余 15，15 对应字母 F", steps)
        self.assertEqual(steps[-1], "把余数从下往上读：FF")

    def test_dec_to_hex_other_values(self):
        self.assertEqual(converter_wangziyun.dec_to_hex("0")[0], "0")
        self.assertEqual(converter_wangziyun.dec_to_hex("16")[0], "10")
        self.assertEqual(converter_wangziyun.dec_to_hex("4095")[0], "FFF")

    def test_bin_to_dec_1011(self):
        result, steps = converter_wangziyun.bin_to_dec("1011")
        self.assertEqual(result, "11")
        self.assertEqual(steps[0], "按权展开：1×2³ + 0×2² + 1×2¹ + 1×2⁰")
        self.assertEqual(steps[1], "= 8 + 0 + 2 + 1")
        self.assertEqual(steps[2], "= 11")

    def test_bin_to_dec_zero_and_leading_zero(self):
        self.assertEqual(converter_wangziyun.bin_to_dec("0")[0], "0")
        self.assertEqual(converter_wangziyun.bin_to_dec("0000")[0], "0")
        self.assertEqual(converter_wangziyun.bin_to_dec("0011")[0], "3")
        self.assertEqual(converter_wangziyun.bin_to_dec("11111111")[0], "255")


class TestWangyidaConverters(unittest.TestCase):
    """王一达：八进制 → 十进制、十六进制 → 十进制（按权展开）。"""

    def test_oct_to_dec_75(self):
        result, steps = converter_wangyida.oct_to_dec("75")
        self.assertEqual(result, "61")
        self.assertEqual(steps[0], "按权展开：7×8¹ + 5×8⁰")
        self.assertEqual(steps[1], "= 56 + 5")
        self.assertEqual(steps[2], "= 61")

    def test_oct_to_dec_other_values(self):
        self.assertEqual(converter_wangyida.oct_to_dec("0")[0], "0")
        self.assertEqual(converter_wangyida.oct_to_dec("777")[0], "511")
        self.assertEqual(converter_wangyida.oct_to_dec("10")[0], "8")

    def test_hex_to_dec_A3F(self):
        result, steps = converter_wangyida.hex_to_dec("A3F")
        self.assertEqual(result, "2623")
        self.assertEqual(steps[0], "先把字母换成对应数字：A=10，F=15")
        self.assertEqual(steps[1], "按权展开：10×16² + 3×16¹ + 15×16⁰")
        self.assertEqual(steps[2], "= 2560 + 48 + 15")
        self.assertEqual(steps[3], "= 2623")

    def test_hex_to_dec_lowercase_and_zero(self):
        self.assertEqual(converter_wangyida.hex_to_dec("ff")[0], "255")
        self.assertEqual(converter_wangyida.hex_to_dec("10")[0], "16")
        self.assertEqual(converter_wangyida.hex_to_dec("0")[0], "0")


class TestInputValidation(unittest.TestCase):
    """组长：输入校验。"""

    def test_empty(self):
        self.assertIsNotNone(main_module.validate_input("", 10)[1])
        self.assertIsNotNone(main_module.validate_input("   ", 10)[1])

    def test_space_inside(self):
        self.assertIsNotNone(main_module.validate_input("12 3", 10)[1])

    def test_negative_and_plus(self):
        self.assertIsNotNone(main_module.validate_input("-5", 10)[1])
        self.assertIsNotNone(main_module.validate_input("+5", 10)[1])

    def test_wrong_digit_for_base(self):
        error = main_module.validate_input("102", 2)[1]
        self.assertIsNotNone(error)
        self.assertIn("2", error)
        self.assertIsNotNone(main_module.validate_input("8", 8)[1])
        self.assertIsNotNone(main_module.validate_input("G", 16)[1])

    def test_valid_input(self):
        self.assertEqual(main_module.validate_input(" 13 ", 10), ("13", None))
        self.assertEqual(main_module.validate_input("fF", 16), ("fF", None))
        self.assertEqual(main_module.validate_input("0", 2), ("0", None))

    def test_too_long(self):
        self.assertIsNotNone(main_module.validate_input("1" * 17, 2)[1])
        self.assertEqual(main_module.validate_input("1" * 16, 2), ("1" * 16, None))


class TestRoundTrip(unittest.TestCase):
    """往返测试：十进制 → 其他进制 → 十进制，结果应一致。"""

    def test_round_trip(self):
        for number in (0, 1, 2, 7, 8, 13, 255, 1023, 4095, 65535):
            text = str(number)
            binary, _ = converter_xuhao.dec_to_bin(text)
            octal, _ = converter_xuhao.dec_to_oct(text)
            hex_text, _ = converter_wangziyun.dec_to_hex(text)

            self.assertEqual(converter_wangziyun.bin_to_dec(binary)[0], text)
            self.assertEqual(converter_wangyida.oct_to_dec(octal)[0], text)
            self.assertEqual(converter_wangyida.hex_to_dec(hex_text)[0], text)


class TestConversionTable(unittest.TestCase):
    """主程序里的转换表必须完整，并且每个示例都能正常转换。"""

    def test_six_conversions(self):
        self.assertEqual(len(main_module.CONVERSIONS), 6)
        for name, spec in main_module.CONVERSIONS.items():
            clean, error = main_module.validate_input(spec["example"], spec["source_base"])
            self.assertIsNone(error, msg=f"{name} 的示例输入不合法")
            result, steps = spec["convert"](clean)
            self.assertTrue(result)
            self.assertTrue(steps)


if __name__ == "__main__":
    unittest.main(verbosity=2)
