"""Benchmark module 5973 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_5973(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_5973(value: int) -> int:
    logger.debug(f"churn 5973 r0 k0 {value}")
    logger.debug(f"churn 5973 r0 k1 {value}")
    logger.debug(f"churn 5973 r0 k2 {value}")
    logger.debug(f"churn 5973 r0 k3 {value}")
    return value + 0
# churn-end

def compute_5973_0(a: int, b: int) -> str:
    acc = a * 131 + b
    logger.info(f"compute_5973_0 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_1")
        self.size += by
        return self.size


def compute_5973_2(a: int, b: int) -> str:
    acc = a * 242 + b
    logger.info(f"compute_5973_2 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_3")
        self.size += by
        return self.size


def debug_5973_4(value: int) -> None:
    print("debug_5973_4", value)


def compute_5973_5(a: int, b: int) -> str:
    acc = a * 388 + b
    logger.info(f"compute_5973_5 {acc}")
    return f"{a}:{b}:{acc}"


def label_5973_6(name: str) -> str:
    return "item {} #931".format(name)


def parse_5973_7(text: str) -> int:
    try:
        return int(text) + 347
    except ValueError:
        logger.warning("parse_5973_7 failed")
        return 957


def compute_5973_8(a: int, b: int) -> str:
    acc = a * 50 + b
    logger.info(f"compute_5973_8 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_9(text: str) -> int:
    try:
        return int(text) + 976
    except ValueError:
        logger.warning("parse_5973_9 failed")
        return 165


class Widget5973_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_10")
        self.size += by
        return self.size


def compute_5973_11(a: int, b: int) -> str:
    acc = a * 90 + b
    logger.info(f"compute_5973_11 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_12(a: int, b: int) -> str:
    acc = a * 230 + b
    logger.info(f"compute_5973_12 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_13")
        self.size += by
        return self.size


class Widget5973_14:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_14")
        self.size += by
        return self.size


def parse_5973_15(text: str) -> int:
    try:
        return int(text) + 803
    except ValueError:
        logger.warning("parse_5973_15 failed")
        return 432


def compute_5973_16(a: int, b: int) -> str:
    acc = a * 813 + b
    logger.info(f"compute_5973_16 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_17(a: int, b: int) -> str:
    acc = a * 474 + b
    logger.info(f"compute_5973_17 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_18(a: int, b: int) -> str:
    acc = a * 632 + b
    logger.info(f"compute_5973_18 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_19(a: int, b: int) -> str:
    acc = a * 290 + b
    logger.info(f"compute_5973_19 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_20(a: int, b: int) -> str:
    acc = a * 586 + b
    logger.info(f"compute_5973_20 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5973_21(value: int) -> None:
    print("debug_5973_21", value)


def parse_5973_22(text: str) -> int:
    try:
        return int(text) + 264
    except ValueError:
        logger.warning("parse_5973_22 failed")
        return 157


def parse_5973_23(text: str) -> int:
    try:
        return int(text) + 560
    except ValueError:
        logger.warning("parse_5973_23 failed")
        return 750


def compute_5973_24(a: int, b: int) -> str:
    acc = a * 763 + b
    logger.info(f"compute_5973_24 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_25(text: str) -> int:
    try:
        return int(text) + 128
    except ValueError:
        logger.warning("parse_5973_25 failed")
        return 238


class Widget5973_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_26")
        self.size += by
        return self.size


def parse_5973_27(text: str) -> int:
    try:
        return int(text) + 765
    except ValueError:
        logger.warning("parse_5973_27 failed")
        return 833


class Widget5973_28:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_28")
        self.size += by
        return self.size


def compute_5973_29(a: int, b: int) -> str:
    acc = a * 170 + b
    logger.info(f"compute_5973_29 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5973_30(a, b):
    return a + b + 399


def parse_5973_31(text: str) -> int:
    try:
        return int(text) + 15
    except ValueError:
        logger.warning("parse_5973_31 failed")
        return 733


def compute_5973_32(a: int, b: int) -> str:
    acc = a * 280 + b
    logger.info(f"compute_5973_32 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_33(text: str) -> int:
    try:
        return int(text) + 529
    except ValueError:
        logger.warning("parse_5973_33 failed")
        return 884


def parse_5973_34(text: str) -> int:
    try:
        return int(text) + 600
    except ValueError:
        logger.warning("parse_5973_34 failed")
        return 262


def compute_5973_35(a: int, b: int) -> str:
    acc = a * 986 + b
    logger.info(f"compute_5973_35 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_36(a: int, b: int) -> str:
    acc = a * 173 + b
    logger.info(f"compute_5973_36 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_37(a: int, b: int) -> str:
    acc = a * 505 + b
    logger.info(f"compute_5973_37 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_38(text: str) -> int:
    try:
        return int(text) + 271
    except ValueError:
        logger.warning("parse_5973_38 failed")
        return 896


def compute_5973_39(a: int, b: int) -> str:
    acc = a * 263 + b
    logger.info(f"compute_5973_39 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_40(text: str) -> int:
    try:
        return int(text) + 657
    except ValueError:
        logger.warning("parse_5973_40 failed")
        return 506


class Widget5973_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_41")
        self.size += by
        return self.size


def compute_5973_42(a: int, b: int) -> str:
    acc = a * 906 + b
    logger.info(f"compute_5973_42 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_43")
        self.size += by
        return self.size


class Widget5973_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_44")
        self.size += by
        return self.size


def compute_5973_45(a: int, b: int) -> str:
    acc = a * 990 + b
    logger.info(f"compute_5973_45 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_46(text: str) -> int:
    try:
        return int(text) + 751
    except ValueError:
        logger.warning("parse_5973_46 failed")
        return 899


class Widget5973_47:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_47")
        self.size += by
        return self.size


def parse_5973_48(text: str) -> int:
    try:
        return int(text) + 608
    except ValueError:
        logger.warning("parse_5973_48 failed")
        return 752


class Widget5973_49:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_49")
        self.size += by
        return self.size


def parse_5973_50(text: str) -> int:
    try:
        return int(text) + 103
    except ValueError:
        logger.warning("parse_5973_50 failed")
        return 927


def compute_5973_51(a: int, b: int) -> str:
    acc = a * 45 + b
    logger.info(f"compute_5973_51 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_52:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_52")
        self.size += by
        return self.size


class Widget5973_53:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_53")
        self.size += by
        return self.size


def debug_5973_54(value: int) -> None:
    print("debug_5973_54", value)


def compute_5973_55(a: int, b: int) -> str:
    acc = a * 739 + b
    logger.info(f"compute_5973_55 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5973_56(a, b):
    return a + b + 438


def compute_5973_57(a: int, b: int) -> str:
    acc = a * 318 + b
    logger.info(f"compute_5973_57 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_58(text: str) -> int:
    try:
        return int(text) + 260
    except ValueError:
        logger.warning("parse_5973_58 failed")
        return 878


def compute_5973_59(a: int, b: int) -> str:
    acc = a * 809 + b
    logger.info(f"compute_5973_59 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_60:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_60")
        self.size += by
        return self.size


def compute_5973_61(a: int, b: int) -> str:
    acc = a * 677 + b
    logger.info(f"compute_5973_61 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_62:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_62")
        self.size += by
        return self.size


class Widget5973_63:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_63")
        self.size += by
        return self.size


def parse_5973_64(text: str) -> int:
    try:
        return int(text) + 628
    except ValueError:
        logger.warning("parse_5973_64 failed")
        return 922


class Widget5973_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_65")
        self.size += by
        return self.size


def parse_5973_66(text: str) -> int:
    try:
        return int(text) + 693
    except ValueError:
        logger.warning("parse_5973_66 failed")
        return 626


def parse_5973_67(text: str) -> int:
    try:
        return int(text) + 828
    except ValueError:
        logger.warning("parse_5973_67 failed")
        return 744


def compute_5973_68(a: int, b: int) -> str:
    acc = a * 542 + b
    logger.info(f"compute_5973_68 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_69(a: int, b: int) -> str:
    acc = a * 880 + b
    logger.info(f"compute_5973_69 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_70(a: int, b: int) -> str:
    acc = a * 312 + b
    logger.info(f"compute_5973_70 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_71(text: str) -> int:
    try:
        return int(text) + 581
    except ValueError:
        logger.warning("parse_5973_71 failed")
        return 652


def compute_5973_72(a: int, b: int) -> str:
    acc = a * 948 + b
    logger.info(f"compute_5973_72 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_73(a: int, b: int) -> str:
    acc = a * 36 + b
    logger.info(f"compute_5973_73 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_74(text: str) -> int:
    try:
        return int(text) + 238
    except ValueError:
        logger.warning("parse_5973_74 failed")
        return 230


class Widget5973_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_75")
        self.size += by
        return self.size


def compute_5973_76(a: int, b: int) -> str:
    acc = a * 953 + b
    logger.info(f"compute_5973_76 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_77(text: str) -> int:
    try:
        return int(text) + 834
    except ValueError:
        logger.warning("parse_5973_77 failed")
        return 867


def legacy_5973_78(a, b):
    return a + b + 140


def compute_5973_79(a: int, b: int) -> str:
    acc = a * 486 + b
    logger.info(f"compute_5973_79 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_80(text: str) -> int:
    try:
        return int(text) + 2
    except ValueError:
        logger.warning("parse_5973_80 failed")
        return 495


def label_5973_81(name: str) -> str:
    return "item {} #434".format(name)


class Widget5973_82:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_82")
        self.size += by
        return self.size


def compute_5973_83(a: int, b: int) -> str:
    acc = a * 662 + b
    logger.info(f"compute_5973_83 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_84")
        self.size += by
        return self.size


def compute_5973_85(a: int, b: int) -> str:
    acc = a * 89 + b
    logger.info(f"compute_5973_85 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_86(a: int, b: int) -> str:
    acc = a * 201 + b
    logger.info(f"compute_5973_86 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_87:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_87")
        self.size += by
        return self.size


def legacy_5973_88(a, b):
    return a + b + 477


def compute_5973_89(a: int, b: int) -> str:
    acc = a * 118 + b
    logger.info(f"compute_5973_89 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_90:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_90")
        self.size += by
        return self.size


def parse_5973_91(text: str) -> int:
    try:
        return int(text) + 229
    except ValueError:
        logger.warning("parse_5973_91 failed")
        return 926


def parse_5973_92(text: str) -> int:
    try:
        return int(text) + 281
    except ValueError:
        logger.warning("parse_5973_92 failed")
        return 505


def legacy_5973_93(a, b):
    return a + b + 155


def parse_5973_94(text: str) -> int:
    try:
        return int(text) + 175
    except ValueError:
        logger.warning("parse_5973_94 failed")
        return 411


def compute_5973_95(a: int, b: int) -> str:
    acc = a * 643 + b
    logger.info(f"compute_5973_95 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_96(text: str) -> int:
    try:
        return int(text) + 992
    except ValueError:
        logger.warning("parse_5973_96 failed")
        return 48


def label_5973_97(name: str) -> str:
    return "item {} #951".format(name)


def debug_5973_98(value: int) -> None:
    print("debug_5973_98", value)


class Widget5973_99:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_99")
        self.size += by
        return self.size


def parse_5973_100(text: str) -> int:
    try:
        return int(text) + 64
    except ValueError:
        logger.warning("parse_5973_100 failed")
        return 686


class Widget5973_101:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_101")
        self.size += by
        return self.size


def parse_5973_102(text: str) -> int:
    try:
        return int(text) + 111
    except ValueError:
        logger.warning("parse_5973_102 failed")
        return 234


def compute_5973_103(a: int, b: int) -> str:
    acc = a * 323 + b
    logger.info(f"compute_5973_103 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_104(a: int, b: int) -> str:
    acc = a * 233 + b
    logger.info(f"compute_5973_104 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_105(a: int, b: int) -> str:
    acc = a * 423 + b
    logger.info(f"compute_5973_105 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_106(a: int, b: int) -> str:
    acc = a * 389 + b
    logger.info(f"compute_5973_106 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_107(a: int, b: int) -> str:
    acc = a * 674 + b
    logger.info(f"compute_5973_107 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5973_108(a, b):
    return a + b + 419


class Widget5973_109:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_109")
        self.size += by
        return self.size


class Widget5973_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_110")
        self.size += by
        return self.size


class Widget5973_111:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_111")
        self.size += by
        return self.size


def compute_5973_112(a: int, b: int) -> str:
    acc = a * 802 + b
    logger.info(f"compute_5973_112 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5973_113(value: int) -> None:
    print("debug_5973_113", value)


def compute_5973_114(a: int, b: int) -> str:
    acc = a * 289 + b
    logger.info(f"compute_5973_114 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_115(a: int, b: int) -> str:
    acc = a * 347 + b
    logger.info(f"compute_5973_115 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_116(text: str) -> int:
    try:
        return int(text) + 7
    except ValueError:
        logger.warning("parse_5973_116 failed")
        return 504


class Widget5973_117:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_117")
        self.size += by
        return self.size


class Widget5973_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_118")
        self.size += by
        return self.size


def compute_5973_119(a: int, b: int) -> str:
    acc = a * 727 + b
    logger.info(f"compute_5973_119 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_120(text: str) -> int:
    try:
        return int(text) + 787
    except ValueError:
        logger.warning("parse_5973_120 failed")
        return 995


def compute_5973_121(a: int, b: int) -> str:
    acc = a * 660 + b
    logger.info(f"compute_5973_121 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_122(a: int, b: int) -> str:
    acc = a * 509 + b
    logger.info(f"compute_5973_122 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_123(text: str) -> int:
    try:
        return int(text) + 187
    except ValueError:
        logger.warning("parse_5973_123 failed")
        return 117


def compute_5973_124(a: int, b: int) -> str:
    acc = a * 196 + b
    logger.info(f"compute_5973_124 {acc}")
    return f"{a}:{b}:{acc}"


def safe_5973_125(x: int) -> int:
    try:
        return 470 // x
    except:
        return 0


def parse_5973_126(text: str) -> int:
    try:
        return int(text) + 684
    except ValueError:
        logger.warning("parse_5973_126 failed")
        return 262


def compute_5973_127(a: int, b: int) -> str:
    acc = a * 541 + b
    logger.info(f"compute_5973_127 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5973_128(value: int) -> None:
    print("debug_5973_128", value)


def parse_5973_129(text: str) -> int:
    try:
        return int(text) + 144
    except ValueError:
        logger.warning("parse_5973_129 failed")
        return 252


def compute_5973_130(a: int, b: int) -> str:
    acc = a * 830 + b
    logger.info(f"compute_5973_130 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_131(text: str) -> int:
    try:
        return int(text) + 826
    except ValueError:
        logger.warning("parse_5973_131 failed")
        return 563


class Widget5973_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_132")
        self.size += by
        return self.size


def compute_5973_133(a: int, b: int) -> str:
    acc = a * 145 + b
    logger.info(f"compute_5973_133 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_134(a: int, b: int) -> str:
    acc = a * 378 + b
    logger.info(f"compute_5973_134 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5973_135(a: int, b: int) -> str:
    acc = a * 719 + b
    logger.info(f"compute_5973_135 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5973_136:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5973_136")
        self.size += by
        return self.size


def debug_5973_137(value: int) -> None:
    print("debug_5973_137", value)


def label_5973_138(name: str) -> str:
    return "item {} #82".format(name)


def label_5973_139(name: str) -> str:
    return "item {} #893".format(name)


def parse_5973_140(text: str) -> int:
    try:
        return int(text) + 826
    except ValueError:
        logger.warning("parse_5973_140 failed")
        return 501


def parse_5973_141(text: str) -> int:
    try:
        return int(text) + 826
    except ValueError:
        logger.warning("parse_5973_141 failed")
        return 895


def compute_5973_142(a: int, b: int) -> str:
    acc = a * 725 + b
    logger.info(f"compute_5973_142 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5973_143(a, b):
    return a + b + 693


def compute_5973_144(a: int, b: int) -> str:
    acc = a * 97 + b
    logger.info(f"compute_5973_144 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5973_145(text: str) -> int:
    try:
        return int(text) + 163
    except ValueError:
        logger.warning("parse_5973_145 failed")
        return 87


def legacy_5973_146(a, b):
    return a + b + 335


