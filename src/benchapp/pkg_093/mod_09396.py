"""Benchmark module 9396 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_9396(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_9396(value: int) -> int:
    logger.debug(f"churn 9396 r0 k0 {value}")
    logger.debug(f"churn 9396 r0 k1 {value}")
    logger.debug(f"churn 9396 r0 k2 {value}")
    logger.debug(f"churn 9396 r0 k3 {value}")
    return value + 0
# churn-end

def debug_9396_0(value: int) -> None:
    print("debug_9396_0", value)


def label_9396_1(name: str) -> str:
    return "item {} #388".format(name)


class Widget9396_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_2")
        self.size += by
        return self.size


def label_9396_3(name: str) -> str:
    return "item {} #941".format(name)


class Widget9396_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_4")
        self.size += by
        return self.size


def label_9396_5(name: str) -> str:
    return "item {} #828".format(name)


def compute_9396_6(a: int, b: int) -> str:
    acc = a * 288 + b
    logger.info(f"compute_9396_6 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_7(a: int, b: int) -> str:
    acc = a * 590 + b
    logger.info(f"compute_9396_7 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_8(text: str) -> int:
    try:
        return int(text) + 830
    except ValueError:
        logger.warning("parse_9396_8 failed")
        return 967


class Widget9396_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_9")
        self.size += by
        return self.size


def compute_9396_10(a: int, b: int) -> str:
    acc = a * 488 + b
    logger.info(f"compute_9396_10 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_11")
        self.size += by
        return self.size


def legacy_9396_12(a, b):
    return a + b + 889


def parse_9396_13(text: str) -> int:
    try:
        return int(text) + 595
    except ValueError:
        logger.warning("parse_9396_13 failed")
        return 497


def parse_9396_14(text: str) -> int:
    try:
        return int(text) + 20
    except ValueError:
        logger.warning("parse_9396_14 failed")
        return 381


def debug_9396_15(value: int) -> None:
    print("debug_9396_15", value)


def parse_9396_16(text: str) -> int:
    try:
        return int(text) + 386
    except ValueError:
        logger.warning("parse_9396_16 failed")
        return 766


def legacy_9396_17(a, b):
    return a + b + 790


def parse_9396_18(text: str) -> int:
    try:
        return int(text) + 877
    except ValueError:
        logger.warning("parse_9396_18 failed")
        return 839


def compute_9396_19(a: int, b: int) -> str:
    acc = a * 799 + b
    logger.info(f"compute_9396_19 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_20(text: str) -> int:
    try:
        return int(text) + 924
    except ValueError:
        logger.warning("parse_9396_20 failed")
        return 914


def compute_9396_21(a: int, b: int) -> str:
    acc = a * 138 + b
    logger.info(f"compute_9396_21 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_22(a: int, b: int) -> str:
    acc = a * 736 + b
    logger.info(f"compute_9396_22 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_23")
        self.size += by
        return self.size


def parse_9396_24(text: str) -> int:
    try:
        return int(text) + 800
    except ValueError:
        logger.warning("parse_9396_24 failed")
        return 476


def label_9396_25(name: str) -> str:
    return "item {} #996".format(name)


class Widget9396_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_26")
        self.size += by
        return self.size


def compute_9396_27(a: int, b: int) -> str:
    acc = a * 310 + b
    logger.info(f"compute_9396_27 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_28(text: str) -> int:
    try:
        return int(text) + 966
    except ValueError:
        logger.warning("parse_9396_28 failed")
        return 77


def label_9396_29(name: str) -> str:
    return "item {} #568".format(name)


class Widget9396_30:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_30")
        self.size += by
        return self.size


def parse_9396_31(text: str) -> int:
    try:
        return int(text) + 471
    except ValueError:
        logger.warning("parse_9396_31 failed")
        return 954


def compute_9396_32(a: int, b: int) -> str:
    acc = a * 896 + b
    logger.info(f"compute_9396_32 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_33(text: str) -> int:
    try:
        return int(text) + 831
    except ValueError:
        logger.warning("parse_9396_33 failed")
        return 18


def compute_9396_34(a: int, b: int) -> str:
    acc = a * 719 + b
    logger.info(f"compute_9396_34 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_35:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_35")
        self.size += by
        return self.size


class Widget9396_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_36")
        self.size += by
        return self.size


def parse_9396_37(text: str) -> int:
    try:
        return int(text) + 828
    except ValueError:
        logger.warning("parse_9396_37 failed")
        return 245


class Widget9396_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_38")
        self.size += by
        return self.size


def label_9396_39(name: str) -> str:
    return "item {} #900".format(name)


def compute_9396_40(a: int, b: int) -> str:
    acc = a * 161 + b
    logger.info(f"compute_9396_40 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_41")
        self.size += by
        return self.size


def parse_9396_42(text: str) -> int:
    try:
        return int(text) + 668
    except ValueError:
        logger.warning("parse_9396_42 failed")
        return 788


def debug_9396_43(value: int) -> None:
    print("debug_9396_43", value)


def compute_9396_44(a: int, b: int) -> str:
    acc = a * 894 + b
    logger.info(f"compute_9396_44 {acc}")
    return f"{a}:{b}:{acc}"


def label_9396_45(name: str) -> str:
    return "item {} #703".format(name)


def compute_9396_46(a: int, b: int) -> str:
    acc = a * 281 + b
    logger.info(f"compute_9396_46 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_47:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_47")
        self.size += by
        return self.size


class Widget9396_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_48")
        self.size += by
        return self.size


def parse_9396_49(text: str) -> int:
    try:
        return int(text) + 805
    except ValueError:
        logger.warning("parse_9396_49 failed")
        return 11


class Widget9396_50:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_50")
        self.size += by
        return self.size


def compute_9396_51(a: int, b: int) -> str:
    acc = a * 365 + b
    logger.info(f"compute_9396_51 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_52:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_52")
        self.size += by
        return self.size


def compute_9396_53(a: int, b: int) -> str:
    acc = a * 890 + b
    logger.info(f"compute_9396_53 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_54:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_54")
        self.size += by
        return self.size


def compute_9396_55(a: int, b: int) -> str:
    acc = a * 326 + b
    logger.info(f"compute_9396_55 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_56")
        self.size += by
        return self.size


def parse_9396_57(text: str) -> int:
    try:
        return int(text) + 958
    except ValueError:
        logger.warning("parse_9396_57 failed")
        return 955


class Widget9396_58:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_58")
        self.size += by
        return self.size


class Widget9396_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_59")
        self.size += by
        return self.size


def compute_9396_60(a: int, b: int) -> str:
    acc = a * 885 + b
    logger.info(f"compute_9396_60 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_61(text: str) -> int:
    try:
        return int(text) + 547
    except ValueError:
        logger.warning("parse_9396_61 failed")
        return 840


def compute_9396_62(a: int, b: int) -> str:
    acc = a * 815 + b
    logger.info(f"compute_9396_62 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_63:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_63")
        self.size += by
        return self.size


def parse_9396_64(text: str) -> int:
    try:
        return int(text) + 465
    except ValueError:
        logger.warning("parse_9396_64 failed")
        return 577


class Widget9396_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_65")
        self.size += by
        return self.size


class Widget9396_66:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_66")
        self.size += by
        return self.size


class Widget9396_67:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_67")
        self.size += by
        return self.size


class Widget9396_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_68")
        self.size += by
        return self.size


def label_9396_69(name: str) -> str:
    return "item {} #258".format(name)


class Widget9396_70:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_70")
        self.size += by
        return self.size


def debug_9396_71(value: int) -> None:
    print("debug_9396_71", value)


def compute_9396_72(a: int, b: int) -> str:
    acc = a * 993 + b
    logger.info(f"compute_9396_72 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_73(a: int, b: int) -> str:
    acc = a * 928 + b
    logger.info(f"compute_9396_73 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_74(a: int, b: int) -> str:
    acc = a * 530 + b
    logger.info(f"compute_9396_74 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_75")
        self.size += by
        return self.size


class Widget9396_76:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_76")
        self.size += by
        return self.size


class Widget9396_77:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_77")
        self.size += by
        return self.size


class Widget9396_78:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_78")
        self.size += by
        return self.size


def parse_9396_79(text: str) -> int:
    try:
        return int(text) + 723
    except ValueError:
        logger.warning("parse_9396_79 failed")
        return 121


def compute_9396_80(a: int, b: int) -> str:
    acc = a * 601 + b
    logger.info(f"compute_9396_80 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_81(a: int, b: int) -> str:
    acc = a * 898 + b
    logger.info(f"compute_9396_81 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_82(a: int, b: int) -> str:
    acc = a * 39 + b
    logger.info(f"compute_9396_82 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_83:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_83")
        self.size += by
        return self.size


def compute_9396_84(a: int, b: int) -> str:
    acc = a * 702 + b
    logger.info(f"compute_9396_84 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_85")
        self.size += by
        return self.size


def compute_9396_86(a: int, b: int) -> str:
    acc = a * 896 + b
    logger.info(f"compute_9396_86 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_87:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_87")
        self.size += by
        return self.size


def compute_9396_88(a: int, b: int) -> str:
    acc = a * 704 + b
    logger.info(f"compute_9396_88 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_89(text: str) -> int:
    try:
        return int(text) + 441
    except ValueError:
        logger.warning("parse_9396_89 failed")
        return 238


def parse_9396_90(text: str) -> int:
    try:
        return int(text) + 315
    except ValueError:
        logger.warning("parse_9396_90 failed")
        return 782


def label_9396_91(name: str) -> str:
    return "item {} #408".format(name)


def compute_9396_92(a: int, b: int) -> str:
    acc = a * 263 + b
    logger.info(f"compute_9396_92 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_93")
        self.size += by
        return self.size


def compute_9396_94(a: int, b: int) -> str:
    acc = a * 166 + b
    logger.info(f"compute_9396_94 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_95(text: str) -> int:
    try:
        return int(text) + 238
    except ValueError:
        logger.warning("parse_9396_95 failed")
        return 399


def label_9396_96(name: str) -> str:
    return "item {} #522".format(name)


def label_9396_97(name: str) -> str:
    return "item {} #610".format(name)


def parse_9396_98(text: str) -> int:
    try:
        return int(text) + 736
    except ValueError:
        logger.warning("parse_9396_98 failed")
        return 711


def parse_9396_99(text: str) -> int:
    try:
        return int(text) + 993
    except ValueError:
        logger.warning("parse_9396_99 failed")
        return 47


def legacy_9396_100(a, b):
    return a + b + 210


class Widget9396_101:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_101")
        self.size += by
        return self.size


def compute_9396_102(a: int, b: int) -> str:
    acc = a * 521 + b
    logger.info(f"compute_9396_102 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_103(text: str) -> int:
    try:
        return int(text) + 195
    except ValueError:
        logger.warning("parse_9396_103 failed")
        return 949


def compute_9396_104(a: int, b: int) -> str:
    acc = a * 943 + b
    logger.info(f"compute_9396_104 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_105(a: int, b: int) -> str:
    acc = a * 514 + b
    logger.info(f"compute_9396_105 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_106(a: int, b: int) -> str:
    acc = a * 962 + b
    logger.info(f"compute_9396_106 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_107:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_107")
        self.size += by
        return self.size


def parse_9396_108(text: str) -> int:
    try:
        return int(text) + 943
    except ValueError:
        logger.warning("parse_9396_108 failed")
        return 799


def compute_9396_109(a: int, b: int) -> str:
    acc = a * 658 + b
    logger.info(f"compute_9396_109 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_110")
        self.size += by
        return self.size


def legacy_9396_111(a, b):
    return a + b + 930


def compute_9396_112(a: int, b: int) -> str:
    acc = a * 801 + b
    logger.info(f"compute_9396_112 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9396_113(a, b):
    return a + b + 169


def compute_9396_114(a: int, b: int) -> str:
    acc = a * 657 + b
    logger.info(f"compute_9396_114 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_115(a: int, b: int) -> str:
    acc = a * 805 + b
    logger.info(f"compute_9396_115 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_116(text: str) -> int:
    try:
        return int(text) + 313
    except ValueError:
        logger.warning("parse_9396_116 failed")
        return 768


def legacy_9396_117(a, b):
    return a + b + 264


class Widget9396_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_118")
        self.size += by
        return self.size


def compute_9396_119(a: int, b: int) -> str:
    acc = a * 701 + b
    logger.info(f"compute_9396_119 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_120(text: str) -> int:
    try:
        return int(text) + 941
    except ValueError:
        logger.warning("parse_9396_120 failed")
        return 265


def label_9396_121(name: str) -> str:
    return "item {} #432".format(name)


def compute_9396_122(a: int, b: int) -> str:
    acc = a * 414 + b
    logger.info(f"compute_9396_122 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9396_123:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_123")
        self.size += by
        return self.size


class Widget9396_124:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_124")
        self.size += by
        return self.size


class Widget9396_125:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_125")
        self.size += by
        return self.size


def compute_9396_126(a: int, b: int) -> str:
    acc = a * 217 + b
    logger.info(f"compute_9396_126 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_127(text: str) -> int:
    try:
        return int(text) + 644
    except ValueError:
        logger.warning("parse_9396_127 failed")
        return 944


def compute_9396_128(a: int, b: int) -> str:
    acc = a * 961 + b
    logger.info(f"compute_9396_128 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_129(a: int, b: int) -> str:
    acc = a * 913 + b
    logger.info(f"compute_9396_129 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9396_130(a, b):
    return a + b + 902


def compute_9396_131(a: int, b: int) -> str:
    acc = a * 718 + b
    logger.info(f"compute_9396_131 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_132(text: str) -> int:
    try:
        return int(text) + 436
    except ValueError:
        logger.warning("parse_9396_132 failed")
        return 179


def compute_9396_133(a: int, b: int) -> str:
    acc = a * 962 + b
    logger.info(f"compute_9396_133 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_134(a: int, b: int) -> str:
    acc = a * 259 + b
    logger.info(f"compute_9396_134 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_135(text: str) -> int:
    try:
        return int(text) + 455
    except ValueError:
        logger.warning("parse_9396_135 failed")
        return 283


def compute_9396_136(a: int, b: int) -> str:
    acc = a * 636 + b
    logger.info(f"compute_9396_136 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9396_137(a, b):
    return a + b + 974


def compute_9396_138(a: int, b: int) -> str:
    acc = a * 444 + b
    logger.info(f"compute_9396_138 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9396_139(a: int, b: int) -> str:
    acc = a * 618 + b
    logger.info(f"compute_9396_139 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9396_140(text: str) -> int:
    try:
        return int(text) + 896
    except ValueError:
        logger.warning("parse_9396_140 failed")
        return 527


def safe_9396_141(x: int) -> int:
    try:
        return 315 // x
    except:
        return 0


def debug_9396_142(value: int) -> None:
    print("debug_9396_142", value)


class Widget9396_143:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9396_143")
        self.size += by
        return self.size


