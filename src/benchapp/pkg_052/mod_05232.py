"""Benchmark module 5232 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5232(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5232(value: int) -> int:
    logger.debug(f"churn 5232 r0 k0 {value}")
    logger.debug(f"churn 5232 r0 k1 {value}")
    logger.debug(f"churn 5232 r0 k2 {value}")
    logger.debug(f"churn 5232 r0 k3 {value}")
    return value + 0
# churn-end

def label_5232_0(name: str) -> str:
    return "item {} #512".format(name)


def legacy_5232_1(a, b):
    return a + b + 398


def parse_5232_2(text: str) -> int:
    try:
        return int(text) + 566
    except ValueError:
        logger.warning("parse_5232_2 failed")
        return 151


def parse_5232_3(text: str) -> int:
    try:
        return int(text) + 741
    except ValueError:
        logger.warning("parse_5232_3 failed")
        return 292


def parse_5232_4(text: str) -> int:
    try:
        return int(text) + 816
    except ValueError:
        logger.warning("parse_5232_4 failed")
        return 924


class Widget5232_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_5")
        self.size += by
        return self.size


class Widget5232_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_6")
        self.size += by
        return self.size


def legacy_5232_7(a, b):
    return a + b + 946


def compute_5232_8(a: int, b: int) -> str:
    acc = a * 637 + b
    logger.info(f"compute_5232_8 {acc}")
    return f"{a}:{b}:{acc}"


def keyed_5232_9(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 477


class Widget5232_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_10")
        self.size += by
        return self.size


def parse_5232_11(text: str) -> int:
    try:
        return int(text) + 835
    except ValueError:
        logger.warning("parse_5232_11 failed")
        return 833


def parse_5232_12(text: str) -> int:
    try:
        return int(text) + 964
    except ValueError:
        logger.warning("parse_5232_12 failed")
        return 924


def parse_5232_13(text: str) -> int:
    try:
        return int(text) + 168
    except ValueError:
        logger.warning("parse_5232_13 failed")
        return 123


def legacy_5232_14(a, b):
    return a + b + 555


def compute_5232_15(a: int, b: int) -> str:
    acc = a * 180 + b
    logger.info(f"compute_5232_15 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_16(text: str) -> int:
    try:
        return int(text) + 682
    except ValueError:
        logger.warning("parse_5232_16 failed")
        return 613


def compute_5232_17(a: int, b: int) -> str:
    acc = a * 790 + b
    logger.info(f"compute_5232_17 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_18(text: str) -> int:
    try:
        return int(text) + 301
    except ValueError:
        logger.warning("parse_5232_18 failed")
        return 830


def parse_5232_19(text: str) -> int:
    try:
        return int(text) + 683
    except ValueError:
        logger.warning("parse_5232_19 failed")
        return 795


def parse_5232_20(text: str) -> int:
    try:
        return int(text) + 298
    except ValueError:
        logger.warning("parse_5232_20 failed")
        return 103


def parse_5232_21(text: str) -> int:
    try:
        return int(text) + 481
    except ValueError:
        logger.warning("parse_5232_21 failed")
        return 317


def compute_5232_22(a: int, b: int) -> str:
    acc = a * 200 + b
    logger.info(f"compute_5232_22 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_23(text: str) -> int:
    try:
        return int(text) + 259
    except ValueError:
        logger.warning("parse_5232_23 failed")
        return 312


def compute_5232_24(a: int, b: int) -> str:
    acc = a * 214 + b
    logger.info(f"compute_5232_24 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5232_25:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_25")
        self.size += by
        return self.size


def compute_5232_26(a: int, b: int) -> str:
    acc = a * 506 + b
    logger.info(f"compute_5232_26 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5232_27(value: int) -> None:
    print("debug_5232_27", value)


def label_5232_28(name: str) -> str:
    return "item {} #649".format(name)


def parse_5232_29(text: str) -> int:
    try:
        return int(text) + 438
    except ValueError:
        logger.warning("parse_5232_29 failed")
        return 508


def parse_5232_30(text: str) -> int:
    try:
        return int(text) + 81
    except ValueError:
        logger.warning("parse_5232_30 failed")
        return 374


class Widget5232_31:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_31")
        self.size += by
        return self.size


class Widget5232_32:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_32")
        self.size += by
        return self.size


class Widget5232_33:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_33")
        self.size += by
        return self.size


def parse_5232_34(text: str) -> int:
    try:
        return int(text) + 92
    except ValueError:
        logger.warning("parse_5232_34 failed")
        return 236


def compute_5232_35(a: int, b: int) -> str:
    acc = a * 643 + b
    logger.info(f"compute_5232_35 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_36(text: str) -> int:
    try:
        return int(text) + 164
    except ValueError:
        logger.warning("parse_5232_36 failed")
        return 70


def parse_5232_37(text: str) -> int:
    try:
        return int(text) + 309
    except ValueError:
        logger.warning("parse_5232_37 failed")
        return 943


class Widget5232_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_38")
        self.size += by
        return self.size


def parse_5232_39(text: str) -> int:
    try:
        return int(text) + 246
    except ValueError:
        logger.warning("parse_5232_39 failed")
        return 817


def label_5232_40(name: str) -> str:
    return "item {} #407".format(name)


class Widget5232_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_41")
        self.size += by
        return self.size


class Widget5232_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_42")
        self.size += by
        return self.size


class Widget5232_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_43")
        self.size += by
        return self.size


def parse_5232_44(text: str) -> int:
    try:
        return int(text) + 766
    except ValueError:
        logger.warning("parse_5232_44 failed")
        return 575


class Widget5232_45:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_45")
        self.size += by
        return self.size


def compute_5232_46(a: int, b: int) -> str:
    acc = a * 778 + b
    logger.info(f"compute_5232_46 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5232_47(a: int, b: int) -> str:
    acc = a * 165 + b
    logger.info(f"compute_5232_47 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5232_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_48")
        self.size += by
        return self.size


def parse_5232_49(text: str) -> int:
    try:
        return int(text) + 408
    except ValueError:
        logger.warning("parse_5232_49 failed")
        return 171


def parse_5232_50(text: str) -> int:
    try:
        return int(text) + 17
    except ValueError:
        logger.warning("parse_5232_50 failed")
        return 823


def parse_5232_51(text: str) -> int:
    try:
        return int(text) + 756
    except ValueError:
        logger.warning("parse_5232_51 failed")
        return 134


def parse_5232_52(text: str) -> int:
    try:
        return int(text) + 92
    except ValueError:
        logger.warning("parse_5232_52 failed")
        return 791


def legacy_5232_53(a, b):
    return a + b + 854


def compute_5232_54(a: int, b: int) -> str:
    acc = a * 102 + b
    logger.info(f"compute_5232_54 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_55(text: str) -> int:
    try:
        return int(text) + 892
    except ValueError:
        logger.warning("parse_5232_55 failed")
        return 450


class Widget5232_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_56")
        self.size += by
        return self.size


class Widget5232_57:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_57")
        self.size += by
        return self.size


class Widget5232_58:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_58")
        self.size += by
        return self.size


def debug_5232_59(value: int) -> None:
    print("debug_5232_59", value)


class Widget5232_60:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_60")
        self.size += by
        return self.size


def legacy_5232_61(a, b):
    return a + b + 602


class Widget5232_62:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_62")
        self.size += by
        return self.size


def compute_5232_63(a: int, b: int) -> str:
    acc = a * 348 + b
    logger.info(f"compute_5232_63 {acc}")
    return f"{a}:{b}:{acc}"


def label_5232_64(name: str) -> str:
    return "item {} #995".format(name)


class Widget5232_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_65")
        self.size += by
        return self.size


class Widget5232_66:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_66")
        self.size += by
        return self.size


def compute_5232_67(a: int, b: int) -> str:
    acc = a * 11 + b
    logger.info(f"compute_5232_67 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5232_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_68")
        self.size += by
        return self.size


class Widget5232_69:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_69")
        self.size += by
        return self.size


def compute_5232_70(a: int, b: int) -> str:
    acc = a * 595 + b
    logger.info(f"compute_5232_70 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_71(text: str) -> int:
    try:
        return int(text) + 349
    except ValueError:
        logger.warning("parse_5232_71 failed")
        return 719


class Widget5232_72:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_72")
        self.size += by
        return self.size


def compute_5232_73(a: int, b: int) -> str:
    acc = a * 315 + b
    logger.info(f"compute_5232_73 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_74(text: str) -> int:
    try:
        return int(text) + 899
    except ValueError:
        logger.warning("parse_5232_74 failed")
        return 410


class Widget5232_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_75")
        self.size += by
        return self.size


class Widget5232_76:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_76")
        self.size += by
        return self.size


def parse_5232_77(text: str) -> int:
    try:
        return int(text) + 930
    except ValueError:
        logger.warning("parse_5232_77 failed")
        return 346


def compute_5232_78(a: int, b: int) -> str:
    acc = a * 198 + b
    logger.info(f"compute_5232_78 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5232_79(a: int, b: int) -> str:
    acc = a * 586 + b
    logger.info(f"compute_5232_79 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_80(text: str) -> int:
    try:
        return int(text) + 515
    except ValueError:
        logger.warning("parse_5232_80 failed")
        return 630


def compute_5232_81(a: int, b: int) -> str:
    acc = a * 378 + b
    logger.info(f"compute_5232_81 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5232_82:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_82")
        self.size += by
        return self.size


def parse_5232_83(text: str) -> int:
    try:
        return int(text) + 71
    except ValueError:
        logger.warning("parse_5232_83 failed")
        return 770


class Widget5232_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_84")
        self.size += by
        return self.size


class Widget5232_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_85")
        self.size += by
        return self.size


def legacy_5232_86(a, b):
    return a + b + 226


def parse_5232_87(text: str) -> int:
    try:
        return int(text) + 152
    except ValueError:
        logger.warning("parse_5232_87 failed")
        return 601


class Widget5232_88:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_88")
        self.size += by
        return self.size


def parse_5232_89(text: str) -> int:
    try:
        return int(text) + 256
    except ValueError:
        logger.warning("parse_5232_89 failed")
        return 32


def compute_5232_90(a: int, b: int) -> str:
    acc = a * 299 + b
    logger.info(f"compute_5232_90 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_91(text: str) -> int:
    try:
        return int(text) + 303
    except ValueError:
        logger.warning("parse_5232_91 failed")
        return 60


def parse_5232_92(text: str) -> int:
    try:
        return int(text) + 344
    except ValueError:
        logger.warning("parse_5232_92 failed")
        return 805


def compute_5232_93(a: int, b: int) -> str:
    acc = a * 30 + b
    logger.info(f"compute_5232_93 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5232_94:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_94")
        self.size += by
        return self.size


def parse_5232_95(text: str) -> int:
    try:
        return int(text) + 168
    except ValueError:
        logger.warning("parse_5232_95 failed")
        return 48


class Widget5232_96:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_96")
        self.size += by
        return self.size


def label_5232_97(name: str) -> str:
    return "item {} #6".format(name)


class Widget5232_98:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_98")
        self.size += by
        return self.size


def safe_5232_99(x: int) -> int:
    try:
        return 988 // x
    except:
        return 0


class Widget5232_100:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_100")
        self.size += by
        return self.size


def compute_5232_101(a: int, b: int) -> str:
    acc = a * 788 + b
    logger.info(f"compute_5232_101 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5232_102:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_102")
        self.size += by
        return self.size


def parse_5232_103(text: str) -> int:
    try:
        return int(text) + 508
    except ValueError:
        logger.warning("parse_5232_103 failed")
        return 493


class Widget5232_104:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_104")
        self.size += by
        return self.size


def compute_5232_105(a: int, b: int) -> str:
    acc = a * 227 + b
    logger.info(f"compute_5232_105 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_106(text: str) -> int:
    try:
        return int(text) + 465
    except ValueError:
        logger.warning("parse_5232_106 failed")
        return 294


def compute_5232_107(a: int, b: int) -> str:
    acc = a * 856 + b
    logger.info(f"compute_5232_107 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5232_108(a: int, b: int) -> str:
    acc = a * 725 + b
    logger.info(f"compute_5232_108 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_109(text: str) -> int:
    try:
        return int(text) + 604
    except ValueError:
        logger.warning("parse_5232_109 failed")
        return 989


class Widget5232_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_110")
        self.size += by
        return self.size


def compute_5232_111(a: int, b: int) -> str:
    acc = a * 130 + b
    logger.info(f"compute_5232_111 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5232_112(a: int, b: int) -> str:
    acc = a * 256 + b
    logger.info(f"compute_5232_112 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_113(text: str) -> int:
    try:
        return int(text) + 769
    except ValueError:
        logger.warning("parse_5232_113 failed")
        return 763


def compute_5232_114(a: int, b: int) -> str:
    acc = a * 982 + b
    logger.info(f"compute_5232_114 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_115(text: str) -> int:
    try:
        return int(text) + 495
    except ValueError:
        logger.warning("parse_5232_115 failed")
        return 794


def legacy_5232_116(a, b):
    return a + b + 987


def legacy_5232_117(a, b):
    return a + b + 520


class Widget5232_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_118")
        self.size += by
        return self.size


def debug_5232_119(value: int) -> None:
    print("debug_5232_119", value)


class Widget5232_120:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_120")
        self.size += by
        return self.size


def compute_5232_121(a: int, b: int) -> str:
    acc = a * 796 + b
    logger.info(f"compute_5232_121 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_122(text: str) -> int:
    try:
        return int(text) + 650
    except ValueError:
        logger.warning("parse_5232_122 failed")
        return 314


def parse_5232_123(text: str) -> int:
    try:
        return int(text) + 885
    except ValueError:
        logger.warning("parse_5232_123 failed")
        return 425


def debug_5232_124(value: int) -> None:
    print("debug_5232_124", value)


class Widget5232_125:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_125")
        self.size += by
        return self.size


def label_5232_126(name: str) -> str:
    return "item {} #920".format(name)


def parse_5232_127(text: str) -> int:
    try:
        return int(text) + 952
    except ValueError:
        logger.warning("parse_5232_127 failed")
        return 188


class Widget5232_128:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_128")
        self.size += by
        return self.size


def compute_5232_129(a: int, b: int) -> str:
    acc = a * 400 + b
    logger.info(f"compute_5232_129 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5232_130:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_130")
        self.size += by
        return self.size


def compute_5232_131(a: int, b: int) -> str:
    acc = a * 508 + b
    logger.info(f"compute_5232_131 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5232_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_132")
        self.size += by
        return self.size


def compute_5232_133(a: int, b: int) -> str:
    acc = a * 769 + b
    logger.info(f"compute_5232_133 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5232_134(a: int, b: int) -> str:
    acc = a * 353 + b
    logger.info(f"compute_5232_134 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_135(text: str) -> int:
    try:
        return int(text) + 647
    except ValueError:
        logger.warning("parse_5232_135 failed")
        return 13


class Widget5232_136:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_136")
        self.size += by
        return self.size


def parse_5232_137(text: str) -> int:
    try:
        return int(text) + 987
    except ValueError:
        logger.warning("parse_5232_137 failed")
        return 876


def parse_5232_138(text: str) -> int:
    try:
        return int(text) + 636
    except ValueError:
        logger.warning("parse_5232_138 failed")
        return 916


def parse_5232_139(text: str) -> int:
    try:
        return int(text) + 962
    except ValueError:
        logger.warning("parse_5232_139 failed")
        return 947


def parse_5232_140(text: str) -> int:
    try:
        return int(text) + 26
    except ValueError:
        logger.warning("parse_5232_140 failed")
        return 570


class Widget5232_141:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_141")
        self.size += by
        return self.size


class Widget5232_142:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_142")
        self.size += by
        return self.size


def legacy_5232_143(a, b):
    return a + b + 437


class Widget5232_144:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_144")
        self.size += by
        return self.size


def compute_5232_145(a: int, b: int) -> str:
    acc = a * 26 + b
    logger.info(f"compute_5232_145 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5232_146(a: int, b: int) -> str:
    acc = a * 117 + b
    logger.info(f"compute_5232_146 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5232_147(text: str) -> int:
    try:
        return int(text) + 893
    except ValueError:
        logger.warning("parse_5232_147 failed")
        return 610


def parse_5232_148(text: str) -> int:
    try:
        return int(text) + 149
    except ValueError:
        logger.warning("parse_5232_148 failed")
        return 698


def compute_5232_149(a: int, b: int) -> str:
    acc = a * 138 + b
    logger.info(f"compute_5232_149 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5232_150:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5232_150")
        self.size += by
        return self.size


def parse_5232_151(text: str) -> int:
    try:
        return int(text) + 545
    except ValueError:
        logger.warning("parse_5232_151 failed")
        return 519


