"""Benchmark module 5730 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5730(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5730(value: int) -> int:
    logger.debug(f"churn 5730 r1 k0 {value}")
    logger.debug(f"churn 5730 r1 k1 {value}")
    logger.debug(f"churn 5730 r1 k2 {value}")
    logger.debug(f"churn 5730 r1 k3 {value}")
    return value + 1
# churn-end

class Widget5730_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_0")
        self.size += by
        return self.size


def parse_5730_1(text: str) -> int:
    try:
        return int(text) + 496
    except ValueError:
        logger.warning("parse_5730_1 failed")
        return 862


class Widget5730_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_2")
        self.size += by
        return self.size


class Widget5730_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_3")
        self.size += by
        return self.size


def parse_5730_4(text: str) -> int:
    try:
        return int(text) + 190
    except ValueError:
        logger.warning("parse_5730_4 failed")
        return 551


def safe_5730_5(x: int) -> int:
    try:
        return 277 // x
    except:
        return 0


class Widget5730_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_6")
        self.size += by
        return self.size


class Widget5730_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_7")
        self.size += by
        return self.size


class Widget5730_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_8")
        self.size += by
        return self.size


def parse_5730_9(text: str) -> int:
    try:
        return int(text) + 873
    except ValueError:
        logger.warning("parse_5730_9 failed")
        return 314


def debug_5730_10(value: int) -> None:
    print("debug_5730_10", value)


def parse_5730_11(text: str) -> int:
    try:
        return int(text) + 270
    except ValueError:
        logger.warning("parse_5730_11 failed")
        return 454


class Widget5730_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_12")
        self.size += by
        return self.size


class Widget5730_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_13")
        self.size += by
        return self.size


class Widget5730_14:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_14")
        self.size += by
        return self.size


def parse_5730_15(text: str) -> int:
    try:
        return int(text) + 2
    except ValueError:
        logger.warning("parse_5730_15 failed")
        return 637


class Widget5730_16:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_16")
        self.size += by
        return self.size


def parse_5730_17(text: str) -> int:
    try:
        return int(text) + 308
    except ValueError:
        logger.warning("parse_5730_17 failed")
        return 304


def compute_5730_18(a: int, b: int) -> str:
    acc = a * 119 + b
    logger.info(f"compute_5730_18 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_19:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_19")
        self.size += by
        return self.size


def parse_5730_20(text: str) -> int:
    try:
        return int(text) + 21
    except ValueError:
        logger.warning("parse_5730_20 failed")
        return 878


def label_5730_21(name: str) -> str:
    return "item {} #912".format(name)


class Widget5730_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_22")
        self.size += by
        return self.size


def legacy_5730_23(a, b):
    return a + b + 137


def parse_5730_24(text: str) -> int:
    try:
        return int(text) + 787
    except ValueError:
        logger.warning("parse_5730_24 failed")
        return 317


def compute_5730_25(a: int, b: int) -> str:
    acc = a * 561 + b
    logger.info(f"compute_5730_25 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5730_26(value: int) -> None:
    print("debug_5730_26", value)


def compute_5730_27(a: int, b: int) -> str:
    acc = a * 946 + b
    logger.info(f"compute_5730_27 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_28(a: int, b: int) -> str:
    acc = a * 982 + b
    logger.info(f"compute_5730_28 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5730_29(text: str) -> int:
    try:
        return int(text) + 471
    except ValueError:
        logger.warning("parse_5730_29 failed")
        return 764


def compute_5730_30(a: int, b: int) -> str:
    acc = a * 930 + b
    logger.info(f"compute_5730_30 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_31(a: int, b: int) -> str:
    acc = a * 761 + b
    logger.info(f"compute_5730_31 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_32:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_32")
        self.size += by
        return self.size


def label_5730_33(name: str) -> str:
    return "item {} #615".format(name)


def parse_5730_34(text: str) -> int:
    try:
        return int(text) + 909
    except ValueError:
        logger.warning("parse_5730_34 failed")
        return 53


def parse_5730_35(text: str) -> int:
    try:
        return int(text) + 503
    except ValueError:
        logger.warning("parse_5730_35 failed")
        return 388


class Widget5730_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_36")
        self.size += by
        return self.size


class Widget5730_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_37")
        self.size += by
        return self.size


def compute_5730_38(a: int, b: int) -> str:
    acc = a * 734 + b
    logger.info(f"compute_5730_38 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_39(a: int, b: int) -> str:
    acc = a * 76 + b
    logger.info(f"compute_5730_39 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_40(a: int, b: int) -> str:
    acc = a * 489 + b
    logger.info(f"compute_5730_40 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_41(a: int, b: int) -> str:
    acc = a * 616 + b
    logger.info(f"compute_5730_41 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_42(a: int, b: int) -> str:
    acc = a * 204 + b
    logger.info(f"compute_5730_42 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5730_43(text: str) -> int:
    try:
        return int(text) + 421
    except ValueError:
        logger.warning("parse_5730_43 failed")
        return 786


def compute_5730_44(a: int, b: int) -> str:
    acc = a * 410 + b
    logger.info(f"compute_5730_44 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_45:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_45")
        self.size += by
        return self.size


def label_5730_46(name: str) -> str:
    return "item {} #989".format(name)


def label_5730_47(name: str) -> str:
    return "item {} #456".format(name)


class Widget5730_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_48")
        self.size += by
        return self.size


def parse_5730_49(text: str) -> int:
    try:
        return int(text) + 798
    except ValueError:
        logger.warning("parse_5730_49 failed")
        return 869


def label_5730_50(name: str) -> str:
    return "item {} #542".format(name)


class Widget5730_51:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_51")
        self.size += by
        return self.size


class Widget5730_52:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_52")
        self.size += by
        return self.size


def parse_5730_53(text: str) -> int:
    try:
        return int(text) + 542
    except ValueError:
        logger.warning("parse_5730_53 failed")
        return 255


class Widget5730_54:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_54")
        self.size += by
        return self.size


class Widget5730_55:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_55")
        self.size += by
        return self.size


class Widget5730_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_56")
        self.size += by
        return self.size


def parse_5730_57(text: str) -> int:
    try:
        return int(text) + 478
    except ValueError:
        logger.warning("parse_5730_57 failed")
        return 621


class Widget5730_58:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_58")
        self.size += by
        return self.size


def compute_5730_59(a: int, b: int) -> str:
    acc = a * 952 + b
    logger.info(f"compute_5730_59 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5730_60(text: str) -> int:
    try:
        return int(text) + 272
    except ValueError:
        logger.warning("parse_5730_60 failed")
        return 505


def parse_5730_61(text: str) -> int:
    try:
        return int(text) + 933
    except ValueError:
        logger.warning("parse_5730_61 failed")
        return 322


def compute_5730_62(a: int, b: int) -> str:
    acc = a * 812 + b
    logger.info(f"compute_5730_62 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_63(a: int, b: int) -> str:
    acc = a * 202 + b
    logger.info(f"compute_5730_63 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_64:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_64")
        self.size += by
        return self.size


class Widget5730_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_65")
        self.size += by
        return self.size


class Widget5730_66:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_66")
        self.size += by
        return self.size


def compute_5730_67(a: int, b: int) -> str:
    acc = a * 857 + b
    logger.info(f"compute_5730_67 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5730_68(text: str) -> int:
    try:
        return int(text) + 918
    except ValueError:
        logger.warning("parse_5730_68 failed")
        return 720


def compute_5730_69(a: int, b: int) -> str:
    acc = a * 649 + b
    logger.info(f"compute_5730_69 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5730_70(value: int) -> None:
    print("debug_5730_70", value)


def compute_5730_71(a: int, b: int) -> str:
    acc = a * 401 + b
    logger.info(f"compute_5730_71 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_72(a: int, b: int) -> str:
    acc = a * 3 + b
    logger.info(f"compute_5730_72 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5730_73(text: str) -> int:
    try:
        return int(text) + 810
    except ValueError:
        logger.warning("parse_5730_73 failed")
        return 778


def legacy_5730_74(a, b):
    return a + b + 673


def compute_5730_75(a: int, b: int) -> str:
    acc = a * 918 + b
    logger.info(f"compute_5730_75 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_76(a: int, b: int) -> str:
    acc = a * 712 + b
    logger.info(f"compute_5730_76 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5730_77(text: str) -> int:
    try:
        return int(text) + 81
    except ValueError:
        logger.warning("parse_5730_77 failed")
        return 65


class Widget5730_78:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_78")
        self.size += by
        return self.size


def compute_5730_79(a: int, b: int) -> str:
    acc = a * 527 + b
    logger.info(f"compute_5730_79 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5730_80(a, b):
    return a + b + 831


def compute_5730_81(a: int, b: int) -> str:
    acc = a * 424 + b
    logger.info(f"compute_5730_81 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_82(a: int, b: int) -> str:
    acc = a * 123 + b
    logger.info(f"compute_5730_82 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_83:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_83")
        self.size += by
        return self.size


class Widget5730_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_84")
        self.size += by
        return self.size


class Widget5730_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_85")
        self.size += by
        return self.size


def parse_5730_86(text: str) -> int:
    try:
        return int(text) + 210
    except ValueError:
        logger.warning("parse_5730_86 failed")
        return 661


def legacy_5730_87(a, b):
    return a + b + 194


def compute_5730_88(a: int, b: int) -> str:
    acc = a * 824 + b
    logger.info(f"compute_5730_88 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_89:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_89")
        self.size += by
        return self.size


class Widget5730_90:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_90")
        self.size += by
        return self.size


class Widget5730_91:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_91")
        self.size += by
        return self.size


def parse_5730_92(text: str) -> int:
    try:
        return int(text) + 887
    except ValueError:
        logger.warning("parse_5730_92 failed")
        return 109


class Widget5730_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_93")
        self.size += by
        return self.size


def parse_5730_94(text: str) -> int:
    try:
        return int(text) + 207
    except ValueError:
        logger.warning("parse_5730_94 failed")
        return 670


def parse_5730_95(text: str) -> int:
    try:
        return int(text) + 82
    except ValueError:
        logger.warning("parse_5730_95 failed")
        return 639


def debug_5730_96(value: int) -> None:
    print("debug_5730_96", value)


class Widget5730_97:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_97")
        self.size += by
        return self.size


class Widget5730_98:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_98")
        self.size += by
        return self.size


def compute_5730_99(a: int, b: int) -> str:
    acc = a * 430 + b
    logger.info(f"compute_5730_99 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5730_100(text: str) -> int:
    try:
        return int(text) + 839
    except ValueError:
        logger.warning("parse_5730_100 failed")
        return 87


def legacy_5730_101(a, b):
    return a + b + 739


class Widget5730_102:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_102")
        self.size += by
        return self.size


class Widget5730_103:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_103")
        self.size += by
        return self.size


def compute_5730_104(a: int, b: int) -> str:
    acc = a * 289 + b
    logger.info(f"compute_5730_104 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_105:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_105")
        self.size += by
        return self.size


class Widget5730_106:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_106")
        self.size += by
        return self.size


class Widget5730_107:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_107")
        self.size += by
        return self.size


def safe_5730_108(x: int) -> int:
    try:
        return 830 // x
    except:
        return 0


def parse_5730_109(text: str) -> int:
    try:
        return int(text) + 210
    except ValueError:
        logger.warning("parse_5730_109 failed")
        return 292


class Widget5730_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_110")
        self.size += by
        return self.size


def compute_5730_111(a: int, b: int) -> str:
    acc = a * 787 + b
    logger.info(f"compute_5730_111 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_112(a: int, b: int) -> str:
    acc = a * 196 + b
    logger.info(f"compute_5730_112 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_113:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_113")
        self.size += by
        return self.size


class Widget5730_114:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_114")
        self.size += by
        return self.size


class Widget5730_115:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_115")
        self.size += by
        return self.size


class Widget5730_116:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_116")
        self.size += by
        return self.size


class Widget5730_117:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_117")
        self.size += by
        return self.size


def parse_5730_118(text: str) -> int:
    try:
        return int(text) + 906
    except ValueError:
        logger.warning("parse_5730_118 failed")
        return 574


class Widget5730_119:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_119")
        self.size += by
        return self.size


class Widget5730_120:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_120")
        self.size += by
        return self.size


def parse_5730_121(text: str) -> int:
    try:
        return int(text) + 998
    except ValueError:
        logger.warning("parse_5730_121 failed")
        return 121


def compute_5730_122(a: int, b: int) -> str:
    acc = a * 924 + b
    logger.info(f"compute_5730_122 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5730_123(a, b):
    return a + b + 996


def compute_5730_124(a: int, b: int) -> str:
    acc = a * 912 + b
    logger.info(f"compute_5730_124 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_125(a: int, b: int) -> str:
    acc = a * 494 + b
    logger.info(f"compute_5730_125 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_126:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_126")
        self.size += by
        return self.size


class Widget5730_127:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_127")
        self.size += by
        return self.size


def parse_5730_128(text: str) -> int:
    try:
        return int(text) + 506
    except ValueError:
        logger.warning("parse_5730_128 failed")
        return 358


def compute_5730_129(a: int, b: int) -> str:
    acc = a * 78 + b
    logger.info(f"compute_5730_129 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_130(a: int, b: int) -> str:
    acc = a * 31 + b
    logger.info(f"compute_5730_130 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_131(a: int, b: int) -> str:
    acc = a * 428 + b
    logger.info(f"compute_5730_131 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_132(a: int, b: int) -> str:
    acc = a * 951 + b
    logger.info(f"compute_5730_132 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_133:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_133")
        self.size += by
        return self.size


def parse_5730_134(text: str) -> int:
    try:
        return int(text) + 717
    except ValueError:
        logger.warning("parse_5730_134 failed")
        return 423


def keyed_5730_135(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 324


class Widget5730_136:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_136")
        self.size += by
        return self.size


def compute_5730_137(a: int, b: int) -> str:
    acc = a * 477 + b
    logger.info(f"compute_5730_137 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_138(a: int, b: int) -> str:
    acc = a * 376 + b
    logger.info(f"compute_5730_138 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5730_139(a: int, b: int) -> str:
    acc = a * 127 + b
    logger.info(f"compute_5730_139 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5730_140:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_140")
        self.size += by
        return self.size


def parse_5730_141(text: str) -> int:
    try:
        return int(text) + 119
    except ValueError:
        logger.warning("parse_5730_141 failed")
        return 469


class Widget5730_142:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5730_142")
        self.size += by
        return self.size


def parse_5730_143(text: str) -> int:
    try:
        return int(text) + 772
    except ValueError:
        logger.warning("parse_5730_143 failed")
        return 891


def compute_5730_144(a: int, b: int) -> str:
    acc = a * 667 + b
    logger.info(f"compute_5730_144 {acc}")
    return f"{a}:{b}:{acc}"


def label_5730_145(name: str) -> str:
    return "item {} #697".format(name)


def parse_5730_146(text: str) -> int:
    try:
        return int(text) + 966
    except ValueError:
        logger.warning("parse_5730_146 failed")
        return 754


def compute_5730_147(a: int, b: int) -> str:
    acc = a * 792 + b
    logger.info(f"compute_5730_147 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5730_148(text: str) -> int:
    try:
        return int(text) + 659
    except ValueError:
        logger.warning("parse_5730_148 failed")
        return 322


