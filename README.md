# Color Conversion CLI

`color-conversion-cli` is a lightweight Python command-line utility for converting between HEX, RGB, and HSB color formats.

## Features
- Convert HEX to RGB and HSB
- Convert RGB to HEX and HSB
- Convert HSB to RGB and HEX
- Print structured JSON output for scripting or quick inspection

## Usage
```bash
python color_conversion.py --hex "#FF5733"
python color_conversion.py --rgb "255,87,51"
python color_conversion.py --hsb "11,80,100"
```

## Example Output
```json
{
  "rgb": { "r": 255, "g": 87, "b": 51 },
  "hex": "#FF5733",
  "hsb": { "h": 11, "s": 80, "b": 100 }
}
```

## Why This Repo
This project shows clean CLI design, input validation, color-space conversion logic, and basic automated test coverage in a small, reusable tool.
