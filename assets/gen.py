"""Generate the profile's pixel-art SVGs (banner + 16x16 icons). Run: python assets/gen.py"""

from pathlib import Path

OUT = Path(__file__).resolve().parent

# One palette for everything.
P = {
    "k": "#141a26",  # outline
    "d": "#1c2333",  # dark tile
    "D": "#232c40",  # tile alt
    "w": "#e8ecf4",  # white
    "g": "#8b95a8",  # grey
    "b": "#5aa9ff",  # blue team
    "B": "#2f6fd1",  # blue shade
    "r": "#ff6b6b",  # red team
    "R": "#c23b45",  # red shade
    "y": "#ffd25a",  # gold
    "Y": "#d99a1e",  # gold shade
    "t": "#4fd1a5",  # teal
    "p": "#b48cff",  # purple
}

FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "G": ["01111", "10000", "10000", "10011", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
    " ": ["000"] * 7,
}


def text_rects(s: str, x: int, y: int, px: int, color: str) -> tuple[str, int]:
    out = []
    for ch in s:
        g = FONT[ch]
        for r, row in enumerate(g):
            for c, v in enumerate(row):
                if v == "1":
                    out.append(f'<rect x="{x + c * px}" y="{y + r * px}" width="{px}" height="{px}" fill="{color}"/>')
        x += (len(g[0]) + 1) * px
    return "".join(out), x


def text_width(s: str, px: int) -> int:
    return sum((len(FONT[ch][0]) + 1) * px for ch in s) - px


def sprite(rows: list[str], x: int, y: int, px: int) -> str:
    out = []
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch != ".":
                out.append(f'<rect x="{x + c * px}" y="{y + r * px}" width="{px}" height="{px}" fill="{P[ch]}"/>')
    return "".join(out)


BOT_BLUE = ["..kkkk..", ".kbbbbk.", "kbwkbwbk", "kbbbbbbk", "kBbbbbBk", ".kBBBBk.", ".kk..kk.", "........"]
BOT_RED = [row.replace("b", "r").replace("B", "R") for row in BOT_BLUE]
HQ_BLUE = ["kkkkkkkk", "kbbbbbbk", "kbwbbwbk", "kbbbbbbk", "kbbkkbbk", "kBBkkBBk", "kkkkkkkk", "........"]
HQ_RED = [row.replace("b", "r").replace("B", "R") for row in HQ_BLUE]
GOLD = ["........", "........", "...kk...", "..kyyk..", ".kyyYyk.", ".kYyyYk.", "..kkkk..", "........"]


def banner() -> str:
    W, H = 960, 200
    px = 4
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
             f'shape-rendering="crispEdges">', f'<rect width="{W}" height="{H}" fill="{P["k"]}"/>']
    # floor: checker tiles of 32px along the bottom band
    tile = 32
    y0 = 128
    for i in range(W // tile):
        for j in range((H - y0) // tile + 1):
            parts.append(f'<rect x="{i * tile}" y="{y0 + j * tile}" width="{tile}" height="{tile}" '
                         f'fill="{P["d"] if (i + j) % 2 else P["D"]}"/>')
    # name
    name = "SEONGWON HWANG"
    nx = (W - text_width(name, 6)) // 2
    s, _ = text_rects(name, nx, 26, 6, P["w"])
    parts.append(s)
    sub = "GAMES + BATTLECODE / SKKU SE"
    sx = (W - text_width(sub, 3)) // 2
    s, _ = text_rects(sub, sx, 90, 3, P["g"])
    parts.append(s)
    # units on the board (y = tile row top + 0)
    ty = y0 + 20
    parts.append(sprite(HQ_BLUE, 64, ty, px))
    parts.append(sprite(HQ_RED, W - 64 - 32, ty, px))
    for gx in (300, 448, 640):
        parts.append(sprite(GOLD, gx, ty + 4, px))
    # bobbing units
    for spr, x, delay in ((BOT_BLUE, 200, "0s"), (BOT_BLUE, 370, "0.4s"), (BOT_RED, 560, "0.2s"),
                          (BOT_RED, 720, "0.6s")):
        parts.append(f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" '
                     f'dur="1.2s" begin="{delay}" repeatCount="indefinite" calcMode="discrete" '
                     f'keyTimes="0;0.5;1"/>{sprite(spr, x, ty, px)}</g>')
    # shots traded between the front units
    parts.append(f'<rect y="{ty + 12}" width="8" height="4" fill="{P["b"]}">'
                 f'<animate attributeName="x" values="404;556" dur="1.6s" repeatCount="indefinite"/></rect>')
    parts.append(f'<rect x="552" y="{ty + 16}" width="8" height="4" fill="{P["r"]}" opacity="0">'
                 f'<set attributeName="opacity" to="1" begin="0.8s"/>'
                 f'<animate attributeName="x" values="552;404" dur="1.6s" begin="0.8s" repeatCount="indefinite"/></rect>')
    parts.append("</svg>")
    return "".join(parts)


# 16x16 icons. '.' = transparent.
ICONS = {
    "school": [
        "................",
        "................",
        ".......kk.......",
        ".....kkppkk.....",
        "...kkppppppkk...",
        ".kkppppppppppkk.",
        "..kkppppppppkky.",
        "....kkppppkk..y.",
        "....kgkkkkgk..y.",
        "....kgggggk..kyk",
        "....kgggggk..kyk",
        ".....kkkkk....k.",
        "................",
        "................",
        "................",
        "................",
    ],
    "build": [
        "................",
        "................",
        "....kk....kk....",
        "...ktk....ktk...",
        "..ktk......ktk..",
        ".ktk...kk...ktk.",
        "ktk....kk....ktk",
        "ktk...kk.....ktk",
        ".ktk..kk....ktk.",
        "..ktk.kk...ktk..",
        "...ktkk...ktk...",
        "....kk....kk....",
        "................",
        "................",
        "................",
        "................",
    ],
    "trophy": [
        "................",
        "...kkkkkkkkkk...",
        ".kkkyyyyyyyykkk.",
        "kyk.kyyyyyyk.kyk",
        "kyk.kyyyyyyk.kyk",
        ".kykkyyyyyykkyk.",
        "..kkkyyyyyykkk..",
        "....kYyyyyYk....",
        ".....kYyyYk.....",
        "......kYYk......",
        "......kyyk......",
        ".....kYyyYk.....",
        "....kkkkkkkk....",
        "....kYYYYYYk....",
        "....kkkkkkkk....",
        "................",
    ],
    "wumpus": [
        "................",
        "...k........k...",
        "..kpk......kpk..",
        "..kppkkkkkkppk..",
        "..kppppppppppk..",
        ".kpppppppppppk..",
        ".kppkkppppkkpk..",
        ".kppkykppkykpk..",
        ".kppppppppppppk.",
        ".kpppkkkkkkpppk.",
        ".kppkwkwwkwkppk.",
        ".kpppkkkkkkpppk.",
        "..kppppppppppk..",
        "...kkkkkkkkkk...",
        "................",
        "................",
    ],
    "battle": [
        "................",
        "kk............kk",
        "kgk..........kgk",
        ".kgk........kgk.",
        "..kgk......kgk..",
        "...kgk....kgk...",
        "....kgk..kgk....",
        ".....kgkkgk.....",
        "......kggk......",
        ".....kgkkgk.....",
        "..kkkgk..kgkkk..",
        "..kyyk....kyyk..",
        "..kyk......kyk..",
        ".kyk........kyk.",
        ".kk..........kk.",
        "................",
    ],
    "judge": [
        "................",
        ".......gg.......",
        ".......gg.......",
        ".gggggggggggggg.",
        ".g.....gg.....g.",
        ".g.....gg.....g.",
        "g.g....gg....g.g",
        "g.g....gg....g.g",
        "tttt...gg...bbbb",
        "tttt...gg...bbbb",
        ".......gg.......",
        ".......gg.......",
        ".....gggggg.....",
        "....kggggggk....",
        "....kkkkkkkk....",
        "................",
    ],
    "twin": [
        "................",
        "......kkkk......",
        "....kkttttkk....",
        "..kkttttttttkk..",
        "..kkkkttttkkkk..",
        "..kggkkkkkkbbk..",
        "..kgggg.kbbbbk..",
        "..kggg.gkbbbbk..",
        "..kgggg.kbbbbk..",
        "..kgg.ggkbbbbk..",
        "..kggg.gkbbbbk..",
        "..kkggggkbbbkk..",
        "....kkggkbkk....",
        "......kkkk......",
        "................",
        "................",
    ],
    "phone": [
        "................",
        "....kkkkkkkk....",
        "...kggggggggk...",
        "...kgkkkkkkgk...",
        "...kgkyyyykgk...",
        "...kgkyyyykgk...",
        "...kgkyyyykgk...",
        "...kgkyyyykgk...",
        "...kgkyyyykgk...",
        "...kgkyyyykgk...",
        "...kgkkkkkkgk...",
        "...kggggggggk...",
        "...kgggkkgggk...",
        "...kggggggggk...",
        "....kkkkkkkk....",
        "................",
    ],
    "algo": [
        "................",
        "......kkkk......",
        "......kbbk......",
        "......kkkk......",
        ".......gg.......",
        "......g..g......",
        ".....g....g.....",
        "...kkkk..kkkk...",
        "...ktk...kttk...",
        "...kkkk..kkkk...",
        "..g..g....g..g..",
        ".g...g....g...g.",
        "kkk.kkk..kkk.kkk",
        "kyk.kyk..kyk.kyk",
        "kkk.kkk..kkk.kkk",
        "................",
    ],
    "mail": [
        "................",
        "................",
        "................",
        ".kkkkkkkkkkkkkk.",
        ".kwkwwwwwwwwkwk.",
        ".kwwkwwwwwwkwwk.",
        ".kwwwkwwwwkwwwk.",
        ".kwwwwkwwkwwwwk.",
        ".kwwwwwkkwwwwwk.",
        ".kwwwwwwwwwwwwk.",
        ".kwwwwwwwwwwwwk.",
        ".kwwwwwwwwwwwwk.",
        ".kkkkkkkkkkkkkk.",
        "................",
        "................",
        "................",
    ],
}


def icon(rows: list[str]) -> str:
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), rows
    body = sprite(rows, 0, 0, 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" '
            f'shape-rendering="crispEdges">{body}</svg>')


def main() -> None:
    (OUT / "banner.svg").write_text(banner(), encoding="utf-8")
    for name, rows in ICONS.items():
        (OUT / f"{name}.svg").write_text(icon(rows), encoding="utf-8")
    # contact sheet for review (not used by the README)
    cells = "".join(f'<div><img src="{n}.svg" width="64"><br>{n}</div>' for n in ICONS)
    (OUT / "_preview.html").write_text(
        '<body style="margin:0;background:#0d1117;color:#ccc;font:12px monospace">'
        '<img src="banner.svg" width="960"><div style="display:flex;gap:16px;padding:16px;'
        'image-rendering:pixelated">' + cells + "</div>"
        '<div style="display:flex;gap:16px;padding:16px;background:#fff;color:#333">' + cells + "</div></body>",
        encoding="utf-8")


if __name__ == "__main__":
    main()
