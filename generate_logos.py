from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter


OUTPUT_DIR = Path(__file__).resolve().parent
ULISES_SOURCE = OUTPUT_DIR / "ulises_ref.png"
PALETTE = {
    "W": 255,
    "G": 239,
    "K": 234,
    "R": 196,
    "S": 160,
    "C": 51,
    "D": 39,
    "P": 141,
    "A": 123,
    "L": 150,
    "E": 41,
    "O": 208,
    "Y": 178,
    "V": 113,
    "T": 79,
    "B": 69,
    "U": 63,
    "M": 97,
}

LOGOS = {
    "github": [
        "....WW.........WW....",
        "....WWW.......WWW....",
        "....WWWWWW.WWWWWW....",
        "...WWWWWWWWWWWWWWW...",
        "..WWWWWWWWWWWWWWWWW..",
        "..WWWWWWWWWWWWWWWWW..",
        "..WWWWWWWWWWWWWWWWW..",
        "...WWWWWWWWWWWWWWW...",
        "....WWWWWWWWWWWWW....",
        "......WWWWWWWWW......",
        ".WW.....WWWWW.....WW.",
        "..WWW..WWWWWWW..WWW..",
        "...WWWWWWWWWWWWWWW...",
        ".....WWWWWWWWWWW.....",
        ".......WWWWWWW.......",
        ".......WWWWWWW.......",
    ],
    "openclaw": [
        "....S...........S....",
        ".....S..RRRRR..S.....",
        "......RRRRRRRRR......",
        "....RRRRRRRRRRRRR....",
        "...RRRRRRRRRRRRRRR...",
        "...RRKKKRRRRRKKKRR...",
        "..SSSKCKRRRRRKCKSSS..",
        ".SSSSKKKRRRRRKKKSSSS.",
        "SSSSSRRRRRRRRRRRSSSSS",
        "SSSSSRRRRRRRRRRRSSSSS",
        ".SSSSRRRRRRRRRRRSSSS.",
        "..SS.RRRRRRRRRRR.SS..",
        "......RRRRRRRRR......",
        ".......RRRRRRR.......",
        "......RRR...RRR......",
        "......SSS...SSS......",
    ],
    "docker": [
        ".........DD..........",
        ".........DD..........",
        ".....DD..DD..DD......",
        ".....DD..DD..DD......",
        "..DD.DD..DD..DD......",
        "..DD.DD..DD..DD..D...",
        "................DDD..",
        ".DDDDDDDDDDDDDDDDDDD.",
        ".DDDDDDDDDDDDDDDDDDD.",
        "..DDDDDDDDDDDDDDDDD..",
        "...DDDDDDDDDDDDDDD...",
        ".....DDDDDDDDDDD.....",
    ],
    "archlinux": [
        ".........W.........",
        "........WWW........",
        "........WWW........",
        ".......WWWWW.......",
        "......WW.WWWW......",
        "......W...WWWW.....",
        ".....WWWWWWWWWW....",
        "....WWWWWWWWWWWW...",
        "...WWWWWW..WWWWWW..",
        "..WWWWWW....WWWWWW.",
        ".WWWWWW......WW.WWW",
        "WWWWWW........WW..W",
        "WWW..............WW",
    ],
    "logo1_marco": [
        "WWWWWWWWW",
        "WWWWWWWWW",
        "WW.....WW",
        "WW.....WW",
        "WWGGGGGWW",
        "WWGGGGGWW",
        "WWGGGGGWW",
        "WWGGGGGWW",
        "WWWWWWWWW",
        "WWWWWWWWW",
    ],
    "logo2_mascota": [
        "......PPPPPPP......",
        ".....PPPPPPPPP.....",
        "....AAAAAAAAAAA....",
        "...AAAAKKKKKAAAA...",
        "...AAAKKKKKKKAAA...",
        "...AAAKKKKKKKAAA...",
        "...AAAAKKKKKAAAA...",
        "..PPAAAAAAAAAAAPP..",
        ".PPPPKKKKKKKKKPPPP.",
        "PPPPPKKLKKKLKKPPPPP",
        "PPPPPKKLKKKLKKPPPPP",
        ".PPPPKKKKKKKKKPPPP.",
        "...PPPPPPPPPPPPP...",
    ],
    "logo3_arcoiris_A": [
        ".....OO.....",
        "....YOOR....",
        "...VYOORR...",
        "...VVOORR...",
        "..VVTTMMRR..",
        "..VBB..BBU..",
        ".TTB....BBU.",
        ".TB......BUU",
        "BBB......UUU",
    ],
    "logo4_verde": [
        ".....EEEEE.....",
        ".....EEEEE.....",
        ".....EEEEE.....",
        ".....EEEEE.....",
        ".....EEEEE.....",
        "EEEEE.....EEEEE",
        "EEEEE.....EEEEE",
        "EEEEE.....EEEEE",
        "EEEEE.....EEEEE",
        "EEEEE....EEEEEE",
        ".....EEEEEEEEEE",
        ".....EEEEEEEEE.",
        ".....EEEEEEEE..",
        ".....EEEEEEE...",
        ".....EEEEE.....",
    ],
}


def generate_ulices_tui_hybrid(output: Path, width: int = 76, height: int = 41) -> Path:
    image = Image.open(ULISES_SOURCE).convert("RGBA")
    background = Image.new("RGBA", image.size, (0, 0, 0, 255))
    rgb = Image.alpha_composite(background, image).convert("RGB")
    rgb = ImageEnhance.Contrast(rgb).enhance(1.4)
    rgb = ImageEnhance.Sharpness(rgb).enhance(2.0)

    gray_hi = rgb.resize((width, height * 2), Image.Resampling.LANCZOS).convert("L")
    edges_hi = gray_hi.filter(ImageFilter.FIND_EDGES)
    lines = []
    background_threshold = 24

    for y in range(height):
        line = []
        current_color = None
        for x in range(width):
            top = gray_hi.getpixel((x, y * 2))
            bottom = gray_hi.getpixel((x, y * 2 + 1))
            luminance = (top + bottom) // 2
            edge = max(
                edges_hi.getpixel((x, y * 2)),
                edges_hi.getpixel((x, y * 2 + 1)),
            )

            if top < background_threshold and bottom < background_threshold:
                if current_color is not None:
                    line.append("\x1b[0m")
                    current_color = None
                line.append(" ")
                continue

            active_luminance = max(top, bottom)
            color = 233 + min(22, int(active_luminance / 255 * 22))
            if color != current_color:
                line.append(f"\x1b[38;5;{color}m")
                current_color = color

            if top >= background_threshold and bottom < background_threshold:
                line.append("▀")
            elif top < background_threshold and bottom >= background_threshold:
                line.append("▄")
            elif edge > 85 and luminance < 170:
                if luminance > 125:
                    line.append("▒")
                elif luminance > 85:
                    line.append("░")
                elif luminance > 55:
                    line.append("•")
                else:
                    line.append("·")
            elif luminance > 215:
                line.append("█")
            elif luminance > 175:
                line.append("▓")
            elif luminance > 130:
                line.append("▒")
            elif luminance > 85:
                line.append("░")
            elif luminance > 50:
                line.append(":")
            else:
                line.append("·")

        if current_color is not None:
            line.append("\x1b[0m")
        elif not line or line[-1] != "\x1b[0m":
            line.append("\x1b[0m")
        lines.append("".join(line))

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output


def save_ans(name: str, matrix: list[str], palette: dict[str, int] = PALETTE) -> Path:
    if not matrix or any(not row for row in matrix):
        raise ValueError(f"{name}: matrix must contain non-empty rows")

    if any(len(row) != len(matrix[0]) for row in matrix):
        raise ValueError(f"{name}: matrix rows must have equal width")
    if any(symbol not in palette and symbol != "." for row in matrix for symbol in row):
        raise ValueError(f"{name}: matrix contains a symbol missing from the palette")

    lines = []
    for row in matrix:
        line = []
        current_color = None
        for symbol in row:
            if symbol == ".":
                if current_color is not None:
                    line.append("\x1b[0m")
                    current_color = None
                line.append(" ")
                continue

            color = palette[symbol]
            if color != current_color:
                line.append(f"\x1b[38;5;{color}m")
                current_color = color
            line.append("█")

        if current_color is not None:
            line.append("\x1b[0m")
        elif not line or line[-1] != "\x1b[0m":
            line.append("\x1b[0m")
        lines.append("".join(line))

    output = OUTPUT_DIR / f"{name}.ans"
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output


if __name__ == "__main__":
    for logo_name, logo_matrix in LOGOS.items():
        print(f"Generated: {save_ans(logo_name, logo_matrix)}")
    for output_name in ("ulices", "ulises_tui_pro"):
        output = generate_ulices_tui_hybrid(OUTPUT_DIR / f"{output_name}.ans")
        print(f"Generated: {output}")
