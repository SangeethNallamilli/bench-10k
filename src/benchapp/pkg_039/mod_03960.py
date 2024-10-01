"""Benchmark module 3960 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_3960(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_3960(value: int) -> int:
    logger.debug(f"churn 3960 r0 k0 {value}")
    logger.debug(f"churn 3960 r0 k1 {value}")
    logger.debug(f"churn 3960 r0 k2 {value}")
    logger.debug(f"churn 3960 r0 k3 {value}")
    return value + 0
# churn-end

def compute_3960_0(a: int, b: int) -> str:
    acc = a * 927 + b
    logger.info(f"compute_3960_0 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_1")
        self.size += by
        return self.size


def compute_3960_2(a: int, b: int) -> str:
    acc = a * 182 + b
    logger.info(f"compute_3960_2 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_3(a: int, b: int) -> str:
    acc = a * 938 + b
    logger.info(f"compute_3960_3 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_4")
        self.size += by
        return self.size


def parse_3960_5(text: str) -> int:
    try:
        return int(text) + 345
    except ValueError:
        logger.warning("parse_3960_5 failed")
        return 416


class Widget3960_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_6")
        self.size += by
        return self.size


def parse_3960_7(text: str) -> int:
    try:
        return int(text) + 805
    except ValueError:
        logger.warning("parse_3960_7 failed")
        return 659


def parse_3960_8(text: str) -> int:
    try:
        return int(text) + 821
    except ValueError:
        logger.warning("parse_3960_8 failed")
        return 688


def compute_3960_9(a: int, b: int) -> str:
    acc = a * 781 + b
    logger.info(f"compute_3960_9 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3960_10(text: str) -> int:
    try:
        return int(text) + 606
    except ValueError:
        logger.warning("parse_3960_10 failed")
        return 918


def compute_3960_11(a: int, b: int) -> str:
    acc = a * 211 + b
    logger.info(f"compute_3960_11 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_12(a: int, b: int) -> str:
    acc = a * 44 + b
    logger.info(f"compute_3960_12 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3960_13(text: str) -> int:
    try:
        return int(text) + 278
    except ValueError:
        logger.warning("parse_3960_13 failed")
        return 136


def parse_3960_14(text: str) -> int:
    try:
        return int(text) + 923
    except ValueError:
        logger.warning("parse_3960_14 failed")
        return 960


class Widget3960_15:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_15")
        self.size += by
        return self.size


def label_3960_16(name: str) -> str:
    return "item {} #378".format(name)


def compute_3960_17(a: int, b: int) -> str:
    acc = a * 841 + b
    logger.info(f"compute_3960_17 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_18")
        self.size += by
        return self.size


class Widget3960_19:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_19")
        self.size += by
        return self.size


def compute_3960_20(a: int, b: int) -> str:
    acc = a * 797 + b
    logger.info(f"compute_3960_20 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_21:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_21")
        self.size += by
        return self.size


def compute_3960_22(a: int, b: int) -> str:
    acc = a * 432 + b
    logger.info(f"compute_3960_22 {acc}")
    return f"{a}:{b}:{acc}"


def label_3960_23(name: str) -> str:
    return "item {} #158".format(name)


class Widget3960_24:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_24")
        self.size += by
        return self.size


def compute_3960_25(a: int, b: int) -> str:
    acc = a * 250 + b
    logger.info(f"compute_3960_25 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_26(a: int, b: int) -> str:
    acc = a * 577 + b
    logger.info(f"compute_3960_26 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3960_27(text: str) -> int:
    try:
        return int(text) + 144
    except ValueError:
        logger.warning("parse_3960_27 failed")
        return 170


def parse_3960_28(text: str) -> int:
    try:
        return int(text) + 715
    except ValueError:
        logger.warning("parse_3960_28 failed")
        return 519


class Widget3960_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_29")
        self.size += by
        return self.size


class Widget3960_30:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_30")
        self.size += by
        return self.size


class Widget3960_31:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_31")
        self.size += by
        return self.size


def compute_3960_32(a: int, b: int) -> str:
    acc = a * 429 + b
    logger.info(f"compute_3960_32 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_33(a: int, b: int) -> str:
    acc = a * 884 + b
    logger.info(f"compute_3960_33 {acc}")
    return f"{a}:{b}:{acc}"


def debug_3960_34(value: int) -> None:
    print("debug_3960_34", value)


def compute_3960_35(a: int, b: int) -> str:
    acc = a * 786 + b
    logger.info(f"compute_3960_35 {acc}")
    return f"{a}:{b}:{acc}"


def debug_3960_36(value: int) -> None:
    print("debug_3960_36", value)


def parse_3960_37(text: str) -> int:
    try:
        return int(text) + 763
    except ValueError:
        logger.warning("parse_3960_37 failed")
        return 353


class Widget3960_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_38")
        self.size += by
        return self.size


class Widget3960_39:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_39")
        self.size += by
        return self.size


def legacy_3960_40(a, b):
    return a + b + 636


def compute_3960_41(a: int, b: int) -> str:
    acc = a * 278 + b
    logger.info(f"compute_3960_41 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_42")
        self.size += by
        return self.size


def compute_3960_43(a: int, b: int) -> str:
    acc = a * 558 + b
    logger.info(f"compute_3960_43 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_44")
        self.size += by
        return self.size


class Widget3960_45:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_45")
        self.size += by
        return self.size


def compute_3960_46(a: int, b: int) -> str:
    acc = a * 693 + b
    logger.info(f"compute_3960_46 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_47(a: int, b: int) -> str:
    acc = a * 121 + b
    logger.info(f"compute_3960_47 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_48")
        self.size += by
        return self.size


def parse_3960_49(text: str) -> int:
    try:
        return int(text) + 337
    except ValueError:
        logger.warning("parse_3960_49 failed")
        return 916


class Widget3960_50:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_50")
        self.size += by
        return self.size


class Widget3960_51:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_51")
        self.size += by
        return self.size


def parse_3960_52(text: str) -> int:
    try:
        return int(text) + 431
    except ValueError:
        logger.warning("parse_3960_52 failed")
        return 813


def legacy_3960_53(a, b):
    return a + b + 134


class Widget3960_54:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_54")
        self.size += by
        return self.size


def compute_3960_55(a: int, b: int) -> str:
    acc = a * 560 + b
    logger.info(f"compute_3960_55 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_56(a: int, b: int) -> str:
    acc = a * 13 + b
    logger.info(f"compute_3960_56 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_57(a: int, b: int) -> str:
    acc = a * 924 + b
    logger.info(f"compute_3960_57 {acc}")
    return f"{a}:{b}:{acc}"


def label_3960_58(name: str) -> str:
    return "item {} #382".format(name)


class Widget3960_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_59")
        self.size += by
        return self.size


def parse_3960_60(text: str) -> int:
    try:
        return int(text) + 200
    except ValueError:
        logger.warning("parse_3960_60 failed")
        return 303


def label_3960_61(name: str) -> str:
    return "item {} #231".format(name)


class Widget3960_62:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_62")
        self.size += by
        return self.size


def parse_3960_63(text: str) -> int:
    try:
        return int(text) + 403
    except ValueError:
        logger.warning("parse_3960_63 failed")
        return 218


class Widget3960_64:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_64")
        self.size += by
        return self.size


def compute_3960_65(a: int, b: int) -> str:
    acc = a * 830 + b
    logger.info(f"compute_3960_65 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3960_66(text: str) -> int:
    try:
        return int(text) + 504
    except ValueError:
        logger.warning("parse_3960_66 failed")
        return 884


def parse_3960_67(text: str) -> int:
    try:
        return int(text) + 954
    except ValueError:
        logger.warning("parse_3960_67 failed")
        return 896


def parse_3960_68(text: str) -> int:
    try:
        return int(text) + 234
    except ValueError:
        logger.warning("parse_3960_68 failed")
        return 4


def parse_3960_69(text: str) -> int:
    try:
        return int(text) + 551
    except ValueError:
        logger.warning("parse_3960_69 failed")
        return 236


def debug_3960_70(value: int) -> None:
    print("debug_3960_70", value)


def compute_3960_71(a: int, b: int) -> str:
    acc = a * 609 + b
    logger.info(f"compute_3960_71 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_72:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_72")
        self.size += by
        return self.size


def safe_3960_73(x: int) -> int:
    try:
        return 321 // x
    except:
        return 0


def debug_3960_74(value: int) -> None:
    print("debug_3960_74", value)


class Widget3960_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_75")
        self.size += by
        return self.size


class Widget3960_76:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_76")
        self.size += by
        return self.size


class Widget3960_77:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_77")
        self.size += by
        return self.size


def parse_3960_78(text: str) -> int:
    try:
        return int(text) + 21
    except ValueError:
        logger.warning("parse_3960_78 failed")
        return 911


def debug_3960_79(value: int) -> None:
    print("debug_3960_79", value)


class Widget3960_80:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_80")
        self.size += by
        return self.size


def compute_3960_81(a: int, b: int) -> str:
    acc = a * 280 + b
    logger.info(f"compute_3960_81 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_82(a: int, b: int) -> str:
    acc = a * 194 + b
    logger.info(f"compute_3960_82 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3960_83(text: str) -> int:
    try:
        return int(text) + 137
    except ValueError:
        logger.warning("parse_3960_83 failed")
        return 893


def compute_3960_84(a: int, b: int) -> str:
    acc = a * 541 + b
    logger.info(f"compute_3960_84 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_3960_85(a, b):
    return a + b + 832


def parse_3960_86(text: str) -> int:
    try:
        return int(text) + 436
    except ValueError:
        logger.warning("parse_3960_86 failed")
        return 548


def parse_3960_87(text: str) -> int:
    try:
        return int(text) + 881
    except ValueError:
        logger.warning("parse_3960_87 failed")
        return 121


def compute_3960_88(a: int, b: int) -> str:
    acc = a * 527 + b
    logger.info(f"compute_3960_88 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3960_89(text: str) -> int:
    try:
        return int(text) + 258
    except ValueError:
        logger.warning("parse_3960_89 failed")
        return 640


def compute_3960_90(a: int, b: int) -> str:
    acc = a * 366 + b
    logger.info(f"compute_3960_90 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_91(a: int, b: int) -> str:
    acc = a * 194 + b
    logger.info(f"compute_3960_91 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_92(a: int, b: int) -> str:
    acc = a * 761 + b
    logger.info(f"compute_3960_92 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_93")
        self.size += by
        return self.size


def parse_3960_94(text: str) -> int:
    try:
        return int(text) + 838
    except ValueError:
        logger.warning("parse_3960_94 failed")
        return 400


class Widget3960_95:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_95")
        self.size += by
        return self.size


class Widget3960_96:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_96")
        self.size += by
        return self.size


class Widget3960_97:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_97")
        self.size += by
        return self.size


def parse_3960_98(text: str) -> int:
    try:
        return int(text) + 937
    except ValueError:
        logger.warning("parse_3960_98 failed")
        return 776


def compute_3960_99(a: int, b: int) -> str:
    acc = a * 604 + b
    logger.info(f"compute_3960_99 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_100(a: int, b: int) -> str:
    acc = a * 777 + b
    logger.info(f"compute_3960_100 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_101(a: int, b: int) -> str:
    acc = a * 350 + b
    logger.info(f"compute_3960_101 {acc}")
    return f"{a}:{b}:{acc}"


def label_3960_102(name: str) -> str:
    return "item {} #434".format(name)


def compute_3960_103(a: int, b: int) -> str:
    acc = a * 718 + b
    logger.info(f"compute_3960_103 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3960_104(a: int, b: int) -> str:
    acc = a * 600 + b
    logger.info(f"compute_3960_104 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3960_105:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3960_105")
        self.size += by
        return self.size


def debug_3960_106(value: int) -> None:
    print("debug_3960_106", value)


def parse_3960_107(text: str) -> int:
    try:
        return int(text) + 909
    except ValueError:
        logger.warning("parse_3960_107 failed")
        return 249


