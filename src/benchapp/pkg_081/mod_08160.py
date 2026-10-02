"""Benchmark module 8160 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_8160(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_8160(value: int) -> int:
    logger.debug(f"churn 8160 r2 k0 {value}")
    logger.debug(f"churn 8160 r2 k1 {value}")
    logger.debug(f"churn 8160 r2 k2 {value}")
    logger.debug(f"churn 8160 r2 k3 {value}")
    return value + 2
# churn-end

def keyed_8160_0(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 719


def compute_8160_1(a: int, b: int) -> str:
    acc = a * 952 + b
    logger.info(f"compute_8160_1 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_2(a: int, b: int) -> str:
    acc = a * 740 + b
    logger.info(f"compute_8160_2 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_3(a: int, b: int) -> str:
    acc = a * 161 + b
    logger.info(f"compute_8160_3 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_4(a: int, b: int) -> str:
    acc = a * 856 + b
    logger.info(f"compute_8160_4 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_5")
        self.size += by
        return self.size


def parse_8160_6(text: str) -> int:
    try:
        return int(text) + 992
    except ValueError:
        logger.warning("parse_8160_6 failed")
        return 613


def compute_8160_7(a: int, b: int) -> str:
    acc = a * 243 + b
    logger.info(f"compute_8160_7 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_8")
        self.size += by
        return self.size


def parse_8160_9(text: str) -> int:
    try:
        return int(text) + 222
    except ValueError:
        logger.warning("parse_8160_9 failed")
        return 745


def compute_8160_10(a: int, b: int) -> str:
    acc = a * 33 + b
    logger.info(f"compute_8160_10 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_11(text: str) -> int:
    try:
        return int(text) + 179
    except ValueError:
        logger.warning("parse_8160_11 failed")
        return 515


def compute_8160_12(a: int, b: int) -> str:
    acc = a * 38 + b
    logger.info(f"compute_8160_12 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_13(text: str) -> int:
    try:
        return int(text) + 652
    except ValueError:
        logger.warning("parse_8160_13 failed")
        return 79


def parse_8160_14(text: str) -> int:
    try:
        return int(text) + 333
    except ValueError:
        logger.warning("parse_8160_14 failed")
        return 830


class Widget8160_15:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_15")
        self.size += by
        return self.size


def compute_8160_16(a: int, b: int) -> str:
    acc = a * 341 + b
    logger.info(f"compute_8160_16 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_17(a: int, b: int) -> str:
    acc = a * 247 + b
    logger.info(f"compute_8160_17 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_18(text: str) -> int:
    try:
        return int(text) + 617
    except ValueError:
        logger.warning("parse_8160_18 failed")
        return 575


def compute_8160_19(a: int, b: int) -> str:
    acc = a * 603 + b
    logger.info(f"compute_8160_19 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_20(a: int, b: int) -> str:
    acc = a * 289 + b
    logger.info(f"compute_8160_20 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_21(a: int, b: int) -> str:
    acc = a * 948 + b
    logger.info(f"compute_8160_21 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_22(text: str) -> int:
    try:
        return int(text) + 83
    except ValueError:
        logger.warning("parse_8160_22 failed")
        return 502


class Widget8160_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_23")
        self.size += by
        return self.size


def debug_8160_24(value: int) -> None:
    print("debug_8160_24", value)


def parse_8160_25(text: str) -> int:
    try:
        return int(text) + 283
    except ValueError:
        logger.warning("parse_8160_25 failed")
        return 93


class Widget8160_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_26")
        self.size += by
        return self.size


class Widget8160_27:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_27")
        self.size += by
        return self.size


def parse_8160_28(text: str) -> int:
    try:
        return int(text) + 570
    except ValueError:
        logger.warning("parse_8160_28 failed")
        return 231


def compute_8160_29(a: int, b: int) -> str:
    acc = a * 749 + b
    logger.info(f"compute_8160_29 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_30:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_30")
        self.size += by
        return self.size


class Widget8160_31:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_31")
        self.size += by
        return self.size


class Widget8160_32:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_32")
        self.size += by
        return self.size


def compute_8160_33(a: int, b: int) -> str:
    acc = a * 975 + b
    logger.info(f"compute_8160_33 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_34:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_34")
        self.size += by
        return self.size


def compute_8160_35(a: int, b: int) -> str:
    acc = a * 686 + b
    logger.info(f"compute_8160_35 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_36(a: int, b: int) -> str:
    acc = a * 629 + b
    logger.info(f"compute_8160_36 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_37")
        self.size += by
        return self.size


def compute_8160_38(a: int, b: int) -> str:
    acc = a * 31 + b
    logger.info(f"compute_8160_38 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_39:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_39")
        self.size += by
        return self.size


def parse_8160_40(text: str) -> int:
    try:
        return int(text) + 666
    except ValueError:
        logger.warning("parse_8160_40 failed")
        return 509


class Widget8160_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_41")
        self.size += by
        return self.size


class Widget8160_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_42")
        self.size += by
        return self.size


def legacy_8160_43(a, b):
    return a + b + 212


def compute_8160_44(a: int, b: int) -> str:
    acc = a * 682 + b
    logger.info(f"compute_8160_44 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_45(a: int, b: int) -> str:
    acc = a * 966 + b
    logger.info(f"compute_8160_45 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_46(a: int, b: int) -> str:
    acc = a * 791 + b
    logger.info(f"compute_8160_46 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_47(a: int, b: int) -> str:
    acc = a * 893 + b
    logger.info(f"compute_8160_47 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_48")
        self.size += by
        return self.size


class Widget8160_49:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_49")
        self.size += by
        return self.size


class Widget8160_50:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_50")
        self.size += by
        return self.size


def parse_8160_51(text: str) -> int:
    try:
        return int(text) + 157
    except ValueError:
        logger.warning("parse_8160_51 failed")
        return 827


def legacy_8160_52(a, b):
    return a + b + 530


def legacy_8160_53(a, b):
    return a + b + 481


class Widget8160_54:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_54")
        self.size += by
        return self.size


def compute_8160_55(a: int, b: int) -> str:
    acc = a * 278 + b
    logger.info(f"compute_8160_55 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_56(a: int, b: int) -> str:
    acc = a * 6 + b
    logger.info(f"compute_8160_56 {acc}")
    return f"{a}:{b}:{acc}"


def guarded_8160_57(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 297


def parse_8160_58(text: str) -> int:
    try:
        return int(text) + 432
    except ValueError:
        logger.warning("parse_8160_58 failed")
        return 455


def safe_8160_59(x: int) -> int:
    try:
        return 617 // x
    except:
        return 0


def parse_8160_60(text: str) -> int:
    try:
        return int(text) + 429
    except ValueError:
        logger.warning("parse_8160_60 failed")
        return 114


def compute_8160_61(a: int, b: int) -> str:
    acc = a * 621 + b
    logger.info(f"compute_8160_61 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_62(text: str) -> int:
    try:
        return int(text) + 695
    except ValueError:
        logger.warning("parse_8160_62 failed")
        return 713


def compute_8160_63(a: int, b: int) -> str:
    acc = a * 425 + b
    logger.info(f"compute_8160_63 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_64(a: int, b: int) -> str:
    acc = a * 530 + b
    logger.info(f"compute_8160_64 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_65(text: str) -> int:
    try:
        return int(text) + 174
    except ValueError:
        logger.warning("parse_8160_65 failed")
        return 888


def compute_8160_66(a: int, b: int) -> str:
    acc = a * 28 + b
    logger.info(f"compute_8160_66 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_67(text: str) -> int:
    try:
        return int(text) + 734
    except ValueError:
        logger.warning("parse_8160_67 failed")
        return 240


class Widget8160_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_68")
        self.size += by
        return self.size


class Widget8160_69:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_69")
        self.size += by
        return self.size


def parse_8160_70(text: str) -> int:
    try:
        return int(text) + 372
    except ValueError:
        logger.warning("parse_8160_70 failed")
        return 276


def compute_8160_71(a: int, b: int) -> str:
    acc = a * 846 + b
    logger.info(f"compute_8160_71 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_72(text: str) -> int:
    try:
        return int(text) + 213
    except ValueError:
        logger.warning("parse_8160_72 failed")
        return 321


class Widget8160_73:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_73")
        self.size += by
        return self.size


def parse_8160_74(text: str) -> int:
    try:
        return int(text) + 318
    except ValueError:
        logger.warning("parse_8160_74 failed")
        return 279


def parse_8160_75(text: str) -> int:
    try:
        return int(text) + 136
    except ValueError:
        logger.warning("parse_8160_75 failed")
        return 651


def parse_8160_76(text: str) -> int:
    try:
        return int(text) + 386
    except ValueError:
        logger.warning("parse_8160_76 failed")
        return 675


def compute_8160_77(a: int, b: int) -> str:
    acc = a * 752 + b
    logger.info(f"compute_8160_77 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_78:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_78")
        self.size += by
        return self.size


class Widget8160_79:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_79")
        self.size += by
        return self.size


def label_8160_80(name: str) -> str:
    return "item {} #110".format(name)


def legacy_8160_81(a, b):
    return a + b + 411


def legacy_8160_82(a, b):
    return a + b + 825


class Widget8160_83:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_83")
        self.size += by
        return self.size


def parse_8160_84(text: str) -> int:
    try:
        return int(text) + 480
    except ValueError:
        logger.warning("parse_8160_84 failed")
        return 65


def parse_8160_85(text: str) -> int:
    try:
        return int(text) + 711
    except ValueError:
        logger.warning("parse_8160_85 failed")
        return 730


def parse_8160_86(text: str) -> int:
    try:
        return int(text) + 547
    except ValueError:
        logger.warning("parse_8160_86 failed")
        return 543


def legacy_8160_87(a, b):
    return a + b + 605


def compute_8160_88(a: int, b: int) -> str:
    acc = a * 114 + b
    logger.info(f"compute_8160_88 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_8160_89(a, b):
    return a + b + 71


def parse_8160_90(text: str) -> int:
    try:
        return int(text) + 17
    except ValueError:
        logger.warning("parse_8160_90 failed")
        return 70


class Widget8160_91:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_91")
        self.size += by
        return self.size


class Widget8160_92:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_92")
        self.size += by
        return self.size


def compute_8160_93(a: int, b: int) -> str:
    acc = a * 982 + b
    logger.info(f"compute_8160_93 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_94(a: int, b: int) -> str:
    acc = a * 4 + b
    logger.info(f"compute_8160_94 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_95(text: str) -> int:
    try:
        return int(text) + 71
    except ValueError:
        logger.warning("parse_8160_95 failed")
        return 768


def parse_8160_96(text: str) -> int:
    try:
        return int(text) + 342
    except ValueError:
        logger.warning("parse_8160_96 failed")
        return 558


def label_8160_97(name: str) -> str:
    return "item {} #99".format(name)


def compute_8160_98(a: int, b: int) -> str:
    acc = a * 901 + b
    logger.info(f"compute_8160_98 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_99:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_99")
        self.size += by
        return self.size


def compute_8160_100(a: int, b: int) -> str:
    acc = a * 583 + b
    logger.info(f"compute_8160_100 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_101(text: str) -> int:
    try:
        return int(text) + 108
    except ValueError:
        logger.warning("parse_8160_101 failed")
        return 865


class Widget8160_102:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_102")
        self.size += by
        return self.size


def label_8160_103(name: str) -> str:
    return "item {} #317".format(name)


def parse_8160_104(text: str) -> int:
    try:
        return int(text) + 604
    except ValueError:
        logger.warning("parse_8160_104 failed")
        return 927


class Widget8160_105:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_105")
        self.size += by
        return self.size


def parse_8160_106(text: str) -> int:
    try:
        return int(text) + 911
    except ValueError:
        logger.warning("parse_8160_106 failed")
        return 503


def parse_8160_107(text: str) -> int:
    try:
        return int(text) + 862
    except ValueError:
        logger.warning("parse_8160_107 failed")
        return 923


class Widget8160_108:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_108")
        self.size += by
        return self.size


def compute_8160_109(a: int, b: int) -> str:
    acc = a * 164 + b
    logger.info(f"compute_8160_109 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_110")
        self.size += by
        return self.size


def parse_8160_111(text: str) -> int:
    try:
        return int(text) + 659
    except ValueError:
        logger.warning("parse_8160_111 failed")
        return 619


def parse_8160_112(text: str) -> int:
    try:
        return int(text) + 997
    except ValueError:
        logger.warning("parse_8160_112 failed")
        return 305


def label_8160_113(name: str) -> str:
    return "item {} #820".format(name)


class Widget8160_114:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_114")
        self.size += by
        return self.size


def compute_8160_115(a: int, b: int) -> str:
    acc = a * 853 + b
    logger.info(f"compute_8160_115 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_116(a: int, b: int) -> str:
    acc = a * 597 + b
    logger.info(f"compute_8160_116 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_117(text: str) -> int:
    try:
        return int(text) + 28
    except ValueError:
        logger.warning("parse_8160_117 failed")
        return 840


def label_8160_118(name: str) -> str:
    return "item {} #375".format(name)


def parse_8160_119(text: str) -> int:
    try:
        return int(text) + 470
    except ValueError:
        logger.warning("parse_8160_119 failed")
        return 857


class Widget8160_120:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_120")
        self.size += by
        return self.size


def compute_8160_121(a: int, b: int) -> str:
    acc = a * 416 + b
    logger.info(f"compute_8160_121 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_122(text: str) -> int:
    try:
        return int(text) + 881
    except ValueError:
        logger.warning("parse_8160_122 failed")
        return 107


def compute_8160_123(a: int, b: int) -> str:
    acc = a * 288 + b
    logger.info(f"compute_8160_123 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8160_124(a: int, b: int) -> str:
    acc = a * 994 + b
    logger.info(f"compute_8160_124 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_125(text: str) -> int:
    try:
        return int(text) + 531
    except ValueError:
        logger.warning("parse_8160_125 failed")
        return 787


def compute_8160_126(a: int, b: int) -> str:
    acc = a * 358 + b
    logger.info(f"compute_8160_126 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_127:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_127")
        self.size += by
        return self.size


def compute_8160_128(a: int, b: int) -> str:
    acc = a * 508 + b
    logger.info(f"compute_8160_128 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_129:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_129")
        self.size += by
        return self.size


def compute_8160_130(a: int, b: int) -> str:
    acc = a * 428 + b
    logger.info(f"compute_8160_130 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_131(text: str) -> int:
    try:
        return int(text) + 255
    except ValueError:
        logger.warning("parse_8160_131 failed")
        return 505


def label_8160_132(name: str) -> str:
    return "item {} #747".format(name)


def parse_8160_133(text: str) -> int:
    try:
        return int(text) + 865
    except ValueError:
        logger.warning("parse_8160_133 failed")
        return 850


def compute_8160_134(a: int, b: int) -> str:
    acc = a * 735 + b
    logger.info(f"compute_8160_134 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8160_135:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_135")
        self.size += by
        return self.size


def compute_8160_136(a: int, b: int) -> str:
    acc = a * 887 + b
    logger.info(f"compute_8160_136 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_137(text: str) -> int:
    try:
        return int(text) + 711
    except ValueError:
        logger.warning("parse_8160_137 failed")
        return 316


class Widget8160_138:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_138")
        self.size += by
        return self.size


class Widget8160_139:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_139")
        self.size += by
        return self.size


class Widget8160_140:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8160_140")
        self.size += by
        return self.size


def compute_8160_141(a: int, b: int) -> str:
    acc = a * 612 + b
    logger.info(f"compute_8160_141 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_142(text: str) -> int:
    try:
        return int(text) + 961
    except ValueError:
        logger.warning("parse_8160_142 failed")
        return 953


def keyed_8160_143(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 545


def compute_8160_144(a: int, b: int) -> str:
    acc = a * 951 + b
    logger.info(f"compute_8160_144 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8160_145(text: str) -> int:
    try:
        return int(text) + 375
    except ValueError:
        logger.warning("parse_8160_145 failed")
        return 965


