from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"
BUILD = ROOT / "build"
RELEASE = ROOT / "release"

WEIGHT_PREFIX = "W"
WEIGHTS = tuple(range(1, 28))

# Dream Han CJK Sans quadratic interpolation values after removing avar.
CJK_WEIGHT_VALUES = (
    "250",
    "270.4",
    "291.01",
    "311.85",
    "332.94",
    "354.3",
    "375.95",
    "397.91",
    "420.2",
    "442.84",
    "465.85",
    "489.25",
    "513.06",
    "537.3",
    "561.99",
    "587.15",
    "612.8",
    "638.96",
    "665.65",
    "692.89",
    "720.7",
    "749.1",
    "778.11",
    "807.75",
    "838.04",
    "869",
    "900",
)

# Google Sans Flex covers wght 1..1000 and has no avar. Its wght coordinates
# are intentionally independent from the Source Han Sans design-space coordinates.
LATIN_FLEX_WEIGHT_VALUES = (
    "79.83",
    "106.81",
    "134.06",
    "161.62",
    "189.51",
    "217.76",
    "246.41",
    "275.47",
    "304.97",
    "334.93",
    "365.39",
    "396.41",
    "422.67",
    "448.45",
    "474.71",
    "501.47",
    "528.76",
    "556.6",
    "585",
    "613.99",
    "643.61",
    "673.85",
    "704.74",
    "736.31",
    "768.59",
    "801.58",
    "834.63",
)

# Other axes stay at the official normal defaults used by Google Fonts.
LATIN_AXIS_VALUES = tuple(
    {
        "opsz": "18",
        "wdth": "100",
        "wght": value,
        "GRAD": "0",
        "ROND": "0",
        "slnt": "0",
    }
    for value in LATIN_FLEX_WEIGHT_VALUES
)

# Public OS/2 weight classes follow Dream Han Sans' quadratic output weights.
# W12/W22 are still marked regular/bold through style-link metadata.
PUBLIC_WEIGHT_CLASSES = (
    250,
    270,
    291,
    312,
    333,
    354,
    376,
    398,
    420,
    443,
    466,
    489,
    513,
    537,
    562,
    587,
    613,
    639,
    666,
    693,
    721,
    749,
    778,
    808,
    838,
    869,
    900,
)

STYLE_LINK_REGULAR = 12
STYLE_LINK_BOLD = 22


@dataclass(frozen=True)
class Region:
    code: str
    english_name: str
    localized_name: str | None
    cjk_source_file: Path


GOOGLE_SANS_FLEX_VF = (
    SOURCES
    / "Google_Sans_Flex"
    / "GoogleSansFlex-VariableFont_GRAD,ROND,opsz,slnt,wdth,wght.ttf"
)
SOURCE_HAN_SANS_HC_VF = SOURCES / "source-han-sans" / "SourceHanSansHC-VF.ttf"

REGIONS = (
    Region(
        code="SC",
        english_name="Graft Han Sans SC",
        localized_name="系源黑体 SC",
        cjk_source_file=SOURCES / "source-han-sans" / "SourceHanSansSC-VF.ttf",
    ),
    Region(
        code="TC",
        english_name="Graft Han Sans TC",
        localized_name="繫源黑體 TC",
        cjk_source_file=SOURCES / "source-han-sans" / "SourceHanSansTC-VF.ttf",
    ),
    Region(
        code="HC",
        english_name="Graft Han Sans HC",
        localized_name="繫源黑體 HC",
        cjk_source_file=SOURCE_HAN_SANS_HC_VF,
    ),
    Region(
        code="JP",
        english_name="Graft Han Sans JP",
        localized_name="繋ノ角ゴ JP",
        cjk_source_file=SOURCES / "source-han-sans" / "SourceHanSans-VF.ttf",
    ),
    Region(
        code="KR",
        english_name="Graft Han Sans KR",
        localized_name="접본고딕 KR",
        cjk_source_file=SOURCES / "source-han-sans" / "SourceHanSansK-VF.ttf",
    ),
)

REQUIRED_SOURCES = tuple(
    dict.fromkeys(
        (
            *(region.cjk_source_file for region in REGIONS),
            GOOGLE_SANS_FLEX_VF,
        )
    )
)


def weight_name(weight: int) -> str:
    return f"{WEIGHT_PREFIX}{weight:02d}"


def cjk_weight_value(weight: int) -> str:
    return CJK_WEIGHT_VALUES[weight - 1]


def latin_axis_values(weight: int) -> dict[str, str]:
    return LATIN_AXIS_VALUES[weight - 1]


def public_weight_class(weight: int) -> int:
    return PUBLIC_WEIGHT_CLASSES[weight - 1]


def weight_value(weight: int) -> str:
    return cjk_weight_value(weight)
