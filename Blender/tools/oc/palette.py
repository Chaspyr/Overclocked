"""The shared palette: 512x512 pixels, 8x8 color cells, one flat color per cell. Colors in MORE have a quarter of a cell.

The colors and their tones come from Docs/art-direction.md.
Cells never move once a model has been delivered, because models point at them.
The agent palette is a second picture, for the agents from Ping on and the things they hold. See AGENT.
Write both pictures again with:  blender --background --factory-startup --python-exit-code 1 --python Blender/tools/make_palette.py
"""
import struct
import zlib
from pathlib import Path

SIZE = 512
GRID = 8
CELL = SIZE // GRID
FILE = Path(__file__).resolve().parents[1] / "palette.png"

# Base colors of the environment: (lighter tone, base, darker tone).
ENVIRONMENT = {
    "Cream": ("F5EDDC", "E9DDC6", "CFC0A3"),
    "Sand": ("EADBBE", "D9C4A0", "BDA682"),
    "Clay": ("DBC4B4", "C9AE9C", "AD9180"),
    "Sage": ("C8D1BC", "B4BFA6", "98A389"),
    "Teal": ("BCD1CE", "A3BDBA", "86A19E"),
    "Mist": ("DADFE3", "C3C9CF", "A6ADB5"),
    "Stone": ("AEB1B6", "A3A6AB", "8E9197"),
}
PLAYERS = {
    "Ink": "262B40",
    "Graphite": "3B4152",
    "Surge": "FFC21F",
    "Haze": "7B5CF0",
    "Ping": "5FE3C0",
    "Patch": "E0568F",
}
# People, and the metal and leather they carry. None: there is no such tone.
PEOPLE = {
    "Skin Deep": ("704839", "5C3A2C", "482C21"),
    "Skin Brown": ("A06A52", "8A5640", "704433"),
    "Skin Tan": ("C58F6D", "B07A58", "946347"),
    "Skin Fair": ("E8BCA1", "D9A587", "BF8A6C"),
    "Hair Black": ("40363A", "2B2422", None),
    "Hair Brown": ("674838", "4E3529", None),
    "Gunmetal": ("6B7180", "555B6A", None),
    "Leather": (None, "54403A", None),
}
# Added later. Each tone gets the next free quarter of a cell, so ONLY ADD AT THE END: anything else moves delivered colors.
MORE = {
    "Skin Olive": ("D3AA82", "C2966C", "A47C56"),
    "Skin Pale": ("F4D6C4", "EBC3AB", "D3A78F"),
    "Hair Light Brown": ("946B49", "7A5538", "614229"),
    "Hair Blonde": ("E0BC72", "D0A552", "AD853B"),
    "Hair Platinum": ("EFE2C0", "E4D2A4", "C6B283"),
    "Hair Ginger": ("CF7142", "B9582B", "96431F"),
    "Hair Auburn": ("8E4433", "743223", "5A2519"),
    "Hair Gray": ("A3A1A7", "8A888E", "6E6C73"),
    "Hair White": ("E8E6E2", "DAD7D2", "BDB9B3"),
    "Pine": ("3A7464", "2B5A4E", "1F453B"),   # clothes of Haze
    "Plum": ("6E4A71", "5B3A5E", "4A2E4D"),   # clothes of Haze
}
FREE = [(7, 0), (7, 1), (7, 2), (6, 3), (7, 3), (6, 4), (7, 4), (7, 5), (4, 7), (5, 7), (6, 7), (7, 7)]  # cells MORE may split
ACCENTS = ("Surge", "Haze", "Ping", "Patch", "Loop", "Banner", "Byte", "Branch")
# Only for the gameplay object itself. White is the blinking light of the bomb.
RESERVED = {
    "Enemy": "F02E3C",
    "Enemy Option": "FFE100",
    "Ally": "2F80FF",
    "Bomb": "FF7A1A",
    "Slowing Field": "35C4FF",
    "White": "FFFFFF",
}
UNUSED = "FF00FF"  # loud, so a face that lands in an empty cell is obvious

CELLS = {}  # name -> (x, y, size) in pixels, from the upper left corner of the picture
HEX = {}    # name -> hex


def _place(name, column, row, hex_color):
    CELLS[name] = (column * CELL, row * CELL, CELL)
    HEX[name] = hex_color


for _i, (_name, _tones) in enumerate(ENVIRONMENT.items()):
    for _row, (_suffix, _hex) in enumerate(zip((" Light", "", " Dark"), _tones)):
        _place(_name + _suffix, _i, _row, _hex)
for _i, (_name, _hex) in enumerate(PLAYERS.items()):
    _place(_name, _i, 3, _hex)
for _i, (_name, _hex) in enumerate(RESERVED.items()):
    _place(_name, _i, 4, _hex)
for _i, (_name, _tones) in enumerate(PEOPLE.items()):
    for _row, (_suffix, _hex) in enumerate(zip((" Light", "", " Dark"), _tones)):
        if _hex:
            _place(_name + _suffix, _i, 5 + _row, _hex)

PART = CELL // 2
_spots = [(c * CELL + x, r * CELL + y, PART) for c, r in FREE for y in (0, PART) for x in (0, PART)]
_wanted = [(_name + _suffix, _hex) for _name, _tones in MORE.items() for _suffix, _hex in zip((" Light", "", " Dark"), _tones) if _hex]
if len(_wanted) > len(_spots):
    raise ValueError(f"The palette is full: {len(_wanted)} added tones, room for {len(_spots)}")
for (_name, _hex), _spot in zip(_wanted, _spots):
    CELLS[_name], HEX[_name] = _spot, _hex

NAMES = list(CELLS)
_BY_PART = {}
for _name, (_x, _y, _size) in CELLS.items():
    for _dx in range(0, _size, PART):
        for _dy in range(0, _size, PART):
            _key = (_x + _dx) // PART, (_y + _dy) // PART
            if _key in _BY_PART:
                raise ValueError(f"{_name} and {_BY_PART[_key]} share a place in the palette")
            _BY_PART[_key] = _name


# --- the agent palette: a second picture, for the agents from Ping on and the things they hold ---
AGENT_FILE = FILE.with_name("agent_palette.png")
# (lighter, base, darker). None: every tone the shared palette has of this color, with exactly the same values.
# Each tone gets the next free cell of 32x32, from left to right and from top to bottom, so ONLY ADD AT THE END.
AGENT = {
    "Ink": None, "Graphite": None, "Gunmetal": None, "Leather": None, "Cream": None, "Pine": None,
    "Skin Deep": None, "Skin Tan": None, "Skin Pale": None, "Skin Brown": None, "Skin Fair": None, "Skin Olive": None,
    "Hair Black": None, "Hair Gray": None, "Hair Blonde": None, "Hair Ginger": None, "Hair Brown": None,
    "Rust": ("A05A3E", "87432A", "6B3320"),
    "Petrol": ("416B80", "2F5568", "234352"),
    "Denim": ("4A6A94", "36547C", "294263"),
    "Cocoa": ("735545", "5E4334", "483226"),
    "Moss": ("63703F", "4E5A2E", "3C4622"),
    "Mustard": ("927031", "765516", "5B4010"),
    "Wine": ("76344B", "5E2438", "481A2A"),
    "Midnight": ("434B82", "2E3566", "22284E"),
    "Canvas": ("77683F", "5F5230", "494024"),
    "Mulberry": ("924870", "7A3157", "5E2342"),
    "Ping": (None, "5FE3C0", "3DB797"),
    "Patch": (None, "E0568F", "B93F72"),
    "Loop": (None, "3D8D9B", "2D6E7A"),
    "Banner": (None, "CC70F2", "A24FC8"),
    "Byte": (None, "FDCBF8", "D99CD4"),
    "Branch": ("7CCB34", "62B811", "4A8F0C"),
}
AGENT_CELLS = {}    # name -> (x, y, size) in pixels, as CELLS
_AGENT_AT = {}      # (column, row) -> name
for _name, _tones in AGENT.items():
    for _suffix, _hex in zip((" Light", "", " Dark"), _tones or (HEX.get(_name + s) for s in (" Light", "", " Dark"))):
        if not _hex:
            continue
        _full, (_row, _column) = _name + _suffix, divmod(len(AGENT_CELLS), SIZE // PART)
        if _row >= SIZE // PART:
            raise ValueError("The agent palette is full")
        if HEX.setdefault(_full, _hex) != _hex:
            raise ValueError(f"{_full} is {HEX[_full]} in the shared palette and {_hex} in the agent palette")
        if _full not in CELLS:
            NAMES.append(_full)
        AGENT_CELLS[_full], _AGENT_AT[_column, _row] = (_column * PART, _row * PART, PART), _full


# --- the own colors of one model, for the few that don't use the shared palette ---
OWN = {}            # name -> name of its base color
_OWN_AT = {}        # (column, row) -> name
_SHARED = len(NAMES)


def own(colors):
    """Give a model its own small picture. colors: {"Steel": "282A2E"}, or ("060607",) for a color without tones.
    Every color gets the tones of the baseline guns: a little lighter on top, and clearly lighter on "Steel Edge"."""
    for name in OWN:
        del CELLS[name], HEX[name]
    del NAMES[_SHARED:]
    OWN.clear()
    _OWN_AT.clear()
    for name, value in colors.items():
        if name in HEX:
            raise ValueError(f"{name} is already a color of the shared palette or the agent palette")
        flat = not isinstance(value, str)
        value = (value[0] if flat else value).lstrip("#").upper()
        for suffix, add in (("", 0),) if flat else (("", 0), (" Up", 7), (" Down", -5), (" Edge", 24), (" Edge Up", 38), (" Edge Down", 7)):
            spot = divmod(len(OWN), GRID)[::-1]
            if spot[1] >= GRID:
                raise ValueError("Too many own colors for one picture")
            OWN[name + suffix], _OWN_AT[spot] = name, name + suffix
            _place(name + suffix, *spot, "".join(f"{max(0, min(255, int(value[i:i + 2], 16) + add)):02X}" for i in (0, 2, 4)))
            NAMES.append(name + suffix)


def shade(name, up):
    """The tone of an own color for a face that looks up (up = 1), down (-1) or sideways, as the baseline guns do it."""
    if name not in OWN or name.endswith((" Up", " Down")):
        return name
    toned = name + (" Up" if up > 0.4 else " Down" if up < -0.4 else "")
    return toned if toned in OWN else name


def write_own(path):
    size = 32
    rows = []
    for row in range(GRID):
        line = b"".join(bytes.fromhex(HEX[_OWN_AT[c, row]] if (c, row) in _OWN_AT else UNUSED) * size for c in range(GRID))
        rows += [line] * size
    write_png(path, size * GRID, size * GRID, rows)


def base(name):
    """'Cream Light' -> 'Cream'."""
    if name in OWN:
        return OWN[name]
    for suffix in (" Light", " Dark"):
        if name.endswith(suffix):
            return name[: -len(suffix)]
    return name


def rgb(name):
    h = HEX[name]
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _cell(name, agent):
    cells = AGENT_CELLS if agent else CELLS
    if name not in cells:
        raise ValueError(f"{name} is not in the {'agent' if agent else 'shared'} palette")
    return cells[name]


def uv_center(name, agent=False):
    """agent: in the agent palette instead of the shared one."""
    x, y, size = _cell(name, agent)
    return (x + size / 2) / SIZE, 1 - (y + size / 2) / SIZE


def reach(name, agent=False):
    """How far a face may reach from the middle of its cell, as a part of the picture. Far from every edge."""
    return 6 / 64 * _cell(name, agent)[2] / SIZE


def name_at(u, v, own=False, agent=False):
    """Name of the cell under a UV position, or None for an unused cell or outside the picture. own: in the model's own picture.
    agent: in the agent palette."""
    if not (0 <= u < 1 and 0 < v <= 1):
        return None
    if own:
        return _OWN_AT.get((int(u * GRID), int((1 - v) * GRID)))
    return (_AGENT_AT if agent else _BY_PART).get((int(u * SIZE // PART), int((1 - v) * SIZE // PART)))


def write_png(path, width, height, rgb_rows, level=9):
    """Write an 8-bit RGB picture. rgb_rows: one bytes object per row, top row first."""
    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))
    raw = b"".join(b"\0" + bytes(row) for row in rgb_rows)
    Path(path).write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, level))
        + chunk(b"IEND", b""))


def write_palette(path=FILE, cells=_BY_PART):
    rows = []
    for row in range(SIZE // PART):
        line = b""
        for column in range(SIZE // PART):
            name = cells.get((column, row))
            line += bytes.fromhex(HEX[name] if name else UNUSED) * PART
        rows += [line] * PART
    write_png(path, SIZE, SIZE, rows)


def write_agent_palette(path=AGENT_FILE):
    write_palette(path, _AGENT_AT)
