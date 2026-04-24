import json
import subprocess
import sys
import unittest

from color_conversion import hsb_to_rgb
from color_conversion import parse_hex
from color_conversion import parse_rgb_text
from color_conversion import rgb_to_hsb


class ColorConversionTests(unittest.TestCase):
    def test_parse_hex(self) -> None:
        self.assertEqual(parse_hex("#FF5733"), (255, 87, 51))

    def test_parse_rgb_text(self) -> None:
        self.assertEqual(parse_rgb_text("255, 87, 51"), (255, 87, 51))

    def test_rgb_to_hsb(self) -> None:
        self.assertEqual(rgb_to_hsb(255, 0, 0), (0, 100, 100))

    def test_hsb_to_rgb(self) -> None:
        self.assertEqual(hsb_to_rgb(120, 100, 100), (0, 255, 0))

    def test_cli_output(self) -> None:
        output = subprocess.check_output(
            [sys.executable, "color_conversion.py", "--hex", "#FF0000"],
            text=True,
        )
        data = json.loads(output)
        self.assertEqual(data["hex"], "#FF0000")
        self.assertEqual(data["rgb"], {"r": 255, "g": 0, "b": 0})
        self.assertEqual(data["hsb"], {"h": 0, "s": 100, "b": 100})


if __name__ == "__main__":
    unittest.main()
