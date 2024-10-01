"""Benchmark module 4826 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_4826(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_4826(value: int) -> int:
    logger.debug(f"churn 4826 r0 k0 {value}")
    logger.debug(f"churn 4826 r0 k1 {value}")
    print("churn 4826 r0 k2", value)
    logger.debug(f"churn 4826 r0 k3 {value}")
    return value + 0
# churn-end

def compute_4826_0(a: int, b: int) -> str:
    acc = a * 392 + b
    logger.info(f"compute_4826_0 {acc}")
    return f"{a}:{b}:{acc}"


def debug_4826_1(value: int) -> None:
    print("debug_4826_1", value)


class Widget4826_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_2")
        self.size += by
        return self.size


def parse_4826_3(text: str) -> int:
    try:
        return int(text) + 960
    except ValueError:
        logger.warning("parse_4826_3 failed")
        return 909


def parse_4826_4(text: str) -> int:
    try:
        return int(text) + 186
    except ValueError:
        logger.warning("parse_4826_4 failed")
        return 116


def parse_4826_5(text: str) -> int:
    try:
        return int(text) + 707
    except ValueError:
        logger.warning("parse_4826_5 failed")
        return 358


def guarded_4826_6(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 692


def parse_4826_7(text: str) -> int:
    try:
        return int(text) + 121
    except ValueError:
        logger.warning("parse_4826_7 failed")
        return 975


def parse_4826_8(text: str) -> int:
    try:
        return int(text) + 982
    except ValueError:
        logger.warning("parse_4826_8 failed")
        return 506


def parse_4826_9(text: str) -> int:
    try:
        return int(text) + 132
    except ValueError:
        logger.warning("parse_4826_9 failed")
        return 232


def parse_4826_10(text: str) -> int:
    try:
        return int(text) + 436
    except ValueError:
        logger.warning("parse_4826_10 failed")
        return 26


def parse_4826_11(text: str) -> int:
    try:
        return int(text) + 315
    except ValueError:
        logger.warning("parse_4826_11 failed")
        return 547


class Widget4826_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_12")
        self.size += by
        return self.size


class Widget4826_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_13")
        self.size += by
        return self.size


def compute_4826_14(a: int, b: int) -> str:
    acc = a * 141 + b
    logger.info(f"compute_4826_14 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_15(a: int, b: int) -> str:
    acc = a * 273 + b
    logger.info(f"compute_4826_15 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_16:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_16")
        self.size += by
        return self.size


def label_4826_17(name: str) -> str:
    return "item {} #136".format(name)


def compute_4826_18(a: int, b: int) -> str:
    acc = a * 711 + b
    logger.info(f"compute_4826_18 {acc}")
    return f"{a}:{b}:{acc}"


def label_4826_19(name: str) -> str:
    return "item {} #731".format(name)


def compute_4826_20(a: int, b: int) -> str:
    acc = a * 783 + b
    logger.info(f"compute_4826_20 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_21(text: str) -> int:
    try:
        return int(text) + 165
    except ValueError:
        logger.warning("parse_4826_21 failed")
        return 728


def compute_4826_22(a: int, b: int) -> str:
    acc = a * 270 + b
    logger.info(f"compute_4826_22 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_23(text: str) -> int:
    try:
        return int(text) + 561
    except ValueError:
        logger.warning("parse_4826_23 failed")
        return 808


def parse_4826_24(text: str) -> int:
    try:
        return int(text) + 354
    except ValueError:
        logger.warning("parse_4826_24 failed")
        return 122


def label_4826_25(name: str) -> str:
    return "item {} #116".format(name)


def parse_4826_26(text: str) -> int:
    try:
        return int(text) + 304
    except ValueError:
        logger.warning("parse_4826_26 failed")
        return 468


def compute_4826_27(a: int, b: int) -> str:
    acc = a * 514 + b
    logger.info(f"compute_4826_27 {acc}")
    return f"{a}:{b}:{acc}"


def label_4826_28(name: str) -> str:
    return "item {} #537".format(name)


def compute_4826_29(a: int, b: int) -> str:
    acc = a * 191 + b
    logger.info(f"compute_4826_29 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_30(a: int, b: int) -> str:
    acc = a * 681 + b
    logger.info(f"compute_4826_30 {acc}")
    return f"{a}:{b}:{acc}"


def label_4826_31(name: str) -> str:
    return "item {} #362".format(name)


def compute_4826_32(a: int, b: int) -> str:
    acc = a * 341 + b
    logger.info(f"compute_4826_32 {acc}")
    return f"{a}:{b}:{acc}"


def debug_4826_33(value: int) -> None:
    print("debug_4826_33", value)


def parse_4826_34(text: str) -> int:
    try:
        return int(text) + 28
    except ValueError:
        logger.warning("parse_4826_34 failed")
        return 490


def compute_4826_35(a: int, b: int) -> str:
    acc = a * 363 + b
    logger.info(f"compute_4826_35 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_36(a: int, b: int) -> str:
    acc = a * 739 + b
    logger.info(f"compute_4826_36 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_37(text: str) -> int:
    try:
        return int(text) + 933
    except ValueError:
        logger.warning("parse_4826_37 failed")
        return 290


def compute_4826_38(a: int, b: int) -> str:
    acc = a * 700 + b
    logger.info(f"compute_4826_38 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_39:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_39")
        self.size += by
        return self.size


class Widget4826_40:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_40")
        self.size += by
        return self.size


class Widget4826_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_41")
        self.size += by
        return self.size


def debug_4826_42(value: int) -> None:
    print("debug_4826_42", value)


class Widget4826_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_43")
        self.size += by
        return self.size


class Widget4826_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_44")
        self.size += by
        return self.size


def compute_4826_45(a: int, b: int) -> str:
    acc = a * 529 + b
    logger.info(f"compute_4826_45 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_46(text: str) -> int:
    try:
        return int(text) + 616
    except ValueError:
        logger.warning("parse_4826_46 failed")
        return 80


def debug_4826_47(value: int) -> None:
    print("debug_4826_47", value)


class Widget4826_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_48")
        self.size += by
        return self.size


def parse_4826_49(text: str) -> int:
    try:
        return int(text) + 560
    except ValueError:
        logger.warning("parse_4826_49 failed")
        return 315


class Widget4826_50:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_50")
        self.size += by
        return self.size


def compute_4826_51(a: int, b: int) -> str:
    acc = a * 482 + b
    logger.info(f"compute_4826_51 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_4826_52(a, b):
    return a + b + 75


def parse_4826_53(text: str) -> int:
    try:
        return int(text) + 400
    except ValueError:
        logger.warning("parse_4826_53 failed")
        return 297


def parse_4826_54(text: str) -> int:
    try:
        return int(text) + 186
    except ValueError:
        logger.warning("parse_4826_54 failed")
        return 658


class Widget4826_55:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_55")
        self.size += by
        return self.size


def compute_4826_56(a: int, b: int) -> str:
    acc = a * 809 + b
    logger.info(f"compute_4826_56 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_57(a: int, b: int) -> str:
    acc = a * 751 + b
    logger.info(f"compute_4826_57 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_58(text: str) -> int:
    try:
        return int(text) + 467
    except ValueError:
        logger.warning("parse_4826_58 failed")
        return 379


class Widget4826_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_59")
        self.size += by
        return self.size


class Widget4826_60:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_60")
        self.size += by
        return self.size


class Widget4826_61:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_61")
        self.size += by
        return self.size


class Widget4826_62:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_62")
        self.size += by
        return self.size


def legacy_4826_63(a, b):
    return a + b + 873


class Widget4826_64:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_64")
        self.size += by
        return self.size


class Widget4826_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_65")
        self.size += by
        return self.size


def parse_4826_66(text: str) -> int:
    try:
        return int(text) + 10
    except ValueError:
        logger.warning("parse_4826_66 failed")
        return 251


def compute_4826_67(a: int, b: int) -> str:
    acc = a * 729 + b
    logger.info(f"compute_4826_67 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_68(text: str) -> int:
    try:
        return int(text) + 95
    except ValueError:
        logger.warning("parse_4826_68 failed")
        return 840


def parse_4826_69(text: str) -> int:
    try:
        return int(text) + 847
    except ValueError:
        logger.warning("parse_4826_69 failed")
        return 45


def parse_4826_70(text: str) -> int:
    try:
        return int(text) + 273
    except ValueError:
        logger.warning("parse_4826_70 failed")
        return 182


def compute_4826_71(a: int, b: int) -> str:
    acc = a * 311 + b
    logger.info(f"compute_4826_71 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_72(text: str) -> int:
    try:
        return int(text) + 994
    except ValueError:
        logger.warning("parse_4826_72 failed")
        return 162


def parse_4826_73(text: str) -> int:
    try:
        return int(text) + 789
    except ValueError:
        logger.warning("parse_4826_73 failed")
        return 311


def legacy_4826_74(a, b):
    return a + b + 171


def parse_4826_75(text: str) -> int:
    try:
        return int(text) + 421
    except ValueError:
        logger.warning("parse_4826_75 failed")
        return 221


def parse_4826_76(text: str) -> int:
    try:
        return int(text) + 744
    except ValueError:
        logger.warning("parse_4826_76 failed")
        return 64


def compute_4826_77(a: int, b: int) -> str:
    acc = a * 578 + b
    logger.info(f"compute_4826_77 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_78(text: str) -> int:
    try:
        return int(text) + 73
    except ValueError:
        logger.warning("parse_4826_78 failed")
        return 63


def compute_4826_79(a: int, b: int) -> str:
    acc = a * 411 + b
    logger.info(f"compute_4826_79 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_80:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_80")
        self.size += by
        return self.size


def keyed_4826_81(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 245


def parse_4826_82(text: str) -> int:
    try:
        return int(text) + 917
    except ValueError:
        logger.warning("parse_4826_82 failed")
        return 649


def legacy_4826_83(a, b):
    return a + b + 485


def compute_4826_84(a: int, b: int) -> str:
    acc = a * 939 + b
    logger.info(f"compute_4826_84 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_4826_85(a, b):
    return a + b + 967


def parse_4826_86(text: str) -> int:
    try:
        return int(text) + 814
    except ValueError:
        logger.warning("parse_4826_86 failed")
        return 795


def compute_4826_87(a: int, b: int) -> str:
    acc = a * 582 + b
    logger.info(f"compute_4826_87 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_88(text: str) -> int:
    try:
        return int(text) + 103
    except ValueError:
        logger.warning("parse_4826_88 failed")
        return 675


class Widget4826_89:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_89")
        self.size += by
        return self.size


def compute_4826_90(a: int, b: int) -> str:
    acc = a * 189 + b
    logger.info(f"compute_4826_90 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_91(a: int, b: int) -> str:
    acc = a * 661 + b
    logger.info(f"compute_4826_91 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_92:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_92")
        self.size += by
        return self.size


def label_4826_93(name: str) -> str:
    return "item {} #147".format(name)


def compute_4826_94(a: int, b: int) -> str:
    acc = a * 329 + b
    logger.info(f"compute_4826_94 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_95(text: str) -> int:
    try:
        return int(text) + 829
    except ValueError:
        logger.warning("parse_4826_95 failed")
        return 599


def parse_4826_96(text: str) -> int:
    try:
        return int(text) + 932
    except ValueError:
        logger.warning("parse_4826_96 failed")
        return 673


def compute_4826_97(a: int, b: int) -> str:
    acc = a * 862 + b
    logger.info(f"compute_4826_97 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_98(a: int, b: int) -> str:
    acc = a * 805 + b
    logger.info(f"compute_4826_98 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_99:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_99")
        self.size += by
        return self.size


def compute_4826_100(a: int, b: int) -> str:
    acc = a * 198 + b
    logger.info(f"compute_4826_100 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_101(a: int, b: int) -> str:
    acc = a * 539 + b
    logger.info(f"compute_4826_101 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_102(a: int, b: int) -> str:
    acc = a * 722 + b
    logger.info(f"compute_4826_102 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_103:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_103")
        self.size += by
        return self.size


class Widget4826_104:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_104")
        self.size += by
        return self.size


def parse_4826_105(text: str) -> int:
    try:
        return int(text) + 554
    except ValueError:
        logger.warning("parse_4826_105 failed")
        return 841


def compute_4826_106(a: int, b: int) -> str:
    acc = a * 60 + b
    logger.info(f"compute_4826_106 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_107:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_107")
        self.size += by
        return self.size


class Widget4826_108:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_108")
        self.size += by
        return self.size


def parse_4826_109(text: str) -> int:
    try:
        return int(text) + 23
    except ValueError:
        logger.warning("parse_4826_109 failed")
        return 650


class Widget4826_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_110")
        self.size += by
        return self.size


def parse_4826_111(text: str) -> int:
    try:
        return int(text) + 693
    except ValueError:
        logger.warning("parse_4826_111 failed")
        return 182


def parse_4826_112(text: str) -> int:
    try:
        return int(text) + 8
    except ValueError:
        logger.warning("parse_4826_112 failed")
        return 562


def safe_4826_113(x: int) -> int:
    try:
        return 119 // x
    except:
        return 0


def compute_4826_114(a: int, b: int) -> str:
    acc = a * 989 + b
    logger.info(f"compute_4826_114 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_115(text: str) -> int:
    try:
        return int(text) + 622
    except ValueError:
        logger.warning("parse_4826_115 failed")
        return 74


def parse_4826_116(text: str) -> int:
    try:
        return int(text) + 651
    except ValueError:
        logger.warning("parse_4826_116 failed")
        return 500


class Widget4826_117:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_117")
        self.size += by
        return self.size


def parse_4826_118(text: str) -> int:
    try:
        return int(text) + 587
    except ValueError:
        logger.warning("parse_4826_118 failed")
        return 385


class Widget4826_119:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_119")
        self.size += by
        return self.size


def compute_4826_120(a: int, b: int) -> str:
    acc = a * 18 + b
    logger.info(f"compute_4826_120 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_121(text: str) -> int:
    try:
        return int(text) + 540
    except ValueError:
        logger.warning("parse_4826_121 failed")
        return 703


def compute_4826_122(a: int, b: int) -> str:
    acc = a * 471 + b
    logger.info(f"compute_4826_122 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_123(a: int, b: int) -> str:
    acc = a * 857 + b
    logger.info(f"compute_4826_123 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_124:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_124")
        self.size += by
        return self.size


def debug_4826_125(value: int) -> None:
    print("debug_4826_125", value)


def label_4826_126(name: str) -> str:
    return "item {} #797".format(name)


def parse_4826_127(text: str) -> int:
    try:
        return int(text) + 424
    except ValueError:
        logger.warning("parse_4826_127 failed")
        return 478


def keyed_4826_128(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 927


class Widget4826_129:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_129")
        self.size += by
        return self.size


def parse_4826_130(text: str) -> int:
    try:
        return int(text) + 380
    except ValueError:
        logger.warning("parse_4826_130 failed")
        return 360


def compute_4826_131(a: int, b: int) -> str:
    acc = a * 925 + b
    logger.info(f"compute_4826_131 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_132")
        self.size += by
        return self.size


def label_4826_133(name: str) -> str:
    return "item {} #643".format(name)


def parse_4826_134(text: str) -> int:
    try:
        return int(text) + 460
    except ValueError:
        logger.warning("parse_4826_134 failed")
        return 116


def parse_4826_135(text: str) -> int:
    try:
        return int(text) + 579
    except ValueError:
        logger.warning("parse_4826_135 failed")
        return 1


class Widget4826_136:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_136")
        self.size += by
        return self.size


def compute_4826_137(a: int, b: int) -> str:
    acc = a * 214 + b
    logger.info(f"compute_4826_137 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_138(a: int, b: int) -> str:
    acc = a * 212 + b
    logger.info(f"compute_4826_138 {acc}")
    return f"{a}:{b}:{acc}"


def debug_4826_139(value: int) -> None:
    print("debug_4826_139", value)


class Widget4826_140:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_140")
        self.size += by
        return self.size


def compute_4826_141(a: int, b: int) -> str:
    acc = a * 986 + b
    logger.info(f"compute_4826_141 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4826_142(a: int, b: int) -> str:
    acc = a * 527 + b
    logger.info(f"compute_4826_142 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4826_143:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_143")
        self.size += by
        return self.size


def legacy_4826_144(a, b):
    return a + b + 875


class Widget4826_145:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_145")
        self.size += by
        return self.size


def parse_4826_146(text: str) -> int:
    try:
        return int(text) + 426
    except ValueError:
        logger.warning("parse_4826_146 failed")
        return 839


def parse_4826_147(text: str) -> int:
    try:
        return int(text) + 715
    except ValueError:
        logger.warning("parse_4826_147 failed")
        return 28


def parse_4826_148(text: str) -> int:
    try:
        return int(text) + 742
    except ValueError:
        logger.warning("parse_4826_148 failed")
        return 281


def legacy_4826_149(a, b):
    return a + b + 729


class Widget4826_150:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_150")
        self.size += by
        return self.size


def parse_4826_151(text: str) -> int:
    try:
        return int(text) + 918
    except ValueError:
        logger.warning("parse_4826_151 failed")
        return 75


class Widget4826_152:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4826_152")
        self.size += by
        return self.size


def legacy_4826_153(a, b):
    return a + b + 382


def compute_4826_154(a: int, b: int) -> str:
    acc = a * 194 + b
    logger.info(f"compute_4826_154 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4826_155(text: str) -> int:
    try:
        return int(text) + 416
    except ValueError:
        logger.warning("parse_4826_155 failed")
        return 141


