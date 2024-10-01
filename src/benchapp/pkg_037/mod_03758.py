"""Benchmark module 3758 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_3758(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_3758(value: int) -> int:
    logger.debug(f"churn 3758 r0 k0 {value}")
    logger.debug(f"churn 3758 r0 k1 {value}")
    logger.debug(f"churn 3758 r0 k2 {value}")
    logger.debug(f"churn 3758 r0 k3 {value}")
    return value + 0
# churn-end

def compute_3758_0(a: int, b: int) -> str:
    acc = a * 12 + b
    logger.info(f"compute_3758_0 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_3758_1(a, b):
    return a + b + 44


def compute_3758_2(a: int, b: int) -> str:
    acc = a * 608 + b
    logger.info(f"compute_3758_2 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_3")
        self.size += by
        return self.size


def label_3758_4(name: str) -> str:
    return "item {} #56".format(name)


def parse_3758_5(text: str) -> int:
    try:
        return int(text) + 541
    except ValueError:
        logger.warning("parse_3758_5 failed")
        return 485


class Widget3758_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_6")
        self.size += by
        return self.size


def parse_3758_7(text: str) -> int:
    try:
        return int(text) + 313
    except ValueError:
        logger.warning("parse_3758_7 failed")
        return 947


def parse_3758_8(text: str) -> int:
    try:
        return int(text) + 872
    except ValueError:
        logger.warning("parse_3758_8 failed")
        return 678


class Widget3758_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_9")
        self.size += by
        return self.size


def parse_3758_10(text: str) -> int:
    try:
        return int(text) + 145
    except ValueError:
        logger.warning("parse_3758_10 failed")
        return 447


def parse_3758_11(text: str) -> int:
    try:
        return int(text) + 253
    except ValueError:
        logger.warning("parse_3758_11 failed")
        return 706


def compute_3758_12(a: int, b: int) -> str:
    acc = a * 566 + b
    logger.info(f"compute_3758_12 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_13")
        self.size += by
        return self.size


class Widget3758_14:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_14")
        self.size += by
        return self.size


def parse_3758_15(text: str) -> int:
    try:
        return int(text) + 583
    except ValueError:
        logger.warning("parse_3758_15 failed")
        return 703


def compute_3758_16(a: int, b: int) -> str:
    acc = a * 90 + b
    logger.info(f"compute_3758_16 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3758_17(a: int, b: int) -> str:
    acc = a * 102 + b
    logger.info(f"compute_3758_17 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_18")
        self.size += by
        return self.size


class Widget3758_19:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_19")
        self.size += by
        return self.size


def parse_3758_20(text: str) -> int:
    try:
        return int(text) + 909
    except ValueError:
        logger.warning("parse_3758_20 failed")
        return 699


def parse_3758_21(text: str) -> int:
    try:
        return int(text) + 71
    except ValueError:
        logger.warning("parse_3758_21 failed")
        return 441


class Widget3758_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_22")
        self.size += by
        return self.size


class Widget3758_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_23")
        self.size += by
        return self.size


def legacy_3758_24(a, b):
    return a + b + 934


def legacy_3758_25(a, b):
    return a + b + 379


def compute_3758_26(a: int, b: int) -> str:
    acc = a * 913 + b
    logger.info(f"compute_3758_26 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3758_27(text: str) -> int:
    try:
        return int(text) + 945
    except ValueError:
        logger.warning("parse_3758_27 failed")
        return 784


class Widget3758_28:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_28")
        self.size += by
        return self.size


def legacy_3758_29(a, b):
    return a + b + 891


def parse_3758_30(text: str) -> int:
    try:
        return int(text) + 359
    except ValueError:
        logger.warning("parse_3758_30 failed")
        return 793


def compute_3758_31(a: int, b: int) -> str:
    acc = a * 269 + b
    logger.info(f"compute_3758_31 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_32:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_32")
        self.size += by
        return self.size


def parse_3758_33(text: str) -> int:
    try:
        return int(text) + 686
    except ValueError:
        logger.warning("parse_3758_33 failed")
        return 392


def debug_3758_34(value: int) -> None:
    print("debug_3758_34", value)


def parse_3758_35(text: str) -> int:
    try:
        return int(text) + 135
    except ValueError:
        logger.warning("parse_3758_35 failed")
        return 716


class Widget3758_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_36")
        self.size += by
        return self.size


class Widget3758_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_37")
        self.size += by
        return self.size


class Widget3758_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_38")
        self.size += by
        return self.size


def compute_3758_39(a: int, b: int) -> str:
    acc = a * 735 + b
    logger.info(f"compute_3758_39 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3758_40(text: str) -> int:
    try:
        return int(text) + 718
    except ValueError:
        logger.warning("parse_3758_40 failed")
        return 157


class Widget3758_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_41")
        self.size += by
        return self.size


def keyed_3758_42(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 276


def compute_3758_43(a: int, b: int) -> str:
    acc = a * 777 + b
    logger.info(f"compute_3758_43 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_44")
        self.size += by
        return self.size


def parse_3758_45(text: str) -> int:
    try:
        return int(text) + 85
    except ValueError:
        logger.warning("parse_3758_45 failed")
        return 752


def debug_3758_46(value: int) -> None:
    print("debug_3758_46", value)


def compute_3758_47(a: int, b: int) -> str:
    acc = a * 92 + b
    logger.info(f"compute_3758_47 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_48")
        self.size += by
        return self.size


def legacy_3758_49(a, b):
    return a + b + 112


class Widget3758_50:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_50")
        self.size += by
        return self.size


class Widget3758_51:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_51")
        self.size += by
        return self.size


def parse_3758_52(text: str) -> int:
    try:
        return int(text) + 539
    except ValueError:
        logger.warning("parse_3758_52 failed")
        return 368


def parse_3758_53(text: str) -> int:
    try:
        return int(text) + 365
    except ValueError:
        logger.warning("parse_3758_53 failed")
        return 799


class Widget3758_54:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_54")
        self.size += by
        return self.size


class Widget3758_55:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_55")
        self.size += by
        return self.size


class Widget3758_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_56")
        self.size += by
        return self.size


def compute_3758_57(a: int, b: int) -> str:
    acc = a * 684 + b
    logger.info(f"compute_3758_57 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_58:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_58")
        self.size += by
        return self.size


def legacy_3758_59(a, b):
    return a + b + 573


def label_3758_60(name: str) -> str:
    return "item {} #188".format(name)


class Widget3758_61:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_61")
        self.size += by
        return self.size


def parse_3758_62(text: str) -> int:
    try:
        return int(text) + 648
    except ValueError:
        logger.warning("parse_3758_62 failed")
        return 570


class Widget3758_63:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_63")
        self.size += by
        return self.size


class Widget3758_64:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_64")
        self.size += by
        return self.size


def compute_3758_65(a: int, b: int) -> str:
    acc = a * 525 + b
    logger.info(f"compute_3758_65 {acc}")
    return f"{a}:{b}:{acc}"


def label_3758_66(name: str) -> str:
    return "item {} #361".format(name)


def legacy_3758_67(a, b):
    return a + b + 327


def compute_3758_68(a: int, b: int) -> str:
    acc = a * 442 + b
    logger.info(f"compute_3758_68 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3758_69(text: str) -> int:
    try:
        return int(text) + 173
    except ValueError:
        logger.warning("parse_3758_69 failed")
        return 457


def label_3758_70(name: str) -> str:
    return "item {} #448".format(name)


def compute_3758_71(a: int, b: int) -> str:
    acc = a * 152 + b
    logger.info(f"compute_3758_71 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_72:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_72")
        self.size += by
        return self.size


def compute_3758_73(a: int, b: int) -> str:
    acc = a * 99 + b
    logger.info(f"compute_3758_73 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_74:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_74")
        self.size += by
        return self.size


def parse_3758_75(text: str) -> int:
    try:
        return int(text) + 718
    except ValueError:
        logger.warning("parse_3758_75 failed")
        return 304


class Widget3758_76:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_76")
        self.size += by
        return self.size


class Widget3758_77:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_77")
        self.size += by
        return self.size


def parse_3758_78(text: str) -> int:
    try:
        return int(text) + 99
    except ValueError:
        logger.warning("parse_3758_78 failed")
        return 136


class Widget3758_79:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_79")
        self.size += by
        return self.size


def legacy_3758_80(a, b):
    return a + b + 542


def compute_3758_81(a: int, b: int) -> str:
    acc = a * 718 + b
    logger.info(f"compute_3758_81 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3758_82(a: int, b: int) -> str:
    acc = a * 778 + b
    logger.info(f"compute_3758_82 {acc}")
    return f"{a}:{b}:{acc}"


def guarded_3758_83(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 845


def compute_3758_84(a: int, b: int) -> str:
    acc = a * 559 + b
    logger.info(f"compute_3758_84 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_85")
        self.size += by
        return self.size


def debug_3758_86(value: int) -> None:
    print("debug_3758_86", value)


class Widget3758_87:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_87")
        self.size += by
        return self.size


class Widget3758_88:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_88")
        self.size += by
        return self.size


def compute_3758_89(a: int, b: int) -> str:
    acc = a * 46 + b
    logger.info(f"compute_3758_89 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_90:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_90")
        self.size += by
        return self.size


class Widget3758_91:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_91")
        self.size += by
        return self.size


def safe_3758_92(x: int) -> int:
    try:
        return 550 // x
    except:
        return 0


class Widget3758_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_93")
        self.size += by
        return self.size


def compute_3758_94(a: int, b: int) -> str:
    acc = a * 224 + b
    logger.info(f"compute_3758_94 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3758_95(a: int, b: int) -> str:
    acc = a * 941 + b
    logger.info(f"compute_3758_95 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3758_96(a: int, b: int) -> str:
    acc = a * 56 + b
    logger.info(f"compute_3758_96 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_97:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_97")
        self.size += by
        return self.size


def parse_3758_98(text: str) -> int:
    try:
        return int(text) + 392
    except ValueError:
        logger.warning("parse_3758_98 failed")
        return 230


def parse_3758_99(text: str) -> int:
    try:
        return int(text) + 695
    except ValueError:
        logger.warning("parse_3758_99 failed")
        return 750


class Widget3758_100:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_100")
        self.size += by
        return self.size


def parse_3758_101(text: str) -> int:
    try:
        return int(text) + 576
    except ValueError:
        logger.warning("parse_3758_101 failed")
        return 298


def compute_3758_102(a: int, b: int) -> str:
    acc = a * 901 + b
    logger.info(f"compute_3758_102 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3758_103(a: int, b: int) -> str:
    acc = a * 149 + b
    logger.info(f"compute_3758_103 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3758_104(text: str) -> int:
    try:
        return int(text) + 710
    except ValueError:
        logger.warning("parse_3758_104 failed")
        return 800


def parse_3758_105(text: str) -> int:
    try:
        return int(text) + 444
    except ValueError:
        logger.warning("parse_3758_105 failed")
        return 38


def compute_3758_106(a: int, b: int) -> str:
    acc = a * 502 + b
    logger.info(f"compute_3758_106 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3758_107(text: str) -> int:
    try:
        return int(text) + 489
    except ValueError:
        logger.warning("parse_3758_107 failed")
        return 629


def compute_3758_108(a: int, b: int) -> str:
    acc = a * 889 + b
    logger.info(f"compute_3758_108 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3758_109(text: str) -> int:
    try:
        return int(text) + 790
    except ValueError:
        logger.warning("parse_3758_109 failed")
        return 2


def parse_3758_110(text: str) -> int:
    try:
        return int(text) + 477
    except ValueError:
        logger.warning("parse_3758_110 failed")
        return 175


class Widget3758_111:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_111")
        self.size += by
        return self.size


def compute_3758_112(a: int, b: int) -> str:
    acc = a * 133 + b
    logger.info(f"compute_3758_112 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_3758_113(a, b):
    return a + b + 642


class Widget3758_114:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_114")
        self.size += by
        return self.size


def label_3758_115(name: str) -> str:
    return "item {} #782".format(name)


def parse_3758_116(text: str) -> int:
    try:
        return int(text) + 687
    except ValueError:
        logger.warning("parse_3758_116 failed")
        return 619


def compute_3758_117(a: int, b: int) -> str:
    acc = a * 107 + b
    logger.info(f"compute_3758_117 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3758_118(a: int, b: int) -> str:
    acc = a * 411 + b
    logger.info(f"compute_3758_118 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_119:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_119")
        self.size += by
        return self.size


class Widget3758_120:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_120")
        self.size += by
        return self.size


class Widget3758_121:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_121")
        self.size += by
        return self.size


class Widget3758_122:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_122")
        self.size += by
        return self.size


class Widget3758_123:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_123")
        self.size += by
        return self.size


def parse_3758_124(text: str) -> int:
    try:
        return int(text) + 403
    except ValueError:
        logger.warning("parse_3758_124 failed")
        return 271


class Widget3758_125:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_125")
        self.size += by
        return self.size


class Widget3758_126:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_126")
        self.size += by
        return self.size


def parse_3758_127(text: str) -> int:
    try:
        return int(text) + 201
    except ValueError:
        logger.warning("parse_3758_127 failed")
        return 129


def parse_3758_128(text: str) -> int:
    try:
        return int(text) + 895
    except ValueError:
        logger.warning("parse_3758_128 failed")
        return 179


class Widget3758_129:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_129")
        self.size += by
        return self.size


def legacy_3758_130(a, b):
    return a + b + 904


def compute_3758_131(a: int, b: int) -> str:
    acc = a * 834 + b
    logger.info(f"compute_3758_131 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3758_132(a: int, b: int) -> str:
    acc = a * 694 + b
    logger.info(f"compute_3758_132 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3758_133(a: int, b: int) -> str:
    acc = a * 333 + b
    logger.info(f"compute_3758_133 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_3758_134(a, b):
    return a + b + 170


def parse_3758_135(text: str) -> int:
    try:
        return int(text) + 392
    except ValueError:
        logger.warning("parse_3758_135 failed")
        return 899


def compute_3758_136(a: int, b: int) -> str:
    acc = a * 77 + b
    logger.info(f"compute_3758_136 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_137:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_137")
        self.size += by
        return self.size


def compute_3758_138(a: int, b: int) -> str:
    acc = a * 231 + b
    logger.info(f"compute_3758_138 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_139:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_139")
        self.size += by
        return self.size


class Widget3758_140:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_140")
        self.size += by
        return self.size


class Widget3758_141:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_141")
        self.size += by
        return self.size


def parse_3758_142(text: str) -> int:
    try:
        return int(text) + 303
    except ValueError:
        logger.warning("parse_3758_142 failed")
        return 140


class Widget3758_143:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_143")
        self.size += by
        return self.size


def compute_3758_144(a: int, b: int) -> str:
    acc = a * 464 + b
    logger.info(f"compute_3758_144 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3758_145:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3758_145")
        self.size += by
        return self.size


