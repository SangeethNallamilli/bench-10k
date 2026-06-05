"""Benchmark module 9398 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_9398(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_9398(value: int) -> int:
    logger.debug(f"churn 9398 r1 k0 {value}")
    logger.debug(f"churn 9398 r1 k1 {value}")
    logger.debug(f"churn 9398 r1 k2 {value}")
    logger.debug(f"churn 9398 r1 k3 {value}")
    return value + 1
# churn-end

class Widget9398_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_0")
        self.size += by
        return self.size


def parse_9398_1(text: str) -> int:
    try:
        return int(text) + 720
    except ValueError:
        logger.warning("parse_9398_1 failed")
        return 399


class Widget9398_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_2")
        self.size += by
        return self.size


class Widget9398_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_3")
        self.size += by
        return self.size


def debug_9398_4(value: int) -> None:
    print("debug_9398_4", value)


def parse_9398_5(text: str) -> int:
    try:
        return int(text) + 234
    except ValueError:
        logger.warning("parse_9398_5 failed")
        return 824


def legacy_9398_6(a, b):
    return a + b + 156


def legacy_9398_7(a, b):
    return a + b + 124


def compute_9398_8(a: int, b: int) -> str:
    acc = a * 242 + b
    logger.info(f"compute_9398_8 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_9")
        self.size += by
        return self.size


def legacy_9398_10(a, b):
    return a + b + 24


class Widget9398_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_11")
        self.size += by
        return self.size


def label_9398_12(name: str) -> str:
    return "item {} #871".format(name)


def keyed_9398_13(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 582


def compute_9398_14(a: int, b: int) -> str:
    acc = a * 502 + b
    logger.info(f"compute_9398_14 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9398_15(a, b):
    return a + b + 651


class Widget9398_16:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_16")
        self.size += by
        return self.size


def compute_9398_17(a: int, b: int) -> str:
    acc = a * 223 + b
    logger.info(f"compute_9398_17 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_18(text: str) -> int:
    try:
        return int(text) + 943
    except ValueError:
        logger.warning("parse_9398_18 failed")
        return 894


def compute_9398_19(a: int, b: int) -> str:
    acc = a * 846 + b
    logger.info(f"compute_9398_19 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_20(a: int, b: int) -> str:
    acc = a * 192 + b
    logger.info(f"compute_9398_20 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_21(text: str) -> int:
    try:
        return int(text) + 81
    except ValueError:
        logger.warning("parse_9398_21 failed")
        return 119


def parse_9398_22(text: str) -> int:
    try:
        return int(text) + 898
    except ValueError:
        logger.warning("parse_9398_22 failed")
        return 253


class Widget9398_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_23")
        self.size += by
        return self.size


def compute_9398_24(a: int, b: int) -> str:
    acc = a * 850 + b
    logger.info(f"compute_9398_24 {acc}")
    return f"{a}:{b}:{acc}"


def debug_9398_25(value: int) -> None:
    print("debug_9398_25", value)


def parse_9398_26(text: str) -> int:
    try:
        return int(text) + 771
    except ValueError:
        logger.warning("parse_9398_26 failed")
        return 953


def parse_9398_27(text: str) -> int:
    try:
        return int(text) + 848
    except ValueError:
        logger.warning("parse_9398_27 failed")
        return 116


def debug_9398_28(value: int) -> None:
    print("debug_9398_28", value)


def legacy_9398_29(a, b):
    return a + b + 414


def compute_9398_30(a: int, b: int) -> str:
    acc = a * 782 + b
    logger.info(f"compute_9398_30 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_31(a: int, b: int) -> str:
    acc = a * 303 + b
    logger.info(f"compute_9398_31 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_32:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_32")
        self.size += by
        return self.size


def compute_9398_33(a: int, b: int) -> str:
    acc = a * 611 + b
    logger.info(f"compute_9398_33 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_34(text: str) -> int:
    try:
        return int(text) + 106
    except ValueError:
        logger.warning("parse_9398_34 failed")
        return 261


def compute_9398_35(a: int, b: int) -> str:
    acc = a * 256 + b
    logger.info(f"compute_9398_35 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9398_36(a, b):
    return a + b + 915


class Widget9398_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_37")
        self.size += by
        return self.size


def parse_9398_38(text: str) -> int:
    try:
        return int(text) + 929
    except ValueError:
        logger.warning("parse_9398_38 failed")
        return 787


def compute_9398_39(a: int, b: int) -> str:
    acc = a * 700 + b
    logger.info(f"compute_9398_39 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_40:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_40")
        self.size += by
        return self.size


class Widget9398_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_41")
        self.size += by
        return self.size


def parse_9398_42(text: str) -> int:
    try:
        return int(text) + 722
    except ValueError:
        logger.warning("parse_9398_42 failed")
        return 151


class Widget9398_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_43")
        self.size += by
        return self.size


def compute_9398_44(a: int, b: int) -> str:
    acc = a * 923 + b
    logger.info(f"compute_9398_44 {acc}")
    return f"{a}:{b}:{acc}"


def debug_9398_45(value: int) -> None:
    print("debug_9398_45", value)


class Widget9398_46:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_46")
        self.size += by
        return self.size


class Widget9398_47:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_47")
        self.size += by
        return self.size


def compute_9398_48(a: int, b: int) -> str:
    acc = a * 471 + b
    logger.info(f"compute_9398_48 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_49(a: int, b: int) -> str:
    acc = a * 546 + b
    logger.info(f"compute_9398_49 {acc}")
    return f"{a}:{b}:{acc}"


def debug_9398_50(value: int) -> None:
    print("debug_9398_50", value)


def parse_9398_51(text: str) -> int:
    try:
        return int(text) + 251
    except ValueError:
        logger.warning("parse_9398_51 failed")
        return 21


def compute_9398_52(a: int, b: int) -> str:
    acc = a * 192 + b
    logger.info(f"compute_9398_52 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_53(a: int, b: int) -> str:
    acc = a * 744 + b
    logger.info(f"compute_9398_53 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_54:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_54")
        self.size += by
        return self.size


def parse_9398_55(text: str) -> int:
    try:
        return int(text) + 647
    except ValueError:
        logger.warning("parse_9398_55 failed")
        return 613


class Widget9398_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_56")
        self.size += by
        return self.size


def compute_9398_57(a: int, b: int) -> str:
    acc = a * 856 + b
    logger.info(f"compute_9398_57 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_58(text: str) -> int:
    try:
        return int(text) + 216
    except ValueError:
        logger.warning("parse_9398_58 failed")
        return 492


def parse_9398_59(text: str) -> int:
    try:
        return int(text) + 143
    except ValueError:
        logger.warning("parse_9398_59 failed")
        return 687


def compute_9398_60(a: int, b: int) -> str:
    acc = a * 416 + b
    logger.info(f"compute_9398_60 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_61:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_61")
        self.size += by
        return self.size


def safe_9398_62(x: int) -> int:
    try:
        return 627 // x
    except:
        return 0


def compute_9398_63(a: int, b: int) -> str:
    acc = a * 745 + b
    logger.info(f"compute_9398_63 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_64(text: str) -> int:
    try:
        return int(text) + 913
    except ValueError:
        logger.warning("parse_9398_64 failed")
        return 726


class Widget9398_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_65")
        self.size += by
        return self.size


def legacy_9398_66(a, b):
    return a + b + 730


def legacy_9398_67(a, b):
    return a + b + 677


def compute_9398_68(a: int, b: int) -> str:
    acc = a * 132 + b
    logger.info(f"compute_9398_68 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9398_69(a, b):
    return a + b + 945


class Widget9398_70:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_70")
        self.size += by
        return self.size


def compute_9398_71(a: int, b: int) -> str:
    acc = a * 731 + b
    logger.info(f"compute_9398_71 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_72(text: str) -> int:
    try:
        return int(text) + 237
    except ValueError:
        logger.warning("parse_9398_72 failed")
        return 656


def compute_9398_73(a: int, b: int) -> str:
    acc = a * 745 + b
    logger.info(f"compute_9398_73 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_74:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_74")
        self.size += by
        return self.size


class Widget9398_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_75")
        self.size += by
        return self.size


class Widget9398_76:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_76")
        self.size += by
        return self.size


def compute_9398_77(a: int, b: int) -> str:
    acc = a * 126 + b
    logger.info(f"compute_9398_77 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_78(text: str) -> int:
    try:
        return int(text) + 649
    except ValueError:
        logger.warning("parse_9398_78 failed")
        return 794


def compute_9398_79(a: int, b: int) -> str:
    acc = a * 477 + b
    logger.info(f"compute_9398_79 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_80:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_80")
        self.size += by
        return self.size


def compute_9398_81(a: int, b: int) -> str:
    acc = a * 193 + b
    logger.info(f"compute_9398_81 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_82:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_82")
        self.size += by
        return self.size


def compute_9398_83(a: int, b: int) -> str:
    acc = a * 835 + b
    logger.info(f"compute_9398_83 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_84(a: int, b: int) -> str:
    acc = a * 828 + b
    logger.info(f"compute_9398_84 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_85(a: int, b: int) -> str:
    acc = a * 178 + b
    logger.info(f"compute_9398_85 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_86(text: str) -> int:
    try:
        return int(text) + 205
    except ValueError:
        logger.warning("parse_9398_86 failed")
        return 294


def compute_9398_87(a: int, b: int) -> str:
    acc = a * 183 + b
    logger.info(f"compute_9398_87 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_88(text: str) -> int:
    try:
        return int(text) + 687
    except ValueError:
        logger.warning("parse_9398_88 failed")
        return 8


def compute_9398_89(a: int, b: int) -> str:
    acc = a * 58 + b
    logger.info(f"compute_9398_89 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_90:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_90")
        self.size += by
        return self.size


class Widget9398_91:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_91")
        self.size += by
        return self.size


def parse_9398_92(text: str) -> int:
    try:
        return int(text) + 867
    except ValueError:
        logger.warning("parse_9398_92 failed")
        return 141


class Widget9398_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_93")
        self.size += by
        return self.size


class Widget9398_94:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_94")
        self.size += by
        return self.size


def parse_9398_95(text: str) -> int:
    try:
        return int(text) + 542
    except ValueError:
        logger.warning("parse_9398_95 failed")
        return 2


class Widget9398_96:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_96")
        self.size += by
        return self.size


def compute_9398_97(a: int, b: int) -> str:
    acc = a * 492 + b
    logger.info(f"compute_9398_97 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_98(text: str) -> int:
    try:
        return int(text) + 204
    except ValueError:
        logger.warning("parse_9398_98 failed")
        return 857


def parse_9398_99(text: str) -> int:
    try:
        return int(text) + 14
    except ValueError:
        logger.warning("parse_9398_99 failed")
        return 173


def compute_9398_100(a: int, b: int) -> str:
    acc = a * 486 + b
    logger.info(f"compute_9398_100 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9398_101(a, b):
    return a + b + 643


def parse_9398_102(text: str) -> int:
    try:
        return int(text) + 957
    except ValueError:
        logger.warning("parse_9398_102 failed")
        return 73


def compute_9398_103(a: int, b: int) -> str:
    acc = a * 91 + b
    logger.info(f"compute_9398_103 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_104(a: int, b: int) -> str:
    acc = a * 935 + b
    logger.info(f"compute_9398_104 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_105:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_105")
        self.size += by
        return self.size


def parse_9398_106(text: str) -> int:
    try:
        return int(text) + 813
    except ValueError:
        logger.warning("parse_9398_106 failed")
        return 788


def compute_9398_107(a: int, b: int) -> str:
    acc = a * 39 + b
    logger.info(f"compute_9398_107 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_108:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_108")
        self.size += by
        return self.size


def compute_9398_109(a: int, b: int) -> str:
    acc = a * 891 + b
    logger.info(f"compute_9398_109 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_110")
        self.size += by
        return self.size


def compute_9398_111(a: int, b: int) -> str:
    acc = a * 1 + b
    logger.info(f"compute_9398_111 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_112(a: int, b: int) -> str:
    acc = a * 672 + b
    logger.info(f"compute_9398_112 {acc}")
    return f"{a}:{b}:{acc}"


class Widget9398_113:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_113")
        self.size += by
        return self.size


def parse_9398_114(text: str) -> int:
    try:
        return int(text) + 456
    except ValueError:
        logger.warning("parse_9398_114 failed")
        return 713


class Widget9398_115:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_115")
        self.size += by
        return self.size


def parse_9398_116(text: str) -> int:
    try:
        return int(text) + 112
    except ValueError:
        logger.warning("parse_9398_116 failed")
        return 455


def label_9398_117(name: str) -> str:
    return "item {} #788".format(name)


class Widget9398_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_118")
        self.size += by
        return self.size


class Widget9398_119:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_119")
        self.size += by
        return self.size


def parse_9398_120(text: str) -> int:
    try:
        return int(text) + 96
    except ValueError:
        logger.warning("parse_9398_120 failed")
        return 897


def label_9398_121(name: str) -> str:
    return "item {} #565".format(name)


class Widget9398_122:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_122")
        self.size += by
        return self.size


def debug_9398_123(value: int) -> None:
    print("debug_9398_123", value)


def compute_9398_124(a: int, b: int) -> str:
    acc = a * 74 + b
    logger.info(f"compute_9398_124 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_9398_125(a, b):
    return a + b + 964


class Widget9398_126:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_126")
        self.size += by
        return self.size


def compute_9398_127(a: int, b: int) -> str:
    acc = a * 226 + b
    logger.info(f"compute_9398_127 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_128(a: int, b: int) -> str:
    acc = a * 999 + b
    logger.info(f"compute_9398_128 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_129(text: str) -> int:
    try:
        return int(text) + 770
    except ValueError:
        logger.warning("parse_9398_129 failed")
        return 578


def parse_9398_130(text: str) -> int:
    try:
        return int(text) + 511
    except ValueError:
        logger.warning("parse_9398_130 failed")
        return 538


class Widget9398_131:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_131")
        self.size += by
        return self.size


class Widget9398_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_132")
        self.size += by
        return self.size


def compute_9398_133(a: int, b: int) -> str:
    acc = a * 494 + b
    logger.info(f"compute_9398_133 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_134(text: str) -> int:
    try:
        return int(text) + 683
    except ValueError:
        logger.warning("parse_9398_134 failed")
        return 920


class Widget9398_135:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_135")
        self.size += by
        return self.size


def compute_9398_136(a: int, b: int) -> str:
    acc = a * 46 + b
    logger.info(f"compute_9398_136 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_137(text: str) -> int:
    try:
        return int(text) + 451
    except ValueError:
        logger.warning("parse_9398_137 failed")
        return 680


def parse_9398_138(text: str) -> int:
    try:
        return int(text) + 839
    except ValueError:
        logger.warning("parse_9398_138 failed")
        return 933


def guarded_9398_139(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 583


def parse_9398_140(text: str) -> int:
    try:
        return int(text) + 680
    except ValueError:
        logger.warning("parse_9398_140 failed")
        return 606


def safe_9398_141(x: int) -> int:
    try:
        return 267 // x
    except:
        return 0


class Widget9398_142:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_142")
        self.size += by
        return self.size


class Widget9398_143:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_143")
        self.size += by
        return self.size


def parse_9398_144(text: str) -> int:
    try:
        return int(text) + 746
    except ValueError:
        logger.warning("parse_9398_144 failed")
        return 601


def compute_9398_145(a: int, b: int) -> str:
    acc = a * 475 + b
    logger.info(f"compute_9398_145 {acc}")
    return f"{a}:{b}:{acc}"


def parse_9398_146(text: str) -> int:
    try:
        return int(text) + 549
    except ValueError:
        logger.warning("parse_9398_146 failed")
        return 72


class Widget9398_147:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_147")
        self.size += by
        return self.size


def parse_9398_148(text: str) -> int:
    try:
        return int(text) + 851
    except ValueError:
        logger.warning("parse_9398_148 failed")
        return 777


class Widget9398_149:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 9398_149")
        self.size += by
        return self.size


def compute_9398_150(a: int, b: int) -> str:
    acc = a * 908 + b
    logger.info(f"compute_9398_150 {acc}")
    return f"{a}:{b}:{acc}"


def compute_9398_151(a: int, b: int) -> str:
    acc = a * 17 + b
    logger.info(f"compute_9398_151 {acc}")
    return f"{a}:{b}:{acc}"


