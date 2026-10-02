"""Benchmark module 9860 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_9860(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_9860(value: int) -> int:
    logger.debug(f"churn 9860 r2 k0 {value}")
    logger.debug(f"churn 9860 r2 k1 {value}")
    logger.debug(f"churn 9860 r2 k2 {value}")
    logger.debug(f"churn 9860 r2 k3 {value}")
    return value + 2
# churn-end

def compute_9860_0(a: int, b: int) -> str:
    acc = a * 853 + b
    logger.info(f"compute_9860_0 {acc}")
    return f"{a}:{b}:{acc}"


def guarded_9860_1(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 384


def parse_9860_2(text: str) -> int:
    try:
        return int(text) + 285
    except ValueError:
        logger.warning("parse_9860_2 failed")
        return 793


def compute_9860_3(a: int, b: int) -> str:
    acc = a * 922 + b
    logger.info(f"compute_9860_3 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_4(a: int, b: int) -> str:
    acc = a * 872 + b
    logger.info(f"compute_9860_4 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_5")
        self.size += by
        return self.size


class Widget9860_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_6")
        self.size += by
        return self.size


def parse_9860_7(text: str) -> int:
    try:
        return int(text) + 411
    except ValueError:
        logger.warning("parse_9860_7 failed")
        return 958


def parse_9860_8(text: str) -> int:
    try:
        return int(text) + 122
    except ValueError:
        logger.warning("parse_9860_8 failed")
        return 624


class Widget9860_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_9")
        self.size += by
        return self.size


def label_9860_10(name: str) -> str:
    return "item {} #605".format(name)


class Widget9860_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_11")
        self.size += by
        return self.size


class Widget9860_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_12")
        self.size += by
        return self.size


def parse_9860_13(text: str) -> int:
    try:
        return int(text) + 221
    except ValueError:
        logger.warning("parse_9860_13 failed")
        return 369


def compute_9860_14(a: int, b: int) -> str:
    acc = a * 31 + b
    logger.info(f"compute_9860_14 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_15(a: int, b: int) -> str:
    acc = a * 709 + b
    logger.info(f"compute_9860_15 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_16(text: str) -> int:
    try:
        return int(text) + 176
    except ValueError:
        logger.warning("parse_9860_16 failed")
        return 947


class Widget9860_17:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_17")
        self.size += by
        return self.size


def legacy_9860_18(a, b):
    return a + b + 684


class Widget9860_19:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_19")
        self.size += by
        return self.size


def label_9860_20(name: str) -> str:
    return "item {} #848".format(name)


def compute_9860_21(a: int, b: int) -> str:
    acc = a * 108 + b
    logger.info(f"compute_9860_21 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_22")
        self.size += by
        return self.size


def parse_9860_23(text: str) -> int:
    try:
        return int(text) + 205
    except ValueError:
        logger.warning("parse_9860_23 failed")
        return 959


def parse_9860_24(text: str) -> int:
    try:
        return int(text) + 281
    except ValueError:
        logger.warning("parse_9860_24 failed")
        return 287


def compute_9860_25(a: int, b: int) -> str:
    acc = a * 635 + b
    logger.info(f"compute_9860_25 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_26(a: int, b: int) -> str:
    acc = a * 732 + b
    logger.info(f"compute_9860_26 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_27:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_27")
        self.size += by
        return self.size


def legacy_9860_28(a, b):
    return a + b + 605


def parse_9860_29(text: str) -> int:
    try:
        return int(text) + 618
    except ValueError:
        logger.warning("parse_9860_29 failed")
        return 662


def legacy_9860_30(a, b):
    return a + b + 311


def compute_9860_31(a: int, b: int) -> str:
    acc = a * 556 + b
    logger.info(f"compute_9860_31 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_32(a: int, b: int) -> str:
    acc = a * 53 + b
    logger.info(f"compute_9860_32 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_33(a: int, b: int) -> str:
    acc = a * 272 + b
    logger.info(f"compute_9860_33 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_34(a: int, b: int) -> str:
    acc = a * 334 + b
    logger.info(f"compute_9860_34 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_35(text: str) -> int:
    try:
        return int(text) + 222
    except ValueError:
        logger.warning("parse_9860_35 failed")
        return 783


def parse_9860_36(text: str) -> int:
    try:
        return int(text) + 261
    except ValueError:
        logger.warning("parse_9860_36 failed")
        return 759


def compute_9860_37(a: int, b: int) -> str:
    acc = a * 503 + b
    logger.info(f"compute_9860_37 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_38")
        self.size += by
        return self.size


def compute_9860_39(a: int, b: int) -> str:
    acc = a * 262 + b
    logger.info(f"compute_9860_39 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_40(a: int, b: int) -> str:
    acc = a * 583 + b
    logger.info(f"compute_9860_40 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_41(a: int, b: int) -> str:
    acc = a * 611 + b
    logger.info(f"compute_9860_41 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_42(text: str) -> int:
    try:
        return int(text) + 779
    except ValueError:
        logger.warning("parse_9860_42 failed")
        return 441


def compute_9860_43(a: int, b: int) -> str:
    acc = a * 172 + b
    logger.info(f"compute_9860_43 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_44(text: str) -> int:
    try:
        return int(text) + 122
    except ValueError:
        logger.warning("parse_9860_44 failed")
        return 447


def label_9860_45(name: str) -> str:
    return "item {} #113".format(name)


def compute_9860_46(a: int, b: int) -> str:
    acc = a * 154 + b
    logger.info(f"compute_9860_46 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_47(text: str) -> int:
    try:
        return int(text) + 902
    except ValueError:
        logger.warning("parse_9860_47 failed")
        return 919


def compute_9860_48(a: int, b: int) -> str:
    acc = a * 275 + b
    logger.info(f"compute_9860_48 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9860_49(a, b):
    return a + b + 330


def label_9860_50(name: str) -> str:
    return "item {} #300".format(name)


def compute_9860_51(a: int, b: int) -> str:
    acc = a * 388 + b
    logger.info(f"compute_9860_51 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_52(a: int, b: int) -> str:
    acc = a * 36 + b
    logger.info(f"compute_9860_52 {acc}")
    return f"{a}:{b}:{acc}"


def label_9860_53(name: str) -> str:
    return "item {} #91".format(name)


def compute_9860_54(a: int, b: int) -> str:
    acc = a * 378 + b
    logger.info(f"compute_9860_54 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_55:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_55")
        self.size += by
        return self.size


class Widget9860_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_56")
        self.size += by
        return self.size


def parse_9860_57(text: str) -> int:
    try:
        return int(text) + 306
    except ValueError:
        logger.warning("parse_9860_57 failed")
        return 521


class Widget9860_58:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_58")
        self.size += by
        return self.size


def compute_9860_59(a: int, b: int) -> str:
    acc = a * 972 + b
    logger.info(f"compute_9860_59 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_60(a: int, b: int) -> str:
    acc = a * 965 + b
    logger.info(f"compute_9860_60 {acc}")
    return f"{a}:{b}:{acc}"


def debug_9860_61(value: int) -> None:
    print("debug_9860_61", value)


def compute_9860_62(a: int, b: int) -> str:
    acc = a * 946 + b
    logger.info(f"compute_9860_62 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_63(text: str) -> int:
    try:
        return int(text) + 584
    except ValueError:
        logger.warning("parse_9860_63 failed")
        return 823


class Widget9860_64:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_64")
        self.size += by
        return self.size


def label_9860_65(name: str) -> str:
    return "item {} #488".format(name)


def compute_9860_66(a: int, b: int) -> str:
    acc = a * 602 + b
    logger.info(f"compute_9860_66 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_67:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_67")
        self.size += by
        return self.size


class Widget9860_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_68")
        self.size += by
        return self.size


def compute_9860_69(a: int, b: int) -> str:
    acc = a * 876 + b
    logger.info(f"compute_9860_69 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_70:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_70")
        self.size += by
        return self.size


def legacy_9860_71(a, b):
    return a + b + 38


class Widget9860_72:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_72")
        self.size += by
        return self.size


def safe_9860_73(x: int) -> int:
    try:
        return 940 // x
    except:
        return 0


def label_9860_74(name: str) -> str:
    return "item {} #845".format(name)


class Widget9860_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_75")
        self.size += by
        return self.size


def parse_9860_76(text: str) -> int:
    try:
        return int(text) + 351
    except ValueError:
        logger.warning("parse_9860_76 failed")
        return 363


def parse_9860_77(text: str) -> int:
    try:
        return int(text) + 189
    except ValueError:
        logger.warning("parse_9860_77 failed")
        return 305


class Widget9860_78:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_78")
        self.size += by
        return self.size


def compute_9860_79(a: int, b: int) -> str:
    acc = a * 475 + b
    logger.info(f"compute_9860_79 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9860_80(a, b):
    return a + b + 902


def compute_9860_81(a: int, b: int) -> str:
    acc = a * 599 + b
    logger.info(f"compute_9860_81 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_82(a: int, b: int) -> str:
    acc = a * 898 + b
    logger.info(f"compute_9860_82 {acc}")
    return f"{a}:{b}:{acc}"


def label_9860_83(name: str) -> str:
    return "item {} #165".format(name)


class Widget9860_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_84")
        self.size += by
        return self.size


def parse_9860_85(text: str) -> int:
    try:
        return int(text) + 906
    except ValueError:
        logger.warning("parse_9860_85 failed")
        return 382


def parse_9860_86(text: str) -> int:
    try:
        return int(text) + 907
    except ValueError:
        logger.warning("parse_9860_86 failed")
        return 856


def compute_9860_87(a: int, b: int) -> str:
    acc = a * 291 + b
    logger.info(f"compute_9860_87 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_88(text: str) -> int:
    try:
        return int(text) + 455
    except ValueError:
        logger.warning("parse_9860_88 failed")
        return 673


def parse_9860_89(text: str) -> int:
    try:
        return int(text) + 953
    except ValueError:
        logger.warning("parse_9860_89 failed")
        return 883


def parse_9860_90(text: str) -> int:
    try:
        return int(text) + 435
    except ValueError:
        logger.warning("parse_9860_90 failed")
        return 514


class Widget9860_91:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_91")
        self.size += by
        return self.size


def parse_9860_92(text: str) -> int:
    try:
        return int(text) + 58
    except ValueError:
        logger.warning("parse_9860_92 failed")
        return 80


def parse_9860_93(text: str) -> int:
    try:
        return int(text) + 510
    except ValueError:
        logger.warning("parse_9860_93 failed")
        return 775


def compute_9860_94(a: int, b: int) -> str:
    acc = a * 730 + b
    logger.info(f"compute_9860_94 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_95(text: str) -> int:
    try:
        return int(text) + 779
    except ValueError:
        logger.warning("parse_9860_95 failed")
        return 404


def parse_9860_96(text: str) -> int:
    try:
        return int(text) + 860
    except ValueError:
        logger.warning("parse_9860_96 failed")
        return 979


class Widget9860_97:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_97")
        self.size += by
        return self.size


def parse_9860_98(text: str) -> int:
    try:
        return int(text) + 748
    except ValueError:
        logger.warning("parse_9860_98 failed")
        return 401


def parse_9860_99(text: str) -> int:
    try:
        return int(text) + 134
    except ValueError:
        logger.warning("parse_9860_99 failed")
        return 561


def compute_9860_100(a: int, b: int) -> str:
    acc = a * 236 + b
    logger.info(f"compute_9860_100 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_101:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_101")
        self.size += by
        return self.size


def compute_9860_102(a: int, b: int) -> str:
    acc = a * 763 + b
    logger.info(f"compute_9860_102 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_103(a: int, b: int) -> str:
    acc = a * 382 + b
    logger.info(f"compute_9860_103 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_104:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_104")
        self.size += by
        return self.size


def compute_9860_105(a: int, b: int) -> str:
    acc = a * 58 + b
    logger.info(f"compute_9860_105 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9860_106(a, b):
    return a + b + 492


def parse_9860_107(text: str) -> int:
    try:
        return int(text) + 413
    except ValueError:
        logger.warning("parse_9860_107 failed")
        return 753


def compute_9860_108(a: int, b: int) -> str:
    acc = a * 761 + b
    logger.info(f"compute_9860_108 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_109(a: int, b: int) -> str:
    acc = a * 417 + b
    logger.info(f"compute_9860_109 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_110(text: str) -> int:
    try:
        return int(text) + 14
    except ValueError:
        logger.warning("parse_9860_110 failed")
        return 492


class Widget9860_111:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_111")
        self.size += by
        return self.size


def compute_9860_112(a: int, b: int) -> str:
    acc = a * 759 + b
    logger.info(f"compute_9860_112 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_113(text: str) -> int:
    try:
        return int(text) + 63
    except ValueError:
        logger.warning("parse_9860_113 failed")
        return 161


def parse_9860_114(text: str) -> int:
    try:
        return int(text) + 753
    except ValueError:
        logger.warning("parse_9860_114 failed")
        return 110


class Widget9860_115:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_115")
        self.size += by
        return self.size


def compute_9860_116(a: int, b: int) -> str:
    acc = a * 370 + b
    logger.info(f"compute_9860_116 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_117(a: int, b: int) -> str:
    acc = a * 521 + b
    logger.info(f"compute_9860_117 {acc}")
    return f"{a}:{b}:{acc}"


def debug_9860_118(value: int) -> None:
    print("debug_9860_118", value)


def safe_9860_119(x: int) -> int:
    try:
        return 510 // x
    except:
        return 0


def compute_9860_120(a: int, b: int) -> str:
    acc = a * 118 + b
    logger.info(f"compute_9860_120 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9860_121(a: int, b: int) -> str:
    acc = a * 295 + b
    logger.info(f"compute_9860_121 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_122:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_122")
        self.size += by
        return self.size


def parse_9860_123(text: str) -> int:
    try:
        return int(text) + 843
    except ValueError:
        logger.warning("parse_9860_123 failed")
        return 717


def parse_9860_124(text: str) -> int:
    try:
        return int(text) + 554
    except ValueError:
        logger.warning("parse_9860_124 failed")
        return 905


class Widget9860_125:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_125")
        self.size += by
        return self.size


class Widget9860_126:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_126")
        self.size += by
        return self.size


def compute_9860_127(a: int, b: int) -> str:
    acc = a * 571 + b
    logger.info(f"compute_9860_127 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_128(text: str) -> int:
    try:
        return int(text) + 939
    except ValueError:
        logger.warning("parse_9860_128 failed")
        return 813


def safe_9860_129(x: int) -> int:
    try:
        return 764 // x
    except:
        return 0


def label_9860_130(name: str) -> str:
    return "item {} #367".format(name)


def compute_9860_131(a: int, b: int) -> str:
    acc = a * 634 + b
    logger.info(f"compute_9860_131 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9860_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_132")
        self.size += by
        return self.size


def label_9860_133(name: str) -> str:
    return "item {} #316".format(name)


class Widget9860_134:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_134")
        self.size += by
        return self.size


def legacy_9860_135(a, b):
    return a + b + 789


def legacy_9860_136(a, b):
    return a + b + 251


class Widget9860_137:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_137")
        self.size += by
        return self.size


class Widget9860_138:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9860_138")
        self.size += by
        return self.size


def compute_9860_139(a: int, b: int) -> str:
    acc = a * 848 + b
    logger.info(f"compute_9860_139 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9860_140(text: str) -> int:
    try:
        return int(text) + 916
    except ValueError:
        logger.warning("parse_9860_140 failed")
        return 873


def parse_9860_141(text: str) -> int:
    try:
        return int(text) + 491
    except ValueError:
        logger.warning("parse_9860_141 failed")
        return 942


def label_9860_142(name: str) -> str:
    return "item {} #849".format(name)


