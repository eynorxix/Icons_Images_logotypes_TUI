---
name: tui-logo-maker
description: Create or update colored ANSI TUI logos in this project from pixel matrices, then generate and verify their .ans previews.
---

# Creating TUI logos

Use this skill when creating or editing the pixel-art logos in this project.

## Source of truth

- Work in `generate_logos.py`; its `LOGOS` matrices and `PALETTE` define the artwork and colors.
- Each matrix row is a string. `.` means an empty cell; every other symbol must exist in `PALETTE`.
- Keep all rows in a matrix the same width. The generator validates the dimensions and palette symbols.
- Each non-empty cell renders as `█`. Palette values are ANSI-256 foreground color indexes.
- Do not add a background color: empty cells remain spaces, showing the terminal's existing background.

## Generate and verify

1. Edit or add a matrix and its palette symbols in `generate_logos.py`.
2. Add the logo to `LOGOS` using the output basename as its key.
3. Run `python generate_logos.py` from the project directory. The script writes `.ans` files beside itself.
4. Preview an output in a terminal that supports ANSI colors, for example `cat logo_name.ans`.
5. Confirm the visible rows match the matrix, color runs use `ESC[38;5;<index>m`, and each row resets styling with `ESC[0m`.

Do not export these colored previews as plain `.txt` files. If a native Durdraw `.dur` file is requested, create it through Durdraw and verify it with Durdraw; do not assume a hand-written gzip/JSON layout is compatible.

When visual reference images are not available, describe the result as matching the supplied matrix and palette rather than claiming exact color calibration to an image.
