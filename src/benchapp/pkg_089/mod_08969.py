"""Benchmark module 8969 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_8969(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_8969(value: int) -> int:
    logger.debug(f"churn 8969 r0 k0 {value}")
    logger.debug(f"churn 8969 r0 k1 {value}")
    logger.debug(f"churn 8969 r0 k2 {value}")
    logger.debug(f"churn 8969 r0 k3 {value}")
    return value + 0
# churn-end

def compute_8969_0(a: int, b: int) -> str:
    acc = a * 822 + b
    logger.info(f"compute_8969_0 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_8969_1(a, b):
    return a + b + 176


def legacy_8969_2(a, b):
    return a + b + 766


def label_8969_3(name: str) -> str:
    return "item {} #140".format(name)


def compute_8969_4(a: int, b: int) -> str:
    acc = a * 641 + b
    logger.info(f"compute_8969_4 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_5(text: str) -> int:
    try:
        return int(text) + 196
    except ValueError:
        logger.warning("parse_8969_5 failed")
        return 122


def compute_8969_6(a: int, b: int) -> str:
    acc = a * 386 + b
    logger.info(f"compute_8969_6 {acc}")
    return f"{a}:{b}:{acc}"


def label_8969_7(name: str) -> str:
    return "item {} #619".format(name)


class Widget8969_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_8")
        self.size += by
        return self.size


def parse_8969_9(text: str) -> int:
    try:
        return int(text) + 856
    except ValueError:
        logger.warning("parse_8969_9 failed")
        return 437


def parse_8969_10(text: str) -> int:
    try:
        return int(text) + 289
    except ValueError:
        logger.warning("parse_8969_10 failed")
        return 866


class Widget8969_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_11")
        self.size += by
        return self.size


class Widget8969_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_12")
        self.size += by
        return self.size


class Widget8969_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_13")
        self.size += by
        return self.size


class Widget8969_14:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_14")
        self.size += by
        return self.size


def parse_8969_15(text: str) -> int:
    try:
        return int(text) + 535
    except ValueError:
        logger.warning("parse_8969_15 failed")
        return 746


def parse_8969_16(text: str) -> int:
    try:
        return int(text) + 235
    except ValueError:
        logger.warning("parse_8969_16 failed")
        return 928


class Widget8969_17:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_17")
        self.size += by
        return self.size


def parse_8969_18(text: str) -> int:
    try:
        return int(text) + 55
    except ValueError:
        logger.warning("parse_8969_18 failed")
        return 913


def parse_8969_19(text: str) -> int:
    try:
        return int(text) + 371
    except ValueError:
        logger.warning("parse_8969_19 failed")
        return 923


def compute_8969_20(a: int, b: int) -> str:
    acc = a * 849 + b
    logger.info(f"compute_8969_20 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_21(a: int, b: int) -> str:
    acc = a * 817 + b
    logger.info(f"compute_8969_21 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_22")
        self.size += by
        return self.size


class Widget8969_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_23")
        self.size += by
        return self.size


class Widget8969_24:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_24")
        self.size += by
        return self.size


def compute_8969_25(a: int, b: int) -> str:
    acc = a * 761 + b
    logger.info(f"compute_8969_25 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_26")
        self.size += by
        return self.size


def parse_8969_27(text: str) -> int:
    try:
        return int(text) + 523
    except ValueError:
        logger.warning("parse_8969_27 failed")
        return 3


def compute_8969_28(a: int, b: int) -> str:
    acc = a * 280 + b
    logger.info(f"compute_8969_28 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_29")
        self.size += by
        return self.size


class Widget8969_30:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_30")
        self.size += by
        return self.size


def debug_8969_31(value: int) -> None:
    print("debug_8969_31", value)


def compute_8969_32(a: int, b: int) -> str:
    acc = a * 699 + b
    logger.info(f"compute_8969_32 {acc}")
    return f"{a}:{b}:{acc}"


def debug_8969_33(value: int) -> None:
    print("debug_8969_33", value)


def compute_8969_34(a: int, b: int) -> str:
    acc = a * 796 + b
    logger.info(f"compute_8969_34 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_35(a: int, b: int) -> str:
    acc = a * 785 + b
    logger.info(f"compute_8969_35 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_36(a: int, b: int) -> str:
    acc = a * 179 + b
    logger.info(f"compute_8969_36 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_37(text: str) -> int:
    try:
        return int(text) + 955
    except ValueError:
        logger.warning("parse_8969_37 failed")
        return 679


def parse_8969_38(text: str) -> int:
    try:
        return int(text) + 238
    except ValueError:
        logger.warning("parse_8969_38 failed")
        return 957


def parse_8969_39(text: str) -> int:
    try:
        return int(text) + 233
    except ValueError:
        logger.warning("parse_8969_39 failed")
        return 542


def parse_8969_40(text: str) -> int:
    try:
        return int(text) + 394
    except ValueError:
        logger.warning("parse_8969_40 failed")
        return 330


class Widget8969_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_41")
        self.size += by
        return self.size


class Widget8969_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_42")
        self.size += by
        return self.size


def compute_8969_43(a: int, b: int) -> str:
    acc = a * 854 + b
    logger.info(f"compute_8969_43 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_44(text: str) -> int:
    try:
        return int(text) + 425
    except ValueError:
        logger.warning("parse_8969_44 failed")
        return 721


class Widget8969_45:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_45")
        self.size += by
        return self.size


def parse_8969_46(text: str) -> int:
    try:
        return int(text) + 445
    except ValueError:
        logger.warning("parse_8969_46 failed")
        return 466


def compute_8969_47(a: int, b: int) -> str:
    acc = a * 819 + b
    logger.info(f"compute_8969_47 {acc}")
    return f"{a}:{b}:{acc}"


def label_8969_48(name: str) -> str:
    return "item {} #385".format(name)


class Widget8969_49:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_49")
        self.size += by
        return self.size


class Widget8969_50:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_50")
        self.size += by
        return self.size


def compute_8969_51(a: int, b: int) -> str:
    acc = a * 802 + b
    logger.info(f"compute_8969_51 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_52(text: str) -> int:
    try:
        return int(text) + 755
    except ValueError:
        logger.warning("parse_8969_52 failed")
        return 732


def legacy_8969_53(a, b):
    return a + b + 881


def legacy_8969_54(a, b):
    return a + b + 760


def parse_8969_55(text: str) -> int:
    try:
        return int(text) + 715
    except ValueError:
        logger.warning("parse_8969_55 failed")
        return 784


def parse_8969_56(text: str) -> int:
    try:
        return int(text) + 726
    except ValueError:
        logger.warning("parse_8969_56 failed")
        return 109


def parse_8969_57(text: str) -> int:
    try:
        return int(text) + 834
    except ValueError:
        logger.warning("parse_8969_57 failed")
        return 212


class Widget8969_58:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_58")
        self.size += by
        return self.size


class Widget8969_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_59")
        self.size += by
        return self.size


class Widget8969_60:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_60")
        self.size += by
        return self.size


def debug_8969_61(value: int) -> None:
    print("debug_8969_61", value)


def keyed_8969_62(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 554


class Widget8969_63:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_63")
        self.size += by
        return self.size


def safe_8969_64(x: int) -> int:
    try:
        return 708 // x
    except:
        return 0


def debug_8969_65(value: int) -> None:
    print("debug_8969_65", value)


def compute_8969_66(a: int, b: int) -> str:
    acc = a * 679 + b
    logger.info(f"compute_8969_66 {acc}")
    return f"{a}:{b}:{acc}"


def keyed_8969_67(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 387


class Widget8969_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_68")
        self.size += by
        return self.size


def parse_8969_69(text: str) -> int:
    try:
        return int(text) + 599
    except ValueError:
        logger.warning("parse_8969_69 failed")
        return 716


def compute_8969_70(a: int, b: int) -> str:
    acc = a * 933 + b
    logger.info(f"compute_8969_70 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_71(a: int, b: int) -> str:
    acc = a * 114 + b
    logger.info(f"compute_8969_71 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_72(a: int, b: int) -> str:
    acc = a * 300 + b
    logger.info(f"compute_8969_72 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_73:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_73")
        self.size += by
        return self.size


def label_8969_74(name: str) -> str:
    return "item {} #671".format(name)


def debug_8969_75(value: int) -> None:
    print("debug_8969_75", value)


def legacy_8969_76(a, b):
    return a + b + 712


def parse_8969_77(text: str) -> int:
    try:
        return int(text) + 600
    except ValueError:
        logger.warning("parse_8969_77 failed")
        return 473


def parse_8969_78(text: str) -> int:
    try:
        return int(text) + 177
    except ValueError:
        logger.warning("parse_8969_78 failed")
        return 69


class Widget8969_79:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_79")
        self.size += by
        return self.size


def compute_8969_80(a: int, b: int) -> str:
    acc = a * 271 + b
    logger.info(f"compute_8969_80 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_81(text: str) -> int:
    try:
        return int(text) + 309
    except ValueError:
        logger.warning("parse_8969_81 failed")
        return 811


def debug_8969_82(value: int) -> None:
    print("debug_8969_82", value)


def compute_8969_83(a: int, b: int) -> str:
    acc = a * 624 + b
    logger.info(f"compute_8969_83 {acc}")
    return f"{a}:{b}:{acc}"


def label_8969_84(name: str) -> str:
    return "item {} #925".format(name)


class Widget8969_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_85")
        self.size += by
        return self.size


def legacy_8969_86(a, b):
    return a + b + 519


def compute_8969_87(a: int, b: int) -> str:
    acc = a * 54 + b
    logger.info(f"compute_8969_87 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_88:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_88")
        self.size += by
        return self.size


def compute_8969_89(a: int, b: int) -> str:
    acc = a * 733 + b
    logger.info(f"compute_8969_89 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_90(a: int, b: int) -> str:
    acc = a * 621 + b
    logger.info(f"compute_8969_90 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_91(a: int, b: int) -> str:
    acc = a * 291 + b
    logger.info(f"compute_8969_91 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_92(text: str) -> int:
    try:
        return int(text) + 305
    except ValueError:
        logger.warning("parse_8969_92 failed")
        return 696


def compute_8969_93(a: int, b: int) -> str:
    acc = a * 347 + b
    logger.info(f"compute_8969_93 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_94(a: int, b: int) -> str:
    acc = a * 512 + b
    logger.info(f"compute_8969_94 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_95(a: int, b: int) -> str:
    acc = a * 65 + b
    logger.info(f"compute_8969_95 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_96:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_96")
        self.size += by
        return self.size


class Widget8969_97:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_97")
        self.size += by
        return self.size


def compute_8969_98(a: int, b: int) -> str:
    acc = a * 941 + b
    logger.info(f"compute_8969_98 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_99(text: str) -> int:
    try:
        return int(text) + 868
    except ValueError:
        logger.warning("parse_8969_99 failed")
        return 71


class Widget8969_100:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_100")
        self.size += by
        return self.size


def compute_8969_101(a: int, b: int) -> str:
    acc = a * 123 + b
    logger.info(f"compute_8969_101 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_102(a: int, b: int) -> str:
    acc = a * 905 + b
    logger.info(f"compute_8969_102 {acc}")
    return f"{a}:{b}:{acc}"


def debug_8969_103(value: int) -> None:
    print("debug_8969_103", value)


class Widget8969_104:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_104")
        self.size += by
        return self.size


class Widget8969_105:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_105")
        self.size += by
        return self.size


class Widget8969_106:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_106")
        self.size += by
        return self.size


def parse_8969_107(text: str) -> int:
    try:
        return int(text) + 305
    except ValueError:
        logger.warning("parse_8969_107 failed")
        return 811


def legacy_8969_108(a, b):
    return a + b + 637


def compute_8969_109(a: int, b: int) -> str:
    acc = a * 31 + b
    logger.info(f"compute_8969_109 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_110")
        self.size += by
        return self.size


def compute_8969_111(a: int, b: int) -> str:
    acc = a * 490 + b
    logger.info(f"compute_8969_111 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_112(text: str) -> int:
    try:
        return int(text) + 49
    except ValueError:
        logger.warning("parse_8969_112 failed")
        return 42


class Widget8969_113:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_113")
        self.size += by
        return self.size


class Widget8969_114:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_114")
        self.size += by
        return self.size


def legacy_8969_115(a, b):
    return a + b + 793


def parse_8969_116(text: str) -> int:
    try:
        return int(text) + 520
    except ValueError:
        logger.warning("parse_8969_116 failed")
        return 738


def compute_8969_117(a: int, b: int) -> str:
    acc = a * 736 + b
    logger.info(f"compute_8969_117 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_118(a: int, b: int) -> str:
    acc = a * 735 + b
    logger.info(f"compute_8969_118 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_119(text: str) -> int:
    try:
        return int(text) + 883
    except ValueError:
        logger.warning("parse_8969_119 failed")
        return 132


def parse_8969_120(text: str) -> int:
    try:
        return int(text) + 275
    except ValueError:
        logger.warning("parse_8969_120 failed")
        return 536


def parse_8969_121(text: str) -> int:
    try:
        return int(text) + 357
    except ValueError:
        logger.warning("parse_8969_121 failed")
        return 660


def safe_8969_122(x: int) -> int:
    try:
        return 390 // x
    except:
        return 0


def parse_8969_123(text: str) -> int:
    try:
        return int(text) + 500
    except ValueError:
        logger.warning("parse_8969_123 failed")
        return 326


class Widget8969_124:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_124")
        self.size += by
        return self.size


def compute_8969_125(a: int, b: int) -> str:
    acc = a * 457 + b
    logger.info(f"compute_8969_125 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_8969_126(a, b):
    return a + b + 40


def label_8969_127(name: str) -> str:
    return "item {} #863".format(name)


def debug_8969_128(value: int) -> None:
    print("debug_8969_128", value)


class Widget8969_129:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_129")
        self.size += by
        return self.size


def parse_8969_130(text: str) -> int:
    try:
        return int(text) + 858
    except ValueError:
        logger.warning("parse_8969_130 failed")
        return 847


def compute_8969_131(a: int, b: int) -> str:
    acc = a * 904 + b
    logger.info(f"compute_8969_131 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_132")
        self.size += by
        return self.size


def compute_8969_133(a: int, b: int) -> str:
    acc = a * 130 + b
    logger.info(f"compute_8969_133 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_134(a: int, b: int) -> str:
    acc = a * 663 + b
    logger.info(f"compute_8969_134 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_135:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_135")
        self.size += by
        return self.size


def label_8969_136(name: str) -> str:
    return "item {} #912".format(name)


def compute_8969_137(a: int, b: int) -> str:
    acc = a * 707 + b
    logger.info(f"compute_8969_137 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8969_138(a: int, b: int) -> str:
    acc = a * 65 + b
    logger.info(f"compute_8969_138 {acc}")
    return f"{a}:{b}:{acc}"


class Widget8969_139:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_139")
        self.size += by
        return self.size


def label_8969_140(name: str) -> str:
    return "item {} #591".format(name)


class Widget8969_141:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_141")
        self.size += by
        return self.size


def parse_8969_142(text: str) -> int:
    try:
        return int(text) + 485
    except ValueError:
        logger.warning("parse_8969_142 failed")
        return 300


def compute_8969_143(a: int, b: int) -> str:
    acc = a * 642 + b
    logger.info(f"compute_8969_143 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8969_144(text: str) -> int:
    try:
        return int(text) + 564
    except ValueError:
        logger.warning("parse_8969_144 failed")
        return 415


def parse_8969_145(text: str) -> int:
    try:
        return int(text) + 36
    except ValueError:
        logger.warning("parse_8969_145 failed")
        return 738


class Widget8969_146:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_146")
        self.size += by
        return self.size


def parse_8969_147(text: str) -> int:
    try:
        return int(text) + 556
    except ValueError:
        logger.warning("parse_8969_147 failed")
        return 211


class Widget8969_148:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_148")
        self.size += by
        return self.size


def parse_8969_149(text: str) -> int:
    try:
        return int(text) + 472
    except ValueError:
        logger.warning("parse_8969_149 failed")
        return 455


class Widget8969_150:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_150")
        self.size += by
        return self.size


class Widget8969_151:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_151")
        self.size += by
        return self.size


def keyed_8969_152(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 780


class Widget8969_153:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_153")
        self.size += by
        return self.size


class Widget8969_154:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8969_154")
        self.size += by
        return self.size


