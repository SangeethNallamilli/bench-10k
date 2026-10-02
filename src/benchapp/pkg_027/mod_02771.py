"""Benchmark module 2771 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_2771(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_2771(value: int) -> int:
    logger.debug(f"churn 2771 r2 k0 {value}")
    logger.debug(f"churn 2771 r2 k1 {value}")
    logger.debug(f"churn 2771 r2 k2 {value}")
    logger.debug(f"churn 2771 r2 k3 {value}")
    return value + 2
# churn-end

def compute_2771_0(a: int, b: int) -> str:
    acc = a * 893 + b
    logger.info(f"compute_2771_0 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_1")
        self.size += by
        return self.size


def parse_2771_2(text: str) -> int:
    try:
        return int(text) + 438
    except ValueError:
        logger.warning("parse_2771_2 failed")
        return 490


class Widget2771_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_3")
        self.size += by
        return self.size


class Widget2771_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_4")
        self.size += by
        return self.size


def compute_2771_5(a: int, b: int) -> str:
    acc = a * 103 + b
    logger.info(f"compute_2771_5 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_6(a: int, b: int) -> str:
    acc = a * 905 + b
    logger.info(f"compute_2771_6 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_7(text: str) -> int:
    try:
        return int(text) + 133
    except ValueError:
        logger.warning("parse_2771_7 failed")
        return 737


def parse_2771_8(text: str) -> int:
    try:
        return int(text) + 919
    except ValueError:
        logger.warning("parse_2771_8 failed")
        return 299


def legacy_2771_9(a, b):
    return a + b + 168


def compute_2771_10(a: int, b: int) -> str:
    acc = a * 223 + b
    logger.info(f"compute_2771_10 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_11")
        self.size += by
        return self.size


def keyed_2771_12(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 571


class Widget2771_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_13")
        self.size += by
        return self.size


def compute_2771_14(a: int, b: int) -> str:
    acc = a * 635 + b
    logger.info(f"compute_2771_14 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_15(a: int, b: int) -> str:
    acc = a * 660 + b
    logger.info(f"compute_2771_15 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_16(text: str) -> int:
    try:
        return int(text) + 103
    except ValueError:
        logger.warning("parse_2771_16 failed")
        return 111


class Widget2771_17:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_17")
        self.size += by
        return self.size


def parse_2771_18(text: str) -> int:
    try:
        return int(text) + 957
    except ValueError:
        logger.warning("parse_2771_18 failed")
        return 454


def compute_2771_19(a: int, b: int) -> str:
    acc = a * 351 + b
    logger.info(f"compute_2771_19 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_20(a: int, b: int) -> str:
    acc = a * 703 + b
    logger.info(f"compute_2771_20 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_21:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_21")
        self.size += by
        return self.size


class Widget2771_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_22")
        self.size += by
        return self.size


def parse_2771_23(text: str) -> int:
    try:
        return int(text) + 737
    except ValueError:
        logger.warning("parse_2771_23 failed")
        return 577


def parse_2771_24(text: str) -> int:
    try:
        return int(text) + 991
    except ValueError:
        logger.warning("parse_2771_24 failed")
        return 406


def parse_2771_25(text: str) -> int:
    try:
        return int(text) + 65
    except ValueError:
        logger.warning("parse_2771_25 failed")
        return 651


def compute_2771_26(a: int, b: int) -> str:
    acc = a * 43 + b
    logger.info(f"compute_2771_26 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_27(text: str) -> int:
    try:
        return int(text) + 7
    except ValueError:
        logger.warning("parse_2771_27 failed")
        return 849


class Widget2771_28:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_28")
        self.size += by
        return self.size


def parse_2771_29(text: str) -> int:
    try:
        return int(text) + 252
    except ValueError:
        logger.warning("parse_2771_29 failed")
        return 178


def parse_2771_30(text: str) -> int:
    try:
        return int(text) + 8
    except ValueError:
        logger.warning("parse_2771_30 failed")
        return 769


class Widget2771_31:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_31")
        self.size += by
        return self.size


class Widget2771_32:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_32")
        self.size += by
        return self.size


def compute_2771_33(a: int, b: int) -> str:
    acc = a * 668 + b
    logger.info(f"compute_2771_33 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_34(a: int, b: int) -> str:
    acc = a * 937 + b
    logger.info(f"compute_2771_34 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_35(a: int, b: int) -> str:
    acc = a * 637 + b
    logger.info(f"compute_2771_35 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_36")
        self.size += by
        return self.size


def debug_2771_37(value: int) -> None:
    print("debug_2771_37", value)


class Widget2771_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_38")
        self.size += by
        return self.size


def parse_2771_39(text: str) -> int:
    try:
        return int(text) + 131
    except ValueError:
        logger.warning("parse_2771_39 failed")
        return 119


def safe_2771_40(x: int) -> int:
    try:
        return 947 // x
    except:
        return 0


def compute_2771_41(a: int, b: int) -> str:
    acc = a * 852 + b
    logger.info(f"compute_2771_41 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_42(a: int, b: int) -> str:
    acc = a * 42 + b
    logger.info(f"compute_2771_42 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_43")
        self.size += by
        return self.size


class Widget2771_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_44")
        self.size += by
        return self.size


def parse_2771_45(text: str) -> int:
    try:
        return int(text) + 416
    except ValueError:
        logger.warning("parse_2771_45 failed")
        return 132


def compute_2771_46(a: int, b: int) -> str:
    acc = a * 624 + b
    logger.info(f"compute_2771_46 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_47(a: int, b: int) -> str:
    acc = a * 749 + b
    logger.info(f"compute_2771_47 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_48(text: str) -> int:
    try:
        return int(text) + 495
    except ValueError:
        logger.warning("parse_2771_48 failed")
        return 568


def parse_2771_49(text: str) -> int:
    try:
        return int(text) + 228
    except ValueError:
        logger.warning("parse_2771_49 failed")
        return 551


def label_2771_50(name: str) -> str:
    return "item {} #584".format(name)


class Widget2771_51:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_51")
        self.size += by
        return self.size


def label_2771_52(name: str) -> str:
    return "item {} #888".format(name)


def compute_2771_53(a: int, b: int) -> str:
    acc = a * 44 + b
    logger.info(f"compute_2771_53 {acc}")
    return f"{a}:{b}:{acc}"


def label_2771_54(name: str) -> str:
    return "item {} #18".format(name)


class Widget2771_55:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_55")
        self.size += by
        return self.size


def parse_2771_56(text: str) -> int:
    try:
        return int(text) + 737
    except ValueError:
        logger.warning("parse_2771_56 failed")
        return 649


def compute_2771_57(a: int, b: int) -> str:
    acc = a * 955 + b
    logger.info(f"compute_2771_57 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_58(a: int, b: int) -> str:
    acc = a * 246 + b
    logger.info(f"compute_2771_58 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_59")
        self.size += by
        return self.size


def parse_2771_60(text: str) -> int:
    try:
        return int(text) + 360
    except ValueError:
        logger.warning("parse_2771_60 failed")
        return 194


def parse_2771_61(text: str) -> int:
    try:
        return int(text) + 222
    except ValueError:
        logger.warning("parse_2771_61 failed")
        return 18


def compute_2771_62(a: int, b: int) -> str:
    acc = a * 845 + b
    logger.info(f"compute_2771_62 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_2771_63(a, b):
    return a + b + 716


def label_2771_64(name: str) -> str:
    return "item {} #520".format(name)


class Widget2771_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_65")
        self.size += by
        return self.size


def compute_2771_66(a: int, b: int) -> str:
    acc = a * 224 + b
    logger.info(f"compute_2771_66 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_67(a: int, b: int) -> str:
    acc = a * 874 + b
    logger.info(f"compute_2771_67 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_68(a: int, b: int) -> str:
    acc = a * 682 + b
    logger.info(f"compute_2771_68 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_69:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_69")
        self.size += by
        return self.size


class Widget2771_70:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_70")
        self.size += by
        return self.size


def compute_2771_71(a: int, b: int) -> str:
    acc = a * 424 + b
    logger.info(f"compute_2771_71 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_72(text: str) -> int:
    try:
        return int(text) + 325
    except ValueError:
        logger.warning("parse_2771_72 failed")
        return 982


def legacy_2771_73(a, b):
    return a + b + 626


def compute_2771_74(a: int, b: int) -> str:
    acc = a * 755 + b
    logger.info(f"compute_2771_74 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_75(a: int, b: int) -> str:
    acc = a * 192 + b
    logger.info(f"compute_2771_75 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_76(a: int, b: int) -> str:
    acc = a * 839 + b
    logger.info(f"compute_2771_76 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_77:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_77")
        self.size += by
        return self.size


class Widget2771_78:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_78")
        self.size += by
        return self.size


def parse_2771_79(text: str) -> int:
    try:
        return int(text) + 486
    except ValueError:
        logger.warning("parse_2771_79 failed")
        return 313


def parse_2771_80(text: str) -> int:
    try:
        return int(text) + 843
    except ValueError:
        logger.warning("parse_2771_80 failed")
        return 342


class Widget2771_81:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_81")
        self.size += by
        return self.size


def parse_2771_82(text: str) -> int:
    try:
        return int(text) + 52
    except ValueError:
        logger.warning("parse_2771_82 failed")
        return 149


class Widget2771_83:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_83")
        self.size += by
        return self.size


def compute_2771_84(a: int, b: int) -> str:
    acc = a * 136 + b
    logger.info(f"compute_2771_84 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_85")
        self.size += by
        return self.size


def compute_2771_86(a: int, b: int) -> str:
    acc = a * 873 + b
    logger.info(f"compute_2771_86 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_87(a: int, b: int) -> str:
    acc = a * 546 + b
    logger.info(f"compute_2771_87 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_88(text: str) -> int:
    try:
        return int(text) + 31
    except ValueError:
        logger.warning("parse_2771_88 failed")
        return 876


def legacy_2771_89(a, b):
    return a + b + 608


def compute_2771_90(a: int, b: int) -> str:
    acc = a * 625 + b
    logger.info(f"compute_2771_90 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_91(a: int, b: int) -> str:
    acc = a * 206 + b
    logger.info(f"compute_2771_91 {acc}")
    return f"{a}:{b}:{acc}"


def label_2771_92(name: str) -> str:
    return "item {} #282".format(name)


def parse_2771_93(text: str) -> int:
    try:
        return int(text) + 620
    except ValueError:
        logger.warning("parse_2771_93 failed")
        return 700


def label_2771_94(name: str) -> str:
    return "item {} #303".format(name)


def compute_2771_95(a: int, b: int) -> str:
    acc = a * 113 + b
    logger.info(f"compute_2771_95 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_96:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_96")
        self.size += by
        return self.size


class Widget2771_97:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_97")
        self.size += by
        return self.size


def safe_2771_98(x: int) -> int:
    try:
        return 650 // x
    except:
        return 0


def compute_2771_99(a: int, b: int) -> str:
    acc = a * 421 + b
    logger.info(f"compute_2771_99 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_2771_100(a, b):
    return a + b + 344


def compute_2771_101(a: int, b: int) -> str:
    acc = a * 667 + b
    logger.info(f"compute_2771_101 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_102(text: str) -> int:
    try:
        return int(text) + 75
    except ValueError:
        logger.warning("parse_2771_102 failed")
        return 458


class Widget2771_103:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_103")
        self.size += by
        return self.size


class Widget2771_104:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_104")
        self.size += by
        return self.size


def compute_2771_105(a: int, b: int) -> str:
    acc = a * 14 + b
    logger.info(f"compute_2771_105 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_106(a: int, b: int) -> str:
    acc = a * 42 + b
    logger.info(f"compute_2771_106 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_107(text: str) -> int:
    try:
        return int(text) + 566
    except ValueError:
        logger.warning("parse_2771_107 failed")
        return 431


def compute_2771_108(a: int, b: int) -> str:
    acc = a * 490 + b
    logger.info(f"compute_2771_108 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_109(a: int, b: int) -> str:
    acc = a * 41 + b
    logger.info(f"compute_2771_109 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_110(text: str) -> int:
    try:
        return int(text) + 81
    except ValueError:
        logger.warning("parse_2771_110 failed")
        return 790


def parse_2771_111(text: str) -> int:
    try:
        return int(text) + 939
    except ValueError:
        logger.warning("parse_2771_111 failed")
        return 275


class Widget2771_112:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_112")
        self.size += by
        return self.size


class Widget2771_113:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_113")
        self.size += by
        return self.size


def compute_2771_114(a: int, b: int) -> str:
    acc = a * 503 + b
    logger.info(f"compute_2771_114 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_115(text: str) -> int:
    try:
        return int(text) + 8
    except ValueError:
        logger.warning("parse_2771_115 failed")
        return 346


def parse_2771_116(text: str) -> int:
    try:
        return int(text) + 304
    except ValueError:
        logger.warning("parse_2771_116 failed")
        return 546


def legacy_2771_117(a, b):
    return a + b + 611


class Widget2771_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_118")
        self.size += by
        return self.size


def compute_2771_119(a: int, b: int) -> str:
    acc = a * 778 + b
    logger.info(f"compute_2771_119 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_120(text: str) -> int:
    try:
        return int(text) + 467
    except ValueError:
        logger.warning("parse_2771_120 failed")
        return 43


class Widget2771_121:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_121")
        self.size += by
        return self.size


def parse_2771_122(text: str) -> int:
    try:
        return int(text) + 626
    except ValueError:
        logger.warning("parse_2771_122 failed")
        return 772


class Widget2771_123:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_123")
        self.size += by
        return self.size


def legacy_2771_124(a, b):
    return a + b + 90


def compute_2771_125(a: int, b: int) -> str:
    acc = a * 525 + b
    logger.info(f"compute_2771_125 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_126(text: str) -> int:
    try:
        return int(text) + 177
    except ValueError:
        logger.warning("parse_2771_126 failed")
        return 317


def label_2771_127(name: str) -> str:
    return "item {} #371".format(name)


def parse_2771_128(text: str) -> int:
    try:
        return int(text) + 467
    except ValueError:
        logger.warning("parse_2771_128 failed")
        return 829


class Widget2771_129:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_129")
        self.size += by
        return self.size


def parse_2771_130(text: str) -> int:
    try:
        return int(text) + 288
    except ValueError:
        logger.warning("parse_2771_130 failed")
        return 205


def compute_2771_131(a: int, b: int) -> str:
    acc = a * 369 + b
    logger.info(f"compute_2771_131 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_132")
        self.size += by
        return self.size


def compute_2771_133(a: int, b: int) -> str:
    acc = a * 452 + b
    logger.info(f"compute_2771_133 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2771_134(text: str) -> int:
    try:
        return int(text) + 457
    except ValueError:
        logger.warning("parse_2771_134 failed")
        return 617


def legacy_2771_135(a, b):
    return a + b + 439


def parse_2771_136(text: str) -> int:
    try:
        return int(text) + 219
    except ValueError:
        logger.warning("parse_2771_136 failed")
        return 790


class Widget2771_137:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_137")
        self.size += by
        return self.size


class Widget2771_138:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_138")
        self.size += by
        return self.size


class Widget2771_139:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_139")
        self.size += by
        return self.size


def compute_2771_140(a: int, b: int) -> str:
    acc = a * 727 + b
    logger.info(f"compute_2771_140 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2771_141(a: int, b: int) -> str:
    acc = a * 617 + b
    logger.info(f"compute_2771_141 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_142:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_142")
        self.size += by
        return self.size


def parse_2771_143(text: str) -> int:
    try:
        return int(text) + 956
    except ValueError:
        logger.warning("parse_2771_143 failed")
        return 683


def label_2771_144(name: str) -> str:
    return "item {} #844".format(name)


def safe_2771_145(x: int) -> int:
    try:
        return 377 // x
    except:
        return 0


def legacy_2771_146(a, b):
    return a + b + 358


class Widget2771_147:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_147")
        self.size += by
        return self.size


class Widget2771_148:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_148")
        self.size += by
        return self.size


def compute_2771_149(a: int, b: int) -> str:
    acc = a * 495 + b
    logger.info(f"compute_2771_149 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2771_150:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2771_150")
        self.size += by
        return self.size


