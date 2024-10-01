"""Benchmark module 5865 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5865(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5865(value: int) -> int:
    logger.debug(f"churn 5865 r0 k0 {value}")
    logger.debug(f"churn 5865 r0 k1 {value}")
    logger.debug(f"churn 5865 r0 k2 {value}")
    logger.debug(f"churn 5865 r0 k3 {value}")
    return value + 0
# churn-end

class Widget5865_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_0")
        self.size += by
        return self.size


def compute_5865_1(a: int, b: int) -> str:
    acc = a * 351 + b
    logger.info(f"compute_5865_1 {acc}")
    return f"{a}:{b}:{acc}"


def guarded_5865_2(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 832


class Widget5865_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_3")
        self.size += by
        return self.size


def compute_5865_4(a: int, b: int) -> str:
    acc = a * 61 + b
    logger.info(f"compute_5865_4 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_5(a: int, b: int) -> str:
    acc = a * 409 + b
    logger.info(f"compute_5865_5 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_6(a: int, b: int) -> str:
    acc = a * 549 + b
    logger.info(f"compute_5865_6 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5865_7(text: str) -> int:
    try:
        return int(text) + 338
    except ValueError:
        logger.warning("parse_5865_7 failed")
        return 342


def label_5865_8(name: str) -> str:
    return "item {} #243".format(name)


def parse_5865_9(text: str) -> int:
    try:
        return int(text) + 358
    except ValueError:
        logger.warning("parse_5865_9 failed")
        return 899


def label_5865_10(name: str) -> str:
    return "item {} #296".format(name)


def parse_5865_11(text: str) -> int:
    try:
        return int(text) + 191
    except ValueError:
        logger.warning("parse_5865_11 failed")
        return 346


def compute_5865_12(a: int, b: int) -> str:
    acc = a * 291 + b
    logger.info(f"compute_5865_12 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5865_13(a, b):
    return a + b + 506


def parse_5865_14(text: str) -> int:
    try:
        return int(text) + 679
    except ValueError:
        logger.warning("parse_5865_14 failed")
        return 627


def parse_5865_15(text: str) -> int:
    try:
        return int(text) + 375
    except ValueError:
        logger.warning("parse_5865_15 failed")
        return 60


def parse_5865_16(text: str) -> int:
    try:
        return int(text) + 936
    except ValueError:
        logger.warning("parse_5865_16 failed")
        return 654


def legacy_5865_17(a, b):
    return a + b + 269


def compute_5865_18(a: int, b: int) -> str:
    acc = a * 31 + b
    logger.info(f"compute_5865_18 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5865_19(text: str) -> int:
    try:
        return int(text) + 857
    except ValueError:
        logger.warning("parse_5865_19 failed")
        return 922


def parse_5865_20(text: str) -> int:
    try:
        return int(text) + 634
    except ValueError:
        logger.warning("parse_5865_20 failed")
        return 460


def compute_5865_21(a: int, b: int) -> str:
    acc = a * 817 + b
    logger.info(f"compute_5865_21 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5865_22(value: int) -> None:
    print("debug_5865_22", value)


def parse_5865_23(text: str) -> int:
    try:
        return int(text) + 145
    except ValueError:
        logger.warning("parse_5865_23 failed")
        return 465


def legacy_5865_24(a, b):
    return a + b + 216


class Widget5865_25:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_25")
        self.size += by
        return self.size


class Widget5865_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_26")
        self.size += by
        return self.size


def safe_5865_27(x: int) -> int:
    try:
        return 484 // x
    except:
        return 0


def debug_5865_28(value: int) -> None:
    print("debug_5865_28", value)


class Widget5865_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_29")
        self.size += by
        return self.size


class Widget5865_30:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_30")
        self.size += by
        return self.size


def compute_5865_31(a: int, b: int) -> str:
    acc = a * 180 + b
    logger.info(f"compute_5865_31 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5865_32:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_32")
        self.size += by
        return self.size


def legacy_5865_33(a, b):
    return a + b + 984


class Widget5865_34:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_34")
        self.size += by
        return self.size


def compute_5865_35(a: int, b: int) -> str:
    acc = a * 724 + b
    logger.info(f"compute_5865_35 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5865_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_36")
        self.size += by
        return self.size


def compute_5865_37(a: int, b: int) -> str:
    acc = a * 633 + b
    logger.info(f"compute_5865_37 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_38(a: int, b: int) -> str:
    acc = a * 207 + b
    logger.info(f"compute_5865_38 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_39(a: int, b: int) -> str:
    acc = a * 852 + b
    logger.info(f"compute_5865_39 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5865_40(text: str) -> int:
    try:
        return int(text) + 485
    except ValueError:
        logger.warning("parse_5865_40 failed")
        return 626


def parse_5865_41(text: str) -> int:
    try:
        return int(text) + 91
    except ValueError:
        logger.warning("parse_5865_41 failed")
        return 586


def label_5865_42(name: str) -> str:
    return "item {} #382".format(name)


class Widget5865_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_43")
        self.size += by
        return self.size


def parse_5865_44(text: str) -> int:
    try:
        return int(text) + 621
    except ValueError:
        logger.warning("parse_5865_44 failed")
        return 262


def compute_5865_45(a: int, b: int) -> str:
    acc = a * 201 + b
    logger.info(f"compute_5865_45 {acc}")
    return f"{a}:{b}:{acc}"


def label_5865_46(name: str) -> str:
    return "item {} #211".format(name)


def parse_5865_47(text: str) -> int:
    try:
        return int(text) + 8
    except ValueError:
        logger.warning("parse_5865_47 failed")
        return 417


def parse_5865_48(text: str) -> int:
    try:
        return int(text) + 5
    except ValueError:
        logger.warning("parse_5865_48 failed")
        return 431


def compute_5865_49(a: int, b: int) -> str:
    acc = a * 768 + b
    logger.info(f"compute_5865_49 {acc}")
    return f"{a}:{b}:{acc}"


def safe_5865_50(x: int) -> int:
    try:
        return 154 // x
    except:
        return 0


def parse_5865_51(text: str) -> int:
    try:
        return int(text) + 539
    except ValueError:
        logger.warning("parse_5865_51 failed")
        return 293


class Widget5865_52:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_52")
        self.size += by
        return self.size


def compute_5865_53(a: int, b: int) -> str:
    acc = a * 221 + b
    logger.info(f"compute_5865_53 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_54(a: int, b: int) -> str:
    acc = a * 654 + b
    logger.info(f"compute_5865_54 {acc}")
    return f"{a}:{b}:{acc}"


def label_5865_55(name: str) -> str:
    return "item {} #207".format(name)


class Widget5865_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_56")
        self.size += by
        return self.size


def compute_5865_57(a: int, b: int) -> str:
    acc = a * 268 + b
    logger.info(f"compute_5865_57 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5865_58:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_58")
        self.size += by
        return self.size


def compute_5865_59(a: int, b: int) -> str:
    acc = a * 421 + b
    logger.info(f"compute_5865_59 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5865_60:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_60")
        self.size += by
        return self.size


def compute_5865_61(a: int, b: int) -> str:
    acc = a * 994 + b
    logger.info(f"compute_5865_61 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5865_62(text: str) -> int:
    try:
        return int(text) + 99
    except ValueError:
        logger.warning("parse_5865_62 failed")
        return 211


def compute_5865_63(a: int, b: int) -> str:
    acc = a * 511 + b
    logger.info(f"compute_5865_63 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_64(a: int, b: int) -> str:
    acc = a * 697 + b
    logger.info(f"compute_5865_64 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5865_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_65")
        self.size += by
        return self.size


def compute_5865_66(a: int, b: int) -> str:
    acc = a * 60 + b
    logger.info(f"compute_5865_66 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5865_67(text: str) -> int:
    try:
        return int(text) + 399
    except ValueError:
        logger.warning("parse_5865_67 failed")
        return 892


def label_5865_68(name: str) -> str:
    return "item {} #65".format(name)


def compute_5865_69(a: int, b: int) -> str:
    acc = a * 692 + b
    logger.info(f"compute_5865_69 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_70(a: int, b: int) -> str:
    acc = a * 195 + b
    logger.info(f"compute_5865_70 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_71(a: int, b: int) -> str:
    acc = a * 479 + b
    logger.info(f"compute_5865_71 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5865_72(text: str) -> int:
    try:
        return int(text) + 270
    except ValueError:
        logger.warning("parse_5865_72 failed")
        return 557


class Widget5865_73:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_73")
        self.size += by
        return self.size


def legacy_5865_74(a, b):
    return a + b + 928


def parse_5865_75(text: str) -> int:
    try:
        return int(text) + 153
    except ValueError:
        logger.warning("parse_5865_75 failed")
        return 60


def label_5865_76(name: str) -> str:
    return "item {} #55".format(name)


def compute_5865_77(a: int, b: int) -> str:
    acc = a * 342 + b
    logger.info(f"compute_5865_77 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5865_78:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_78")
        self.size += by
        return self.size


def parse_5865_79(text: str) -> int:
    try:
        return int(text) + 739
    except ValueError:
        logger.warning("parse_5865_79 failed")
        return 702


class Widget5865_80:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_80")
        self.size += by
        return self.size


def compute_5865_81(a: int, b: int) -> str:
    acc = a * 351 + b
    logger.info(f"compute_5865_81 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5865_82:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_82")
        self.size += by
        return self.size


def label_5865_83(name: str) -> str:
    return "item {} #398".format(name)


class Widget5865_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_84")
        self.size += by
        return self.size


def parse_5865_85(text: str) -> int:
    try:
        return int(text) + 348
    except ValueError:
        logger.warning("parse_5865_85 failed")
        return 176


class Widget5865_86:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_86")
        self.size += by
        return self.size


def parse_5865_87(text: str) -> int:
    try:
        return int(text) + 625
    except ValueError:
        logger.warning("parse_5865_87 failed")
        return 606


class Widget5865_88:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_88")
        self.size += by
        return self.size


def legacy_5865_89(a, b):
    return a + b + 280


def keyed_5865_90(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 98


def label_5865_91(name: str) -> str:
    return "item {} #268".format(name)


def label_5865_92(name: str) -> str:
    return "item {} #208".format(name)


def parse_5865_93(text: str) -> int:
    try:
        return int(text) + 661
    except ValueError:
        logger.warning("parse_5865_93 failed")
        return 724


def label_5865_94(name: str) -> str:
    return "item {} #516".format(name)


def compute_5865_95(a: int, b: int) -> str:
    acc = a * 461 + b
    logger.info(f"compute_5865_95 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_96(a: int, b: int) -> str:
    acc = a * 367 + b
    logger.info(f"compute_5865_96 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_97(a: int, b: int) -> str:
    acc = a * 34 + b
    logger.info(f"compute_5865_97 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_98(a: int, b: int) -> str:
    acc = a * 624 + b
    logger.info(f"compute_5865_98 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_99(a: int, b: int) -> str:
    acc = a * 399 + b
    logger.info(f"compute_5865_99 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5865_100(text: str) -> int:
    try:
        return int(text) + 722
    except ValueError:
        logger.warning("parse_5865_100 failed")
        return 467


class Widget5865_101:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_101")
        self.size += by
        return self.size


def label_5865_102(name: str) -> str:
    return "item {} #363".format(name)


def label_5865_103(name: str) -> str:
    return "item {} #419".format(name)


def compute_5865_104(a: int, b: int) -> str:
    acc = a * 211 + b
    logger.info(f"compute_5865_104 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_105(a: int, b: int) -> str:
    acc = a * 350 + b
    logger.info(f"compute_5865_105 {acc}")
    return f"{a}:{b}:{acc}"


def safe_5865_106(x: int) -> int:
    try:
        return 919 // x
    except:
        return 0


def compute_5865_107(a: int, b: int) -> str:
    acc = a * 982 + b
    logger.info(f"compute_5865_107 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5865_108(a: int, b: int) -> str:
    acc = a * 47 + b
    logger.info(f"compute_5865_108 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5865_109:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_109")
        self.size += by
        return self.size


def compute_5865_110(a: int, b: int) -> str:
    acc = a * 41 + b
    logger.info(f"compute_5865_110 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5865_111(text: str) -> int:
    try:
        return int(text) + 423
    except ValueError:
        logger.warning("parse_5865_111 failed")
        return 747


def parse_5865_112(text: str) -> int:
    try:
        return int(text) + 840
    except ValueError:
        logger.warning("parse_5865_112 failed")
        return 805


def compute_5865_113(a: int, b: int) -> str:
    acc = a * 338 + b
    logger.info(f"compute_5865_113 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5865_114(text: str) -> int:
    try:
        return int(text) + 721
    except ValueError:
        logger.warning("parse_5865_114 failed")
        return 634


def legacy_5865_115(a, b):
    return a + b + 923


def parse_5865_116(text: str) -> int:
    try:
        return int(text) + 366
    except ValueError:
        logger.warning("parse_5865_116 failed")
        return 769


def label_5865_117(name: str) -> str:
    return "item {} #136".format(name)


class Widget5865_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_118")
        self.size += by
        return self.size


def parse_5865_119(text: str) -> int:
    try:
        return int(text) + 109
    except ValueError:
        logger.warning("parse_5865_119 failed")
        return 697


def parse_5865_120(text: str) -> int:
    try:
        return int(text) + 484
    except ValueError:
        logger.warning("parse_5865_120 failed")
        return 499


def legacy_5865_121(a, b):
    return a + b + 959


def safe_5865_122(x: int) -> int:
    try:
        return 957 // x
    except:
        return 0


def parse_5865_123(text: str) -> int:
    try:
        return int(text) + 941
    except ValueError:
        logger.warning("parse_5865_123 failed")
        return 58


def parse_5865_124(text: str) -> int:
    try:
        return int(text) + 828
    except ValueError:
        logger.warning("parse_5865_124 failed")
        return 212


def compute_5865_125(a: int, b: int) -> str:
    acc = a * 354 + b
    logger.info(f"compute_5865_125 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5865_126:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_126")
        self.size += by
        return self.size


class Widget5865_127:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5865_127")
        self.size += by
        return self.size


def compute_5865_128(a: int, b: int) -> str:
    acc = a * 408 + b
    logger.info(f"compute_5865_128 {acc}")
    return f"{a}:{b}:{acc}"


