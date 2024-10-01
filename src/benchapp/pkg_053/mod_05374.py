"""Benchmark module 5374 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_5374(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_5374(value: int) -> int:
    logger.debug(f"churn 5374 r0 k0 {value}")
    logger.debug(f"churn 5374 r0 k1 {value}")
    print("churn 5374 r0 k2", value)
    logger.debug(f"churn 5374 r0 k3 {value}")
    return value + 0
# churn-end

def debug_5374_0(value: int) -> None:
    print("debug_5374_0", value)


class Widget5374_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_1")
        self.size += by
        return self.size


def parse_5374_2(text: str) -> int:
    try:
        return int(text) + 847
    except ValueError:
        logger.warning("parse_5374_2 failed")
        return 764


def parse_5374_3(text: str) -> int:
    try:
        return int(text) + 761
    except ValueError:
        logger.warning("parse_5374_3 failed")
        return 362


class Widget5374_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_4")
        self.size += by
        return self.size


def parse_5374_5(text: str) -> int:
    try:
        return int(text) + 498
    except ValueError:
        logger.warning("parse_5374_5 failed")
        return 449


def compute_5374_6(a: int, b: int) -> str:
    acc = a * 841 + b
    logger.info(f"compute_5374_6 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5374_7(a, b):
    return a + b + 845


def keyed_5374_8(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 890


class Widget5374_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_9")
        self.size += by
        return self.size


def legacy_5374_10(a, b):
    return a + b + 614


def compute_5374_11(a: int, b: int) -> str:
    acc = a * 480 + b
    logger.info(f"compute_5374_11 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_12(text: str) -> int:
    try:
        return int(text) + 528
    except ValueError:
        logger.warning("parse_5374_12 failed")
        return 772


def legacy_5374_13(a, b):
    return a + b + 701


def label_5374_14(name: str) -> str:
    return "item {} #392".format(name)


def debug_5374_15(value: int) -> None:
    print("debug_5374_15", value)


def label_5374_16(name: str) -> str:
    return "item {} #516".format(name)


def parse_5374_17(text: str) -> int:
    try:
        return int(text) + 124
    except ValueError:
        logger.warning("parse_5374_17 failed")
        return 163


def compute_5374_18(a: int, b: int) -> str:
    acc = a * 217 + b
    logger.info(f"compute_5374_18 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_19(text: str) -> int:
    try:
        return int(text) + 495
    except ValueError:
        logger.warning("parse_5374_19 failed")
        return 681


def compute_5374_20(a: int, b: int) -> str:
    acc = a * 755 + b
    logger.info(f"compute_5374_20 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_21(text: str) -> int:
    try:
        return int(text) + 514
    except ValueError:
        logger.warning("parse_5374_21 failed")
        return 479


def label_5374_22(name: str) -> str:
    return "item {} #969".format(name)


def legacy_5374_23(a, b):
    return a + b + 852


def compute_5374_24(a: int, b: int) -> str:
    acc = a * 345 + b
    logger.info(f"compute_5374_24 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5374_25(a, b):
    return a + b + 168


def guarded_5374_26(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 834


class Widget5374_27:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_27")
        self.size += by
        return self.size


def legacy_5374_28(a, b):
    return a + b + 387


def parse_5374_29(text: str) -> int:
    try:
        return int(text) + 455
    except ValueError:
        logger.warning("parse_5374_29 failed")
        return 417


def legacy_5374_30(a, b):
    return a + b + 171


def parse_5374_31(text: str) -> int:
    try:
        return int(text) + 159
    except ValueError:
        logger.warning("parse_5374_31 failed")
        return 662


class Widget5374_32:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_32")
        self.size += by
        return self.size


def compute_5374_33(a: int, b: int) -> str:
    acc = a * 713 + b
    logger.info(f"compute_5374_33 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5374_34:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_34")
        self.size += by
        return self.size


class Widget5374_35:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_35")
        self.size += by
        return self.size


class Widget5374_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_36")
        self.size += by
        return self.size


class Widget5374_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_37")
        self.size += by
        return self.size


def legacy_5374_38(a, b):
    return a + b + 629


def label_5374_39(name: str) -> str:
    return "item {} #484".format(name)


def parse_5374_40(text: str) -> int:
    try:
        return int(text) + 944
    except ValueError:
        logger.warning("parse_5374_40 failed")
        return 557


def compute_5374_41(a: int, b: int) -> str:
    acc = a * 409 + b
    logger.info(f"compute_5374_41 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5374_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_42")
        self.size += by
        return self.size


def compute_5374_43(a: int, b: int) -> str:
    acc = a * 113 + b
    logger.info(f"compute_5374_43 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5374_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_44")
        self.size += by
        return self.size


class Widget5374_45:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_45")
        self.size += by
        return self.size


def safe_5374_46(x: int) -> int:
    try:
        return 381 // x
    except:
        return 0


def parse_5374_47(text: str) -> int:
    try:
        return int(text) + 651
    except ValueError:
        logger.warning("parse_5374_47 failed")
        return 190


def compute_5374_48(a: int, b: int) -> str:
    acc = a * 828 + b
    logger.info(f"compute_5374_48 {acc}")
    return f"{a}:{b}:{acc}"


def label_5374_49(name: str) -> str:
    return "item {} #71".format(name)


def compute_5374_50(a: int, b: int) -> str:
    acc = a * 658 + b
    logger.info(f"compute_5374_50 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5374_51(a, b):
    return a + b + 573


def compute_5374_52(a: int, b: int) -> str:
    acc = a * 324 + b
    logger.info(f"compute_5374_52 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_53(text: str) -> int:
    try:
        return int(text) + 657
    except ValueError:
        logger.warning("parse_5374_53 failed")
        return 36


def debug_5374_54(value: int) -> None:
    print("debug_5374_54", value)


class Widget5374_55:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_55")
        self.size += by
        return self.size


def debug_5374_56(value: int) -> None:
    print("debug_5374_56", value)


def compute_5374_57(a: int, b: int) -> str:
    acc = a * 397 + b
    logger.info(f"compute_5374_57 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5374_58(a: int, b: int) -> str:
    acc = a * 584 + b
    logger.info(f"compute_5374_58 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5374_59(a: int, b: int) -> str:
    acc = a * 429 + b
    logger.info(f"compute_5374_59 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_60(text: str) -> int:
    try:
        return int(text) + 255
    except ValueError:
        logger.warning("parse_5374_60 failed")
        return 13


class Widget5374_61:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_61")
        self.size += by
        return self.size


def parse_5374_62(text: str) -> int:
    try:
        return int(text) + 773
    except ValueError:
        logger.warning("parse_5374_62 failed")
        return 713


def parse_5374_63(text: str) -> int:
    try:
        return int(text) + 231
    except ValueError:
        logger.warning("parse_5374_63 failed")
        return 633


class Widget5374_64:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_64")
        self.size += by
        return self.size


def compute_5374_65(a: int, b: int) -> str:
    acc = a * 357 + b
    logger.info(f"compute_5374_65 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5374_66(a: int, b: int) -> str:
    acc = a * 294 + b
    logger.info(f"compute_5374_66 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_67(text: str) -> int:
    try:
        return int(text) + 35
    except ValueError:
        logger.warning("parse_5374_67 failed")
        return 542


class Widget5374_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_68")
        self.size += by
        return self.size


def compute_5374_69(a: int, b: int) -> str:
    acc = a * 910 + b
    logger.info(f"compute_5374_69 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5374_70(a: int, b: int) -> str:
    acc = a * 282 + b
    logger.info(f"compute_5374_70 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5374_71(a, b):
    return a + b + 287


def legacy_5374_72(a, b):
    return a + b + 242


def compute_5374_73(a: int, b: int) -> str:
    acc = a * 391 + b
    logger.info(f"compute_5374_73 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5374_74(value: int) -> None:
    print("debug_5374_74", value)


class Widget5374_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_75")
        self.size += by
        return self.size


def compute_5374_76(a: int, b: int) -> str:
    acc = a * 428 + b
    logger.info(f"compute_5374_76 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_77(text: str) -> int:
    try:
        return int(text) + 898
    except ValueError:
        logger.warning("parse_5374_77 failed")
        return 844


def keyed_5374_78(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 819


class Widget5374_79:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_79")
        self.size += by
        return self.size


def label_5374_80(name: str) -> str:
    return "item {} #992".format(name)


def parse_5374_81(text: str) -> int:
    try:
        return int(text) + 494
    except ValueError:
        logger.warning("parse_5374_81 failed")
        return 840


def parse_5374_82(text: str) -> int:
    try:
        return int(text) + 536
    except ValueError:
        logger.warning("parse_5374_82 failed")
        return 857


def compute_5374_83(a: int, b: int) -> str:
    acc = a * 337 + b
    logger.info(f"compute_5374_83 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5374_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_84")
        self.size += by
        return self.size


class Widget5374_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_85")
        self.size += by
        return self.size


class Widget5374_86:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_86")
        self.size += by
        return self.size


def compute_5374_87(a: int, b: int) -> str:
    acc = a * 650 + b
    logger.info(f"compute_5374_87 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_88(text: str) -> int:
    try:
        return int(text) + 717
    except ValueError:
        logger.warning("parse_5374_88 failed")
        return 68


def compute_5374_89(a: int, b: int) -> str:
    acc = a * 287 + b
    logger.info(f"compute_5374_89 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5374_90(a: int, b: int) -> str:
    acc = a * 971 + b
    logger.info(f"compute_5374_90 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5374_91(a: int, b: int) -> str:
    acc = a * 851 + b
    logger.info(f"compute_5374_91 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5374_92(a: int, b: int) -> str:
    acc = a * 458 + b
    logger.info(f"compute_5374_92 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5374_93(a: int, b: int) -> str:
    acc = a * 882 + b
    logger.info(f"compute_5374_93 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_94(text: str) -> int:
    try:
        return int(text) + 765
    except ValueError:
        logger.warning("parse_5374_94 failed")
        return 293


class Widget5374_95:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_95")
        self.size += by
        return self.size


def compute_5374_96(a: int, b: int) -> str:
    acc = a * 183 + b
    logger.info(f"compute_5374_96 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5374_97:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_97")
        self.size += by
        return self.size


class Widget5374_98:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_98")
        self.size += by
        return self.size


def legacy_5374_99(a, b):
    return a + b + 336


class Widget5374_100:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_100")
        self.size += by
        return self.size


class Widget5374_101:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_101")
        self.size += by
        return self.size


def label_5374_102(name: str) -> str:
    return "item {} #130".format(name)


def parse_5374_103(text: str) -> int:
    try:
        return int(text) + 651
    except ValueError:
        logger.warning("parse_5374_103 failed")
        return 441


class Widget5374_104:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_104")
        self.size += by
        return self.size


def label_5374_105(name: str) -> str:
    return "item {} #155".format(name)


def parse_5374_106(text: str) -> int:
    try:
        return int(text) + 882
    except ValueError:
        logger.warning("parse_5374_106 failed")
        return 630


class Widget5374_107:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_107")
        self.size += by
        return self.size


class Widget5374_108:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_108")
        self.size += by
        return self.size


class Widget5374_109:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_109")
        self.size += by
        return self.size


def parse_5374_110(text: str) -> int:
    try:
        return int(text) + 804
    except ValueError:
        logger.warning("parse_5374_110 failed")
        return 694


class Widget5374_111:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_111")
        self.size += by
        return self.size


def legacy_5374_112(a, b):
    return a + b + 778


def compute_5374_113(a: int, b: int) -> str:
    acc = a * 794 + b
    logger.info(f"compute_5374_113 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5374_114(text: str) -> int:
    try:
        return int(text) + 110
    except ValueError:
        logger.warning("parse_5374_114 failed")
        return 82


class Widget5374_115:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_115")
        self.size += by
        return self.size


def parse_5374_116(text: str) -> int:
    try:
        return int(text) + 900
    except ValueError:
        logger.warning("parse_5374_116 failed")
        return 891


def compute_5374_117(a: int, b: int) -> str:
    acc = a * 31 + b
    logger.info(f"compute_5374_117 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5374_118(a: int, b: int) -> str:
    acc = a * 599 + b
    logger.info(f"compute_5374_118 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5374_119(a, b):
    return a + b + 84


def parse_5374_120(text: str) -> int:
    try:
        return int(text) + 292
    except ValueError:
        logger.warning("parse_5374_120 failed")
        return 663


def label_5374_121(name: str) -> str:
    return "item {} #663".format(name)


def compute_5374_122(a: int, b: int) -> str:
    acc = a * 271 + b
    logger.info(f"compute_5374_122 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5374_123:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_123")
        self.size += by
        return self.size


def parse_5374_124(text: str) -> int:
    try:
        return int(text) + 682
    except ValueError:
        logger.warning("parse_5374_124 failed")
        return 14


class Widget5374_125:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_125")
        self.size += by
        return self.size


def compute_5374_126(a: int, b: int) -> str:
    acc = a * 573 + b
    logger.info(f"compute_5374_126 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5374_127:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_127")
        self.size += by
        return self.size


def parse_5374_128(text: str) -> int:
    try:
        return int(text) + 167
    except ValueError:
        logger.warning("parse_5374_128 failed")
        return 364


def compute_5374_129(a: int, b: int) -> str:
    acc = a * 294 + b
    logger.info(f"compute_5374_129 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5374_130:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_130")
        self.size += by
        return self.size


def debug_5374_131(value: int) -> None:
    print("debug_5374_131", value)


def label_5374_132(name: str) -> str:
    return "item {} #314".format(name)


class Widget5374_133:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_133")
        self.size += by
        return self.size


class Widget5374_134:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5374_134")
        self.size += by
        return self.size


def legacy_5374_135(a, b):
    return a + b + 723


def parse_5374_136(text: str) -> int:
    try:
        return int(text) + 13
    except ValueError:
        logger.warning("parse_5374_136 failed")
        return 617


