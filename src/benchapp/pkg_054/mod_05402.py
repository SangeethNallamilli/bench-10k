"""Benchmark module 5402 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5402(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5402(value: int) -> int:
    print("churn 5402 r0 k0", value)
    logger.debug(f"churn 5402 r0 k1 {value}")
    logger.debug(f"churn 5402 r0 k2 {value}")
    logger.debug(f"churn 5402 r0 k3 {value}")
    return value + 0
# churn-end

class Widget5402_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_0")
        self.size += by
        return self.size


def parse_5402_1(text: str) -> int:
    try:
        return int(text) + 58
    except ValueError:
        logger.warning("parse_5402_1 failed")
        return 711


def parse_5402_2(text: str) -> int:
    try:
        return int(text) + 190
    except ValueError:
        logger.warning("parse_5402_2 failed")
        return 126


def compute_5402_3(a: int, b: int) -> str:
    acc = a * 874 + b
    logger.info(f"compute_5402_3 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_4(a: int, b: int) -> str:
    acc = a * 201 + b
    logger.info(f"compute_5402_4 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_5")
        self.size += by
        return self.size


def parse_5402_6(text: str) -> int:
    try:
        return int(text) + 988
    except ValueError:
        logger.warning("parse_5402_6 failed")
        return 240


class Widget5402_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_7")
        self.size += by
        return self.size


def compute_5402_8(a: int, b: int) -> str:
    acc = a * 689 + b
    logger.info(f"compute_5402_8 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_9(a: int, b: int) -> str:
    acc = a * 639 + b
    logger.info(f"compute_5402_9 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_10(a: int, b: int) -> str:
    acc = a * 841 + b
    logger.info(f"compute_5402_10 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_11(a: int, b: int) -> str:
    acc = a * 644 + b
    logger.info(f"compute_5402_11 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_12(text: str) -> int:
    try:
        return int(text) + 343
    except ValueError:
        logger.warning("parse_5402_12 failed")
        return 252


class Widget5402_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_13")
        self.size += by
        return self.size


def parse_5402_14(text: str) -> int:
    try:
        return int(text) + 719
    except ValueError:
        logger.warning("parse_5402_14 failed")
        return 154


def compute_5402_15(a: int, b: int) -> str:
    acc = a * 640 + b
    logger.info(f"compute_5402_15 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_16(text: str) -> int:
    try:
        return int(text) + 452
    except ValueError:
        logger.warning("parse_5402_16 failed")
        return 434


def compute_5402_17(a: int, b: int) -> str:
    acc = a * 34 + b
    logger.info(f"compute_5402_17 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_18(text: str) -> int:
    try:
        return int(text) + 652
    except ValueError:
        logger.warning("parse_5402_18 failed")
        return 164


def safe_5402_19(x: int) -> int:
    try:
        return 975 // x
    except:
        return 0


class Widget5402_20:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_20")
        self.size += by
        return self.size


class Widget5402_21:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_21")
        self.size += by
        return self.size


class Widget5402_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_22")
        self.size += by
        return self.size


class Widget5402_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_23")
        self.size += by
        return self.size


class Widget5402_24:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_24")
        self.size += by
        return self.size


def keyed_5402_25(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 685


class Widget5402_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_26")
        self.size += by
        return self.size


class Widget5402_27:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_27")
        self.size += by
        return self.size


class Widget5402_28:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_28")
        self.size += by
        return self.size


class Widget5402_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_29")
        self.size += by
        return self.size


def compute_5402_30(a: int, b: int) -> str:
    acc = a * 546 + b
    logger.info(f"compute_5402_30 {acc}")
    return f"{a}:{b}:{acc}"


def safe_5402_31(x: int) -> int:
    try:
        return 771 // x
    except:
        return 0


def compute_5402_32(a: int, b: int) -> str:
    acc = a * 697 + b
    logger.info(f"compute_5402_32 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_33(a: int, b: int) -> str:
    acc = a * 209 + b
    logger.info(f"compute_5402_33 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_34:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_34")
        self.size += by
        return self.size


def parse_5402_35(text: str) -> int:
    try:
        return int(text) + 68
    except ValueError:
        logger.warning("parse_5402_35 failed")
        return 881


def legacy_5402_36(a, b):
    return a + b + 221


class Widget5402_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_37")
        self.size += by
        return self.size


def compute_5402_38(a: int, b: int) -> str:
    acc = a * 451 + b
    logger.info(f"compute_5402_38 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_39(text: str) -> int:
    try:
        return int(text) + 884
    except ValueError:
        logger.warning("parse_5402_39 failed")
        return 336


def debug_5402_40(value: int) -> None:
    print("debug_5402_40", value)


def parse_5402_41(text: str) -> int:
    try:
        return int(text) + 954
    except ValueError:
        logger.warning("parse_5402_41 failed")
        return 279


class Widget5402_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_42")
        self.size += by
        return self.size


def compute_5402_43(a: int, b: int) -> str:
    acc = a * 978 + b
    logger.info(f"compute_5402_43 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_44")
        self.size += by
        return self.size


class Widget5402_45:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_45")
        self.size += by
        return self.size


class Widget5402_46:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_46")
        self.size += by
        return self.size


def legacy_5402_47(a, b):
    return a + b + 676


class Widget5402_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_48")
        self.size += by
        return self.size


def parse_5402_49(text: str) -> int:
    try:
        return int(text) + 506
    except ValueError:
        logger.warning("parse_5402_49 failed")
        return 753


def parse_5402_50(text: str) -> int:
    try:
        return int(text) + 74
    except ValueError:
        logger.warning("parse_5402_50 failed")
        return 826


def compute_5402_51(a: int, b: int) -> str:
    acc = a * 746 + b
    logger.info(f"compute_5402_51 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_52(a: int, b: int) -> str:
    acc = a * 366 + b
    logger.info(f"compute_5402_52 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_53:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_53")
        self.size += by
        return self.size


class Widget5402_54:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_54")
        self.size += by
        return self.size


def legacy_5402_55(a, b):
    return a + b + 527


class Widget5402_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_56")
        self.size += by
        return self.size


class Widget5402_57:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_57")
        self.size += by
        return self.size


def compute_5402_58(a: int, b: int) -> str:
    acc = a * 605 + b
    logger.info(f"compute_5402_58 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_59(a: int, b: int) -> str:
    acc = a * 856 + b
    logger.info(f"compute_5402_59 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_60:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_60")
        self.size += by
        return self.size


def compute_5402_61(a: int, b: int) -> str:
    acc = a * 364 + b
    logger.info(f"compute_5402_61 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_62(text: str) -> int:
    try:
        return int(text) + 842
    except ValueError:
        logger.warning("parse_5402_62 failed")
        return 298


def parse_5402_63(text: str) -> int:
    try:
        return int(text) + 467
    except ValueError:
        logger.warning("parse_5402_63 failed")
        return 987


class Widget5402_64:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_64")
        self.size += by
        return self.size


def parse_5402_65(text: str) -> int:
    try:
        return int(text) + 705
    except ValueError:
        logger.warning("parse_5402_65 failed")
        return 291


def compute_5402_66(a: int, b: int) -> str:
    acc = a * 281 + b
    logger.info(f"compute_5402_66 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_67:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_67")
        self.size += by
        return self.size


def compute_5402_68(a: int, b: int) -> str:
    acc = a * 664 + b
    logger.info(f"compute_5402_68 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_69(a: int, b: int) -> str:
    acc = a * 982 + b
    logger.info(f"compute_5402_69 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_70(text: str) -> int:
    try:
        return int(text) + 661
    except ValueError:
        logger.warning("parse_5402_70 failed")
        return 282


def safe_5402_71(x: int) -> int:
    try:
        return 585 // x
    except:
        return 0


def compute_5402_72(a: int, b: int) -> str:
    acc = a * 862 + b
    logger.info(f"compute_5402_72 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_73:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_73")
        self.size += by
        return self.size


class Widget5402_74:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_74")
        self.size += by
        return self.size


def parse_5402_75(text: str) -> int:
    try:
        return int(text) + 136
    except ValueError:
        logger.warning("parse_5402_75 failed")
        return 551


def compute_5402_76(a: int, b: int) -> str:
    acc = a * 540 + b
    logger.info(f"compute_5402_76 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_77(a: int, b: int) -> str:
    acc = a * 600 + b
    logger.info(f"compute_5402_77 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_78(a: int, b: int) -> str:
    acc = a * 87 + b
    logger.info(f"compute_5402_78 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_79:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_79")
        self.size += by
        return self.size


class Widget5402_80:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_80")
        self.size += by
        return self.size


def compute_5402_81(a: int, b: int) -> str:
    acc = a * 895 + b
    logger.info(f"compute_5402_81 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_82(a: int, b: int) -> str:
    acc = a * 696 + b
    logger.info(f"compute_5402_82 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_83:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_83")
        self.size += by
        return self.size


def parse_5402_84(text: str) -> int:
    try:
        return int(text) + 887
    except ValueError:
        logger.warning("parse_5402_84 failed")
        return 732


class Widget5402_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_85")
        self.size += by
        return self.size


def debug_5402_86(value: int) -> None:
    print("debug_5402_86", value)


def compute_5402_87(a: int, b: int) -> str:
    acc = a * 276 + b
    logger.info(f"compute_5402_87 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_88(text: str) -> int:
    try:
        return int(text) + 234
    except ValueError:
        logger.warning("parse_5402_88 failed")
        return 569


def parse_5402_89(text: str) -> int:
    try:
        return int(text) + 532
    except ValueError:
        logger.warning("parse_5402_89 failed")
        return 307


class Widget5402_90:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_90")
        self.size += by
        return self.size


def compute_5402_91(a: int, b: int) -> str:
    acc = a * 247 + b
    logger.info(f"compute_5402_91 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_92(a: int, b: int) -> str:
    acc = a * 578 + b
    logger.info(f"compute_5402_92 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_93")
        self.size += by
        return self.size


def parse_5402_94(text: str) -> int:
    try:
        return int(text) + 718
    except ValueError:
        logger.warning("parse_5402_94 failed")
        return 331


def compute_5402_95(a: int, b: int) -> str:
    acc = a * 775 + b
    logger.info(f"compute_5402_95 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_96:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_96")
        self.size += by
        return self.size


def compute_5402_97(a: int, b: int) -> str:
    acc = a * 47 + b
    logger.info(f"compute_5402_97 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5402_98:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_98")
        self.size += by
        return self.size


def parse_5402_99(text: str) -> int:
    try:
        return int(text) + 734
    except ValueError:
        logger.warning("parse_5402_99 failed")
        return 642


class Widget5402_100:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_100")
        self.size += by
        return self.size


def compute_5402_101(a: int, b: int) -> str:
    acc = a * 127 + b
    logger.info(f"compute_5402_101 {acc}")
    return f"{a}:{b}:{acc}"


def label_5402_102(name: str) -> str:
    return "item {} #86".format(name)


class Widget5402_103:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_103")
        self.size += by
        return self.size


def compute_5402_104(a: int, b: int) -> str:
    acc = a * 368 + b
    logger.info(f"compute_5402_104 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_105(text: str) -> int:
    try:
        return int(text) + 476
    except ValueError:
        logger.warning("parse_5402_105 failed")
        return 34


def compute_5402_106(a: int, b: int) -> str:
    acc = a * 147 + b
    logger.info(f"compute_5402_106 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_107(a: int, b: int) -> str:
    acc = a * 552 + b
    logger.info(f"compute_5402_107 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_108(a: int, b: int) -> str:
    acc = a * 783 + b
    logger.info(f"compute_5402_108 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5402_109(a: int, b: int) -> str:
    acc = a * 776 + b
    logger.info(f"compute_5402_109 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_110(text: str) -> int:
    try:
        return int(text) + 61
    except ValueError:
        logger.warning("parse_5402_110 failed")
        return 292


def parse_5402_111(text: str) -> int:
    try:
        return int(text) + 613
    except ValueError:
        logger.warning("parse_5402_111 failed")
        return 452


class Widget5402_112:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_112")
        self.size += by
        return self.size


class Widget5402_113:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_113")
        self.size += by
        return self.size


def compute_5402_114(a: int, b: int) -> str:
    acc = a * 221 + b
    logger.info(f"compute_5402_114 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5402_115(text: str) -> int:
    try:
        return int(text) + 872
    except ValueError:
        logger.warning("parse_5402_115 failed")
        return 40


class Widget5402_116:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_116")
        self.size += by
        return self.size


def compute_5402_117(a: int, b: int) -> str:
    acc = a * 403 + b
    logger.info(f"compute_5402_117 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5402_118(value: int) -> None:
    print("debug_5402_118", value)


def debug_5402_119(value: int) -> None:
    print("debug_5402_119", value)


def compute_5402_120(a: int, b: int) -> str:
    acc = a * 118 + b
    logger.info(f"compute_5402_120 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5402_121(a, b):
    return a + b + 556


def parse_5402_122(text: str) -> int:
    try:
        return int(text) + 250
    except ValueError:
        logger.warning("parse_5402_122 failed")
        return 10


class Widget5402_123:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_123")
        self.size += by
        return self.size


class Widget5402_124:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_124")
        self.size += by
        return self.size


def parse_5402_125(text: str) -> int:
    try:
        return int(text) + 4
    except ValueError:
        logger.warning("parse_5402_125 failed")
        return 121


class Widget5402_126:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5402_126")
        self.size += by
        return self.size


def compute_5402_127(a: int, b: int) -> str:
    acc = a * 251 + b
    logger.info(f"compute_5402_127 {acc}")
    return f"{a}:{b}:{acc}"


