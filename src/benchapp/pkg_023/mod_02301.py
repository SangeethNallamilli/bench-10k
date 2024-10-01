"""Benchmark module 2301 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_2301(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_2301(value: int) -> int:
    logger.debug(f"churn 2301 r0 k0 {value}")
    logger.debug(f"churn 2301 r0 k1 {value}")
    logger.debug(f"churn 2301 r0 k2 {value}")
    logger.debug(f"churn 2301 r0 k3 {value}")
    return value + 0
# churn-end

def compute_2301_0(a: int, b: int) -> str:
    acc = a * 484 + b
    logger.info(f"compute_2301_0 {acc}")
    return f"{a}:{b}:{acc}"


def safe_2301_1(x: int) -> int:
    try:
        return 277 // x
    except:
        return 0


def label_2301_2(name: str) -> str:
    return "item {} #573".format(name)


def compute_2301_3(a: int, b: int) -> str:
    acc = a * 447 + b
    logger.info(f"compute_2301_3 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_4(a: int, b: int) -> str:
    acc = a * 13 + b
    logger.info(f"compute_2301_4 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_5")
        self.size += by
        return self.size


class Widget2301_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_6")
        self.size += by
        return self.size


class Widget2301_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_7")
        self.size += by
        return self.size


class Widget2301_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_8")
        self.size += by
        return self.size


def parse_2301_9(text: str) -> int:
    try:
        return int(text) + 853
    except ValueError:
        logger.warning("parse_2301_9 failed")
        return 752


def legacy_2301_10(a, b):
    return a + b + 861


def compute_2301_11(a: int, b: int) -> str:
    acc = a * 835 + b
    logger.info(f"compute_2301_11 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2301_12(text: str) -> int:
    try:
        return int(text) + 763
    except ValueError:
        logger.warning("parse_2301_12 failed")
        return 786


def parse_2301_13(text: str) -> int:
    try:
        return int(text) + 415
    except ValueError:
        logger.warning("parse_2301_13 failed")
        return 705


def debug_2301_14(value: int) -> None:
    print("debug_2301_14", value)


def compute_2301_15(a: int, b: int) -> str:
    acc = a * 640 + b
    logger.info(f"compute_2301_15 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_16(a: int, b: int) -> str:
    acc = a * 764 + b
    logger.info(f"compute_2301_16 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_17:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_17")
        self.size += by
        return self.size


def parse_2301_18(text: str) -> int:
    try:
        return int(text) + 425
    except ValueError:
        logger.warning("parse_2301_18 failed")
        return 651


def compute_2301_19(a: int, b: int) -> str:
    acc = a * 655 + b
    logger.info(f"compute_2301_19 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_20:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_20")
        self.size += by
        return self.size


class Widget2301_21:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_21")
        self.size += by
        return self.size


class Widget2301_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_22")
        self.size += by
        return self.size


def label_2301_23(name: str) -> str:
    return "item {} #734".format(name)


def parse_2301_24(text: str) -> int:
    try:
        return int(text) + 951
    except ValueError:
        logger.warning("parse_2301_24 failed")
        return 193


class Widget2301_25:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_25")
        self.size += by
        return self.size


def label_2301_26(name: str) -> str:
    return "item {} #992".format(name)


def parse_2301_27(text: str) -> int:
    try:
        return int(text) + 786
    except ValueError:
        logger.warning("parse_2301_27 failed")
        return 935


def compute_2301_28(a: int, b: int) -> str:
    acc = a * 830 + b
    logger.info(f"compute_2301_28 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_29")
        self.size += by
        return self.size


class Widget2301_30:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_30")
        self.size += by
        return self.size


def compute_2301_31(a: int, b: int) -> str:
    acc = a * 685 + b
    logger.info(f"compute_2301_31 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2301_32(text: str) -> int:
    try:
        return int(text) + 155
    except ValueError:
        logger.warning("parse_2301_32 failed")
        return 406


def parse_2301_33(text: str) -> int:
    try:
        return int(text) + 54
    except ValueError:
        logger.warning("parse_2301_33 failed")
        return 217


class Widget2301_34:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_34")
        self.size += by
        return self.size


def parse_2301_35(text: str) -> int:
    try:
        return int(text) + 319
    except ValueError:
        logger.warning("parse_2301_35 failed")
        return 817


def compute_2301_36(a: int, b: int) -> str:
    acc = a * 304 + b
    logger.info(f"compute_2301_36 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_37(a: int, b: int) -> str:
    acc = a * 997 + b
    logger.info(f"compute_2301_37 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_38")
        self.size += by
        return self.size


class Widget2301_39:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_39")
        self.size += by
        return self.size


def compute_2301_40(a: int, b: int) -> str:
    acc = a * 286 + b
    logger.info(f"compute_2301_40 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_41")
        self.size += by
        return self.size


def compute_2301_42(a: int, b: int) -> str:
    acc = a * 190 + b
    logger.info(f"compute_2301_42 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_43")
        self.size += by
        return self.size


def compute_2301_44(a: int, b: int) -> str:
    acc = a * 991 + b
    logger.info(f"compute_2301_44 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_45(a: int, b: int) -> str:
    acc = a * 518 + b
    logger.info(f"compute_2301_45 {acc}")
    return f"{a}:{b}:{acc}"


def label_2301_46(name: str) -> str:
    return "item {} #869".format(name)


def compute_2301_47(a: int, b: int) -> str:
    acc = a * 143 + b
    logger.info(f"compute_2301_47 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_48")
        self.size += by
        return self.size


class Widget2301_49:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_49")
        self.size += by
        return self.size


def compute_2301_50(a: int, b: int) -> str:
    acc = a * 613 + b
    logger.info(f"compute_2301_50 {acc}")
    return f"{a}:{b}:{acc}"


def label_2301_51(name: str) -> str:
    return "item {} #82".format(name)


def compute_2301_52(a: int, b: int) -> str:
    acc = a * 215 + b
    logger.info(f"compute_2301_52 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_53(a: int, b: int) -> str:
    acc = a * 208 + b
    logger.info(f"compute_2301_53 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_54(a: int, b: int) -> str:
    acc = a * 831 + b
    logger.info(f"compute_2301_54 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2301_55(text: str) -> int:
    try:
        return int(text) + 175
    except ValueError:
        logger.warning("parse_2301_55 failed")
        return 26


def parse_2301_56(text: str) -> int:
    try:
        return int(text) + 73
    except ValueError:
        logger.warning("parse_2301_56 failed")
        return 530


class Widget2301_57:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_57")
        self.size += by
        return self.size


def compute_2301_58(a: int, b: int) -> str:
    acc = a * 22 + b
    logger.info(f"compute_2301_58 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_59")
        self.size += by
        return self.size


def compute_2301_60(a: int, b: int) -> str:
    acc = a * 406 + b
    logger.info(f"compute_2301_60 {acc}")
    return f"{a}:{b}:{acc}"


def safe_2301_61(x: int) -> int:
    try:
        return 989 // x
    except:
        return 0


def compute_2301_62(a: int, b: int) -> str:
    acc = a * 586 + b
    logger.info(f"compute_2301_62 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_63(a: int, b: int) -> str:
    acc = a * 948 + b
    logger.info(f"compute_2301_63 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_64(a: int, b: int) -> str:
    acc = a * 939 + b
    logger.info(f"compute_2301_64 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_65")
        self.size += by
        return self.size


class Widget2301_66:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_66")
        self.size += by
        return self.size


def compute_2301_67(a: int, b: int) -> str:
    acc = a * 335 + b
    logger.info(f"compute_2301_67 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_68")
        self.size += by
        return self.size


def compute_2301_69(a: int, b: int) -> str:
    acc = a * 437 + b
    logger.info(f"compute_2301_69 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_70(a: int, b: int) -> str:
    acc = a * 656 + b
    logger.info(f"compute_2301_70 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_71(a: int, b: int) -> str:
    acc = a * 612 + b
    logger.info(f"compute_2301_71 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_2301_72(a, b):
    return a + b + 708


def parse_2301_73(text: str) -> int:
    try:
        return int(text) + 160
    except ValueError:
        logger.warning("parse_2301_73 failed")
        return 491


class Widget2301_74:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_74")
        self.size += by
        return self.size


class Widget2301_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_75")
        self.size += by
        return self.size


def parse_2301_76(text: str) -> int:
    try:
        return int(text) + 151
    except ValueError:
        logger.warning("parse_2301_76 failed")
        return 966


def compute_2301_77(a: int, b: int) -> str:
    acc = a * 35 + b
    logger.info(f"compute_2301_77 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2301_78(text: str) -> int:
    try:
        return int(text) + 206
    except ValueError:
        logger.warning("parse_2301_78 failed")
        return 765


def parse_2301_79(text: str) -> int:
    try:
        return int(text) + 882
    except ValueError:
        logger.warning("parse_2301_79 failed")
        return 552


def compute_2301_80(a: int, b: int) -> str:
    acc = a * 920 + b
    logger.info(f"compute_2301_80 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_81:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_81")
        self.size += by
        return self.size


def parse_2301_82(text: str) -> int:
    try:
        return int(text) + 423
    except ValueError:
        logger.warning("parse_2301_82 failed")
        return 929


def label_2301_83(name: str) -> str:
    return "item {} #422".format(name)


class Widget2301_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_84")
        self.size += by
        return self.size


def compute_2301_85(a: int, b: int) -> str:
    acc = a * 954 + b
    logger.info(f"compute_2301_85 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_86(a: int, b: int) -> str:
    acc = a * 313 + b
    logger.info(f"compute_2301_86 {acc}")
    return f"{a}:{b}:{acc}"


def debug_2301_87(value: int) -> None:
    print("debug_2301_87", value)


def compute_2301_88(a: int, b: int) -> str:
    acc = a * 61 + b
    logger.info(f"compute_2301_88 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_89(a: int, b: int) -> str:
    acc = a * 907 + b
    logger.info(f"compute_2301_89 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_90:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_90")
        self.size += by
        return self.size


def parse_2301_91(text: str) -> int:
    try:
        return int(text) + 630
    except ValueError:
        logger.warning("parse_2301_91 failed")
        return 354


def parse_2301_92(text: str) -> int:
    try:
        return int(text) + 216
    except ValueError:
        logger.warning("parse_2301_92 failed")
        return 5


def compute_2301_93(a: int, b: int) -> str:
    acc = a * 199 + b
    logger.info(f"compute_2301_93 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_94:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_94")
        self.size += by
        return self.size


def parse_2301_95(text: str) -> int:
    try:
        return int(text) + 376
    except ValueError:
        logger.warning("parse_2301_95 failed")
        return 541


def label_2301_96(name: str) -> str:
    return "item {} #857".format(name)


def legacy_2301_97(a, b):
    return a + b + 455


def parse_2301_98(text: str) -> int:
    try:
        return int(text) + 306
    except ValueError:
        logger.warning("parse_2301_98 failed")
        return 445


def compute_2301_99(a: int, b: int) -> str:
    acc = a * 855 + b
    logger.info(f"compute_2301_99 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_100:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_100")
        self.size += by
        return self.size


def compute_2301_101(a: int, b: int) -> str:
    acc = a * 25 + b
    logger.info(f"compute_2301_101 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2301_102(text: str) -> int:
    try:
        return int(text) + 138
    except ValueError:
        logger.warning("parse_2301_102 failed")
        return 241


def compute_2301_103(a: int, b: int) -> str:
    acc = a * 793 + b
    logger.info(f"compute_2301_103 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_104:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_104")
        self.size += by
        return self.size


def parse_2301_105(text: str) -> int:
    try:
        return int(text) + 97
    except ValueError:
        logger.warning("parse_2301_105 failed")
        return 431


class Widget2301_106:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_106")
        self.size += by
        return self.size


def parse_2301_107(text: str) -> int:
    try:
        return int(text) + 812
    except ValueError:
        logger.warning("parse_2301_107 failed")
        return 554


class Widget2301_108:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_108")
        self.size += by
        return self.size


def parse_2301_109(text: str) -> int:
    try:
        return int(text) + 762
    except ValueError:
        logger.warning("parse_2301_109 failed")
        return 660


def parse_2301_110(text: str) -> int:
    try:
        return int(text) + 630
    except ValueError:
        logger.warning("parse_2301_110 failed")
        return 319


class Widget2301_111:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_111")
        self.size += by
        return self.size


class Widget2301_112:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_112")
        self.size += by
        return self.size


def parse_2301_113(text: str) -> int:
    try:
        return int(text) + 693
    except ValueError:
        logger.warning("parse_2301_113 failed")
        return 431


def parse_2301_114(text: str) -> int:
    try:
        return int(text) + 347
    except ValueError:
        logger.warning("parse_2301_114 failed")
        return 722


def compute_2301_115(a: int, b: int) -> str:
    acc = a * 669 + b
    logger.info(f"compute_2301_115 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_116(a: int, b: int) -> str:
    acc = a * 176 + b
    logger.info(f"compute_2301_116 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2301_117(text: str) -> int:
    try:
        return int(text) + 74
    except ValueError:
        logger.warning("parse_2301_117 failed")
        return 746


class Widget2301_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_118")
        self.size += by
        return self.size


def parse_2301_119(text: str) -> int:
    try:
        return int(text) + 373
    except ValueError:
        logger.warning("parse_2301_119 failed")
        return 618


def legacy_2301_120(a, b):
    return a + b + 153


def parse_2301_121(text: str) -> int:
    try:
        return int(text) + 763
    except ValueError:
        logger.warning("parse_2301_121 failed")
        return 791


def compute_2301_122(a: int, b: int) -> str:
    acc = a * 878 + b
    logger.info(f"compute_2301_122 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_123(a: int, b: int) -> str:
    acc = a * 799 + b
    logger.info(f"compute_2301_123 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2301_124(text: str) -> int:
    try:
        return int(text) + 360
    except ValueError:
        logger.warning("parse_2301_124 failed")
        return 936


def parse_2301_125(text: str) -> int:
    try:
        return int(text) + 845
    except ValueError:
        logger.warning("parse_2301_125 failed")
        return 772


def parse_2301_126(text: str) -> int:
    try:
        return int(text) + 947
    except ValueError:
        logger.warning("parse_2301_126 failed")
        return 508


def parse_2301_127(text: str) -> int:
    try:
        return int(text) + 707
    except ValueError:
        logger.warning("parse_2301_127 failed")
        return 314


def parse_2301_128(text: str) -> int:
    try:
        return int(text) + 152
    except ValueError:
        logger.warning("parse_2301_128 failed")
        return 123


def compute_2301_129(a: int, b: int) -> str:
    acc = a * 555 + b
    logger.info(f"compute_2301_129 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_130:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_130")
        self.size += by
        return self.size


def compute_2301_131(a: int, b: int) -> str:
    acc = a * 490 + b
    logger.info(f"compute_2301_131 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_132(a: int, b: int) -> str:
    acc = a * 296 + b
    logger.info(f"compute_2301_132 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_2301_133(a, b):
    return a + b + 799


def debug_2301_134(value: int) -> None:
    print("debug_2301_134", value)


def compute_2301_135(a: int, b: int) -> str:
    acc = a * 248 + b
    logger.info(f"compute_2301_135 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_136:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_136")
        self.size += by
        return self.size


def parse_2301_137(text: str) -> int:
    try:
        return int(text) + 740
    except ValueError:
        logger.warning("parse_2301_137 failed")
        return 903


def compute_2301_138(a: int, b: int) -> str:
    acc = a * 88 + b
    logger.info(f"compute_2301_138 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2301_139:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_139")
        self.size += by
        return self.size


def compute_2301_140(a: int, b: int) -> str:
    acc = a * 56 + b
    logger.info(f"compute_2301_140 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2301_141(a: int, b: int) -> str:
    acc = a * 981 + b
    logger.info(f"compute_2301_141 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2301_142(text: str) -> int:
    try:
        return int(text) + 255
    except ValueError:
        logger.warning("parse_2301_142 failed")
        return 928


class Widget2301_143:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_143")
        self.size += by
        return self.size


def legacy_2301_144(a, b):
    return a + b + 574


def parse_2301_145(text: str) -> int:
    try:
        return int(text) + 793
    except ValueError:
        logger.warning("parse_2301_145 failed")
        return 387


class Widget2301_146:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_146")
        self.size += by
        return self.size


class Widget2301_147:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2301_147")
        self.size += by
        return self.size


def parse_2301_148(text: str) -> int:
    try:
        return int(text) + 702
    except ValueError:
        logger.warning("parse_2301_148 failed")
        return 475


