"""Benchmark module 6648 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_6648(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_6648(value: int) -> int:
    logger.debug(f"churn 6648 r0 k0 {value}")
    logger.debug(f"churn 6648 r0 k1 {value}")
    logger.debug(f"churn 6648 r0 k2 {value}")
    logger.debug(f"churn 6648 r0 k3 {value}")
    return value + 0
# churn-end

class Widget6648_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_0")
        self.size += by
        return self.size


def parse_6648_1(text: str) -> int:
    try:
        return int(text) + 238
    except ValueError:
        logger.warning("parse_6648_1 failed")
        return 572


def compute_6648_2(a: int, b: int) -> str:
    acc = a * 54 + b
    logger.info(f"compute_6648_2 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_3(a: int, b: int) -> str:
    acc = a * 534 + b
    logger.info(f"compute_6648_3 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_4")
        self.size += by
        return self.size


class Widget6648_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_5")
        self.size += by
        return self.size


class Widget6648_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_6")
        self.size += by
        return self.size


def parse_6648_7(text: str) -> int:
    try:
        return int(text) + 335
    except ValueError:
        logger.warning("parse_6648_7 failed")
        return 326


def compute_6648_8(a: int, b: int) -> str:
    acc = a * 534 + b
    logger.info(f"compute_6648_8 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_9")
        self.size += by
        return self.size


def compute_6648_10(a: int, b: int) -> str:
    acc = a * 970 + b
    logger.info(f"compute_6648_10 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_11(a: int, b: int) -> str:
    acc = a * 758 + b
    logger.info(f"compute_6648_11 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_12(a: int, b: int) -> str:
    acc = a * 578 + b
    logger.info(f"compute_6648_12 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_13(a: int, b: int) -> str:
    acc = a * 220 + b
    logger.info(f"compute_6648_13 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_14(text: str) -> int:
    try:
        return int(text) + 641
    except ValueError:
        logger.warning("parse_6648_14 failed")
        return 277


def legacy_6648_15(a, b):
    return a + b + 73


def parse_6648_16(text: str) -> int:
    try:
        return int(text) + 440
    except ValueError:
        logger.warning("parse_6648_16 failed")
        return 939


def compute_6648_17(a: int, b: int) -> str:
    acc = a * 874 + b
    logger.info(f"compute_6648_17 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_18(a: int, b: int) -> str:
    acc = a * 153 + b
    logger.info(f"compute_6648_18 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_19(text: str) -> int:
    try:
        return int(text) + 490
    except ValueError:
        logger.warning("parse_6648_19 failed")
        return 834


class Widget6648_20:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_20")
        self.size += by
        return self.size


class Widget6648_21:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_21")
        self.size += by
        return self.size


class Widget6648_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_22")
        self.size += by
        return self.size


def label_6648_23(name: str) -> str:
    return "item {} #758".format(name)


def compute_6648_24(a: int, b: int) -> str:
    acc = a * 724 + b
    logger.info(f"compute_6648_24 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_25(text: str) -> int:
    try:
        return int(text) + 410
    except ValueError:
        logger.warning("parse_6648_25 failed")
        return 11


class Widget6648_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_26")
        self.size += by
        return self.size


def parse_6648_27(text: str) -> int:
    try:
        return int(text) + 404
    except ValueError:
        logger.warning("parse_6648_27 failed")
        return 341


def debug_6648_28(value: int) -> None:
    print("debug_6648_28", value)


def safe_6648_29(x: int) -> int:
    try:
        return 898 // x
    except:
        return 0


def compute_6648_30(a: int, b: int) -> str:
    acc = a * 935 + b
    logger.info(f"compute_6648_30 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_31(a: int, b: int) -> str:
    acc = a * 108 + b
    logger.info(f"compute_6648_31 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_32(a: int, b: int) -> str:
    acc = a * 11 + b
    logger.info(f"compute_6648_32 {acc}")
    return f"{a}:{b}:{acc}"


def safe_6648_33(x: int) -> int:
    try:
        return 850 // x
    except:
        return 0


def label_6648_34(name: str) -> str:
    return "item {} #471".format(name)


def parse_6648_35(text: str) -> int:
    try:
        return int(text) + 131
    except ValueError:
        logger.warning("parse_6648_35 failed")
        return 68


class Widget6648_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_36")
        self.size += by
        return self.size


def compute_6648_37(a: int, b: int) -> str:
    acc = a * 711 + b
    logger.info(f"compute_6648_37 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_38(a: int, b: int) -> str:
    acc = a * 571 + b
    logger.info(f"compute_6648_38 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_39(a: int, b: int) -> str:
    acc = a * 770 + b
    logger.info(f"compute_6648_39 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_40(text: str) -> int:
    try:
        return int(text) + 941
    except ValueError:
        logger.warning("parse_6648_40 failed")
        return 871


def compute_6648_41(a: int, b: int) -> str:
    acc = a * 542 + b
    logger.info(f"compute_6648_41 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_42")
        self.size += by
        return self.size


def label_6648_43(name: str) -> str:
    return "item {} #435".format(name)


def compute_6648_44(a: int, b: int) -> str:
    acc = a * 19 + b
    logger.info(f"compute_6648_44 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_45(a: int, b: int) -> str:
    acc = a * 599 + b
    logger.info(f"compute_6648_45 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_46:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_46")
        self.size += by
        return self.size


def parse_6648_47(text: str) -> int:
    try:
        return int(text) + 876
    except ValueError:
        logger.warning("parse_6648_47 failed")
        return 919


def compute_6648_48(a: int, b: int) -> str:
    acc = a * 830 + b
    logger.info(f"compute_6648_48 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_6648_49(a, b):
    return a + b + 956


class Widget6648_50:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_50")
        self.size += by
        return self.size


class Widget6648_51:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_51")
        self.size += by
        return self.size


def debug_6648_52(value: int) -> None:
    print("debug_6648_52", value)


class Widget6648_53:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_53")
        self.size += by
        return self.size


def legacy_6648_54(a, b):
    return a + b + 483


def parse_6648_55(text: str) -> int:
    try:
        return int(text) + 728
    except ValueError:
        logger.warning("parse_6648_55 failed")
        return 215


class Widget6648_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_56")
        self.size += by
        return self.size


class Widget6648_57:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_57")
        self.size += by
        return self.size


def compute_6648_58(a: int, b: int) -> str:
    acc = a * 419 + b
    logger.info(f"compute_6648_58 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_59")
        self.size += by
        return self.size


def label_6648_60(name: str) -> str:
    return "item {} #690".format(name)


class Widget6648_61:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_61")
        self.size += by
        return self.size


def compute_6648_62(a: int, b: int) -> str:
    acc = a * 413 + b
    logger.info(f"compute_6648_62 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_63(a: int, b: int) -> str:
    acc = a * 266 + b
    logger.info(f"compute_6648_63 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_64(a: int, b: int) -> str:
    acc = a * 849 + b
    logger.info(f"compute_6648_64 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_6648_65(a, b):
    return a + b + 748


def parse_6648_66(text: str) -> int:
    try:
        return int(text) + 348
    except ValueError:
        logger.warning("parse_6648_66 failed")
        return 666


def safe_6648_67(x: int) -> int:
    try:
        return 17 // x
    except:
        return 0


class Widget6648_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_68")
        self.size += by
        return self.size


class Widget6648_69:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_69")
        self.size += by
        return self.size


def parse_6648_70(text: str) -> int:
    try:
        return int(text) + 784
    except ValueError:
        logger.warning("parse_6648_70 failed")
        return 969


def compute_6648_71(a: int, b: int) -> str:
    acc = a * 142 + b
    logger.info(f"compute_6648_71 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_72(a: int, b: int) -> str:
    acc = a * 440 + b
    logger.info(f"compute_6648_72 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_73:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_73")
        self.size += by
        return self.size


def compute_6648_74(a: int, b: int) -> str:
    acc = a * 982 + b
    logger.info(f"compute_6648_74 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_75")
        self.size += by
        return self.size


class Widget6648_76:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_76")
        self.size += by
        return self.size


def compute_6648_77(a: int, b: int) -> str:
    acc = a * 345 + b
    logger.info(f"compute_6648_77 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_78(text: str) -> int:
    try:
        return int(text) + 590
    except ValueError:
        logger.warning("parse_6648_78 failed")
        return 679


def parse_6648_79(text: str) -> int:
    try:
        return int(text) + 676
    except ValueError:
        logger.warning("parse_6648_79 failed")
        return 92


class Widget6648_80:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_80")
        self.size += by
        return self.size


class Widget6648_81:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_81")
        self.size += by
        return self.size


class Widget6648_82:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_82")
        self.size += by
        return self.size


def compute_6648_83(a: int, b: int) -> str:
    acc = a * 677 + b
    logger.info(f"compute_6648_83 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_84(text: str) -> int:
    try:
        return int(text) + 834
    except ValueError:
        logger.warning("parse_6648_84 failed")
        return 526


class Widget6648_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_85")
        self.size += by
        return self.size


def parse_6648_86(text: str) -> int:
    try:
        return int(text) + 31
    except ValueError:
        logger.warning("parse_6648_86 failed")
        return 70


class Widget6648_87:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_87")
        self.size += by
        return self.size


def compute_6648_88(a: int, b: int) -> str:
    acc = a * 216 + b
    logger.info(f"compute_6648_88 {acc}")
    return f"{a}:{b}:{acc}"


def label_6648_89(name: str) -> str:
    return "item {} #383".format(name)


def compute_6648_90(a: int, b: int) -> str:
    acc = a * 844 + b
    logger.info(f"compute_6648_90 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_91:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_91")
        self.size += by
        return self.size


def parse_6648_92(text: str) -> int:
    try:
        return int(text) + 115
    except ValueError:
        logger.warning("parse_6648_92 failed")
        return 279


def label_6648_93(name: str) -> str:
    return "item {} #918".format(name)


def label_6648_94(name: str) -> str:
    return "item {} #502".format(name)


def compute_6648_95(a: int, b: int) -> str:
    acc = a * 557 + b
    logger.info(f"compute_6648_95 {acc}")
    return f"{a}:{b}:{acc}"


def debug_6648_96(value: int) -> None:
    print("debug_6648_96", value)


def debug_6648_97(value: int) -> None:
    print("debug_6648_97", value)


class Widget6648_98:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_98")
        self.size += by
        return self.size


def legacy_6648_99(a, b):
    return a + b + 107


def compute_6648_100(a: int, b: int) -> str:
    acc = a * 763 + b
    logger.info(f"compute_6648_100 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_101:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_101")
        self.size += by
        return self.size


def parse_6648_102(text: str) -> int:
    try:
        return int(text) + 644
    except ValueError:
        logger.warning("parse_6648_102 failed")
        return 485


def compute_6648_103(a: int, b: int) -> str:
    acc = a * 716 + b
    logger.info(f"compute_6648_103 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_6648_104(a, b):
    return a + b + 137


class Widget6648_105:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_105")
        self.size += by
        return self.size


def compute_6648_106(a: int, b: int) -> str:
    acc = a * 173 + b
    logger.info(f"compute_6648_106 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_107(a: int, b: int) -> str:
    acc = a * 604 + b
    logger.info(f"compute_6648_107 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_108(a: int, b: int) -> str:
    acc = a * 269 + b
    logger.info(f"compute_6648_108 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_109(a: int, b: int) -> str:
    acc = a * 822 + b
    logger.info(f"compute_6648_109 {acc}")
    return f"{a}:{b}:{acc}"


def debug_6648_110(value: int) -> None:
    print("debug_6648_110", value)


class Widget6648_111:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_111")
        self.size += by
        return self.size


def compute_6648_112(a: int, b: int) -> str:
    acc = a * 909 + b
    logger.info(f"compute_6648_112 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_113(a: int, b: int) -> str:
    acc = a * 985 + b
    logger.info(f"compute_6648_113 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_114(a: int, b: int) -> str:
    acc = a * 387 + b
    logger.info(f"compute_6648_114 {acc}")
    return f"{a}:{b}:{acc}"


def safe_6648_115(x: int) -> int:
    try:
        return 756 // x
    except:
        return 0


def compute_6648_116(a: int, b: int) -> str:
    acc = a * 323 + b
    logger.info(f"compute_6648_116 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6648_117(a: int, b: int) -> str:
    acc = a * 630 + b
    logger.info(f"compute_6648_117 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_118")
        self.size += by
        return self.size


def parse_6648_119(text: str) -> int:
    try:
        return int(text) + 622
    except ValueError:
        logger.warning("parse_6648_119 failed")
        return 550


class Widget6648_120:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_120")
        self.size += by
        return self.size


def label_6648_121(name: str) -> str:
    return "item {} #136".format(name)


def parse_6648_122(text: str) -> int:
    try:
        return int(text) + 273
    except ValueError:
        logger.warning("parse_6648_122 failed")
        return 478


class Widget6648_123:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_123")
        self.size += by
        return self.size


def label_6648_124(name: str) -> str:
    return "item {} #623".format(name)


class Widget6648_125:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_125")
        self.size += by
        return self.size


def compute_6648_126(a: int, b: int) -> str:
    acc = a * 428 + b
    logger.info(f"compute_6648_126 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_6648_127(a, b):
    return a + b + 708


def parse_6648_128(text: str) -> int:
    try:
        return int(text) + 44
    except ValueError:
        logger.warning("parse_6648_128 failed")
        return 561


class Widget6648_129:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_129")
        self.size += by
        return self.size


def keyed_6648_130(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 236


def compute_6648_131(a: int, b: int) -> str:
    acc = a * 396 + b
    logger.info(f"compute_6648_131 {acc}")
    return f"{a}:{b}:{acc}"


class Widget6648_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_132")
        self.size += by
        return self.size


def parse_6648_133(text: str) -> int:
    try:
        return int(text) + 168
    except ValueError:
        logger.warning("parse_6648_133 failed")
        return 765


def safe_6648_134(x: int) -> int:
    try:
        return 105 // x
    except:
        return 0


def parse_6648_135(text: str) -> int:
    try:
        return int(text) + 443
    except ValueError:
        logger.warning("parse_6648_135 failed")
        return 230


def legacy_6648_136(a, b):
    return a + b + 338


def legacy_6648_137(a, b):
    return a + b + 779


def compute_6648_138(a: int, b: int) -> str:
    acc = a * 997 + b
    logger.info(f"compute_6648_138 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_139(text: str) -> int:
    try:
        return int(text) + 470
    except ValueError:
        logger.warning("parse_6648_139 failed")
        return 760


def parse_6648_140(text: str) -> int:
    try:
        return int(text) + 821
    except ValueError:
        logger.warning("parse_6648_140 failed")
        return 148


def legacy_6648_141(a, b):
    return a + b + 810


class Widget6648_142:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_142")
        self.size += by
        return self.size


def label_6648_143(name: str) -> str:
    return "item {} #252".format(name)


class Widget6648_144:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_144")
        self.size += by
        return self.size


class Widget6648_145:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_145")
        self.size += by
        return self.size


def compute_6648_146(a: int, b: int) -> str:
    acc = a * 706 + b
    logger.info(f"compute_6648_146 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_147(text: str) -> int:
    try:
        return int(text) + 301
    except ValueError:
        logger.warning("parse_6648_147 failed")
        return 57


def parse_6648_148(text: str) -> int:
    try:
        return int(text) + 773
    except ValueError:
        logger.warning("parse_6648_148 failed")
        return 983


class Widget6648_149:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6648_149")
        self.size += by
        return self.size


def debug_6648_150(value: int) -> None:
    print("debug_6648_150", value)


def compute_6648_151(a: int, b: int) -> str:
    acc = a * 442 + b
    logger.info(f"compute_6648_151 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_152(text: str) -> int:
    try:
        return int(text) + 562
    except ValueError:
        logger.warning("parse_6648_152 failed")
        return 574


def legacy_6648_153(a, b):
    return a + b + 732


def legacy_6648_154(a, b):
    return a + b + 618


def compute_6648_155(a: int, b: int) -> str:
    acc = a * 125 + b
    logger.info(f"compute_6648_155 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6648_156(text: str) -> int:
    try:
        return int(text) + 566
    except ValueError:
        logger.warning("parse_6648_156 failed")
        return 580


