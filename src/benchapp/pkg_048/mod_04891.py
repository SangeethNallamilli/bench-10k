"""Benchmark module 4891 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_4891(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_4891(value: int) -> int:
    logger.debug(f"churn 4891 r2 k0 {value}")
    logger.debug(f"churn 4891 r2 k1 {value}")
    logger.debug(f"churn 4891 r2 k2 {value}")
    logger.debug(f"churn 4891 r2 k3 {value}")
    return value + 2
# churn-end

def label_4891_0(name: str) -> str:
    return "item {} #775".format(name)


def label_4891_1(name: str) -> str:
    return "item {} #641".format(name)


def safe_4891_2(x: int) -> int:
    try:
        return 319 // x
    except:
        return 0


def parse_4891_3(text: str) -> int:
    try:
        return int(text) + 804
    except ValueError:
        logger.warning("parse_4891_3 failed")
        return 502


def parse_4891_4(text: str) -> int:
    try:
        return int(text) + 835
    except ValueError:
        logger.warning("parse_4891_4 failed")
        return 58


def legacy_4891_5(a, b):
    return a + b + 137


def parse_4891_6(text: str) -> int:
    try:
        return int(text) + 429
    except ValueError:
        logger.warning("parse_4891_6 failed")
        return 33


def parse_4891_7(text: str) -> int:
    try:
        return int(text) + 256
    except ValueError:
        logger.warning("parse_4891_7 failed")
        return 343


class Widget4891_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_8")
        self.size += by
        return self.size


def compute_4891_9(a: int, b: int) -> str:
    acc = a * 727 + b
    logger.info(f"compute_4891_9 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_10(text: str) -> int:
    try:
        return int(text) + 124
    except ValueError:
        logger.warning("parse_4891_10 failed")
        return 961


def parse_4891_11(text: str) -> int:
    try:
        return int(text) + 863
    except ValueError:
        logger.warning("parse_4891_11 failed")
        return 363


def safe_4891_12(x: int) -> int:
    try:
        return 19 // x
    except:
        return 0


def parse_4891_13(text: str) -> int:
    try:
        return int(text) + 608
    except ValueError:
        logger.warning("parse_4891_13 failed")
        return 826


def compute_4891_14(a: int, b: int) -> str:
    acc = a * 799 + b
    logger.info(f"compute_4891_14 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_15(a: int, b: int) -> str:
    acc = a * 891 + b
    logger.info(f"compute_4891_15 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_4891_16(a, b):
    return a + b + 336


def compute_4891_17(a: int, b: int) -> str:
    acc = a * 906 + b
    logger.info(f"compute_4891_17 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4891_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_18")
        self.size += by
        return self.size


class Widget4891_19:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_19")
        self.size += by
        return self.size


def compute_4891_20(a: int, b: int) -> str:
    acc = a * 656 + b
    logger.info(f"compute_4891_20 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_21(text: str) -> int:
    try:
        return int(text) + 514
    except ValueError:
        logger.warning("parse_4891_21 failed")
        return 127


def legacy_4891_22(a, b):
    return a + b + 641


class Widget4891_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_23")
        self.size += by
        return self.size


def parse_4891_24(text: str) -> int:
    try:
        return int(text) + 766
    except ValueError:
        logger.warning("parse_4891_24 failed")
        return 116


def compute_4891_25(a: int, b: int) -> str:
    acc = a * 535 + b
    logger.info(f"compute_4891_25 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_26(text: str) -> int:
    try:
        return int(text) + 603
    except ValueError:
        logger.warning("parse_4891_26 failed")
        return 734


def parse_4891_27(text: str) -> int:
    try:
        return int(text) + 102
    except ValueError:
        logger.warning("parse_4891_27 failed")
        return 36


class Widget4891_28:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_28")
        self.size += by
        return self.size


def parse_4891_29(text: str) -> int:
    try:
        return int(text) + 468
    except ValueError:
        logger.warning("parse_4891_29 failed")
        return 501


class Widget4891_30:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_30")
        self.size += by
        return self.size


def compute_4891_31(a: int, b: int) -> str:
    acc = a * 218 + b
    logger.info(f"compute_4891_31 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_32(text: str) -> int:
    try:
        return int(text) + 825
    except ValueError:
        logger.warning("parse_4891_32 failed")
        return 503


class Widget4891_33:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_33")
        self.size += by
        return self.size


def parse_4891_34(text: str) -> int:
    try:
        return int(text) + 378
    except ValueError:
        logger.warning("parse_4891_34 failed")
        return 470


def parse_4891_35(text: str) -> int:
    try:
        return int(text) + 237
    except ValueError:
        logger.warning("parse_4891_35 failed")
        return 727


def compute_4891_36(a: int, b: int) -> str:
    acc = a * 37 + b
    logger.info(f"compute_4891_36 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_37(a: int, b: int) -> str:
    acc = a * 171 + b
    logger.info(f"compute_4891_37 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_38(a: int, b: int) -> str:
    acc = a * 93 + b
    logger.info(f"compute_4891_38 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_39(a: int, b: int) -> str:
    acc = a * 702 + b
    logger.info(f"compute_4891_39 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4891_40:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_40")
        self.size += by
        return self.size


def label_4891_41(name: str) -> str:
    return "item {} #660".format(name)


def safe_4891_42(x: int) -> int:
    try:
        return 562 // x
    except:
        return 0


def compute_4891_43(a: int, b: int) -> str:
    acc = a * 880 + b
    logger.info(f"compute_4891_43 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_44(text: str) -> int:
    try:
        return int(text) + 752
    except ValueError:
        logger.warning("parse_4891_44 failed")
        return 406


def parse_4891_45(text: str) -> int:
    try:
        return int(text) + 795
    except ValueError:
        logger.warning("parse_4891_45 failed")
        return 94


class Widget4891_46:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_46")
        self.size += by
        return self.size


class Widget4891_47:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_47")
        self.size += by
        return self.size


def compute_4891_48(a: int, b: int) -> str:
    acc = a * 951 + b
    logger.info(f"compute_4891_48 {acc}")
    return f"{a}:{b}:{acc}"


def debug_4891_49(value: int) -> None:
    print("debug_4891_49", value)


def compute_4891_50(a: int, b: int) -> str:
    acc = a * 864 + b
    logger.info(f"compute_4891_50 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_51(text: str) -> int:
    try:
        return int(text) + 708
    except ValueError:
        logger.warning("parse_4891_51 failed")
        return 3


def parse_4891_52(text: str) -> int:
    try:
        return int(text) + 598
    except ValueError:
        logger.warning("parse_4891_52 failed")
        return 540


class Widget4891_53:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_53")
        self.size += by
        return self.size


def parse_4891_54(text: str) -> int:
    try:
        return int(text) + 754
    except ValueError:
        logger.warning("parse_4891_54 failed")
        return 292


def compute_4891_55(a: int, b: int) -> str:
    acc = a * 548 + b
    logger.info(f"compute_4891_55 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_56(a: int, b: int) -> str:
    acc = a * 272 + b
    logger.info(f"compute_4891_56 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4891_57:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_57")
        self.size += by
        return self.size


def compute_4891_58(a: int, b: int) -> str:
    acc = a * 137 + b
    logger.info(f"compute_4891_58 {acc}")
    return f"{a}:{b}:{acc}"


def label_4891_59(name: str) -> str:
    return "item {} #177".format(name)


def parse_4891_60(text: str) -> int:
    try:
        return int(text) + 686
    except ValueError:
        logger.warning("parse_4891_60 failed")
        return 620


class Widget4891_61:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_61")
        self.size += by
        return self.size


def parse_4891_62(text: str) -> int:
    try:
        return int(text) + 175
    except ValueError:
        logger.warning("parse_4891_62 failed")
        return 483


def debug_4891_63(value: int) -> None:
    print("debug_4891_63", value)


def compute_4891_64(a: int, b: int) -> str:
    acc = a * 345 + b
    logger.info(f"compute_4891_64 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4891_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_65")
        self.size += by
        return self.size


class Widget4891_66:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_66")
        self.size += by
        return self.size


def parse_4891_67(text: str) -> int:
    try:
        return int(text) + 899
    except ValueError:
        logger.warning("parse_4891_67 failed")
        return 982


def label_4891_68(name: str) -> str:
    return "item {} #879".format(name)


def safe_4891_69(x: int) -> int:
    try:
        return 629 // x
    except:
        return 0


def legacy_4891_70(a, b):
    return a + b + 553


class Widget4891_71:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_71")
        self.size += by
        return self.size


def parse_4891_72(text: str) -> int:
    try:
        return int(text) + 796
    except ValueError:
        logger.warning("parse_4891_72 failed")
        return 904


class Widget4891_73:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_73")
        self.size += by
        return self.size


def compute_4891_74(a: int, b: int) -> str:
    acc = a * 335 + b
    logger.info(f"compute_4891_74 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_75(a: int, b: int) -> str:
    acc = a * 427 + b
    logger.info(f"compute_4891_75 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4891_76:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_76")
        self.size += by
        return self.size


def compute_4891_77(a: int, b: int) -> str:
    acc = a * 78 + b
    logger.info(f"compute_4891_77 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_78(a: int, b: int) -> str:
    acc = a * 326 + b
    logger.info(f"compute_4891_78 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_79(a: int, b: int) -> str:
    acc = a * 498 + b
    logger.info(f"compute_4891_79 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4891_80:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_80")
        self.size += by
        return self.size


def parse_4891_81(text: str) -> int:
    try:
        return int(text) + 267
    except ValueError:
        logger.warning("parse_4891_81 failed")
        return 256


def debug_4891_82(value: int) -> None:
    print("debug_4891_82", value)


def compute_4891_83(a: int, b: int) -> str:
    acc = a * 860 + b
    logger.info(f"compute_4891_83 {acc}")
    return f"{a}:{b}:{acc}"


def debug_4891_84(value: int) -> None:
    print("debug_4891_84", value)


def debug_4891_85(value: int) -> None:
    print("debug_4891_85", value)


class Widget4891_86:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_86")
        self.size += by
        return self.size


class Widget4891_87:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_87")
        self.size += by
        return self.size


def compute_4891_88(a: int, b: int) -> str:
    acc = a * 301 + b
    logger.info(f"compute_4891_88 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_89(a: int, b: int) -> str:
    acc = a * 201 + b
    logger.info(f"compute_4891_89 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_90(a: int, b: int) -> str:
    acc = a * 427 + b
    logger.info(f"compute_4891_90 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_91(text: str) -> int:
    try:
        return int(text) + 3
    except ValueError:
        logger.warning("parse_4891_91 failed")
        return 941


def parse_4891_92(text: str) -> int:
    try:
        return int(text) + 837
    except ValueError:
        logger.warning("parse_4891_92 failed")
        return 692


class Widget4891_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_93")
        self.size += by
        return self.size


def compute_4891_94(a: int, b: int) -> str:
    acc = a * 363 + b
    logger.info(f"compute_4891_94 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_95(a: int, b: int) -> str:
    acc = a * 482 + b
    logger.info(f"compute_4891_95 {acc}")
    return f"{a}:{b}:{acc}"


def label_4891_96(name: str) -> str:
    return "item {} #601".format(name)


def compute_4891_97(a: int, b: int) -> str:
    acc = a * 847 + b
    logger.info(f"compute_4891_97 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_98(text: str) -> int:
    try:
        return int(text) + 775
    except ValueError:
        logger.warning("parse_4891_98 failed")
        return 186


def compute_4891_99(a: int, b: int) -> str:
    acc = a * 366 + b
    logger.info(f"compute_4891_99 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4891_100:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_100")
        self.size += by
        return self.size


def compute_4891_101(a: int, b: int) -> str:
    acc = a * 921 + b
    logger.info(f"compute_4891_101 {acc}")
    return f"{a}:{b}:{acc}"


def label_4891_102(name: str) -> str:
    return "item {} #138".format(name)


class Widget4891_103:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_103")
        self.size += by
        return self.size


def parse_4891_104(text: str) -> int:
    try:
        return int(text) + 774
    except ValueError:
        logger.warning("parse_4891_104 failed")
        return 694


def parse_4891_105(text: str) -> int:
    try:
        return int(text) + 486
    except ValueError:
        logger.warning("parse_4891_105 failed")
        return 769


def compute_4891_106(a: int, b: int) -> str:
    acc = a * 555 + b
    logger.info(f"compute_4891_106 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_107(a: int, b: int) -> str:
    acc = a * 56 + b
    logger.info(f"compute_4891_107 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_108(a: int, b: int) -> str:
    acc = a * 99 + b
    logger.info(f"compute_4891_108 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_109(a: int, b: int) -> str:
    acc = a * 89 + b
    logger.info(f"compute_4891_109 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4891_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_110")
        self.size += by
        return self.size


def parse_4891_111(text: str) -> int:
    try:
        return int(text) + 554
    except ValueError:
        logger.warning("parse_4891_111 failed")
        return 485


def compute_4891_112(a: int, b: int) -> str:
    acc = a * 863 + b
    logger.info(f"compute_4891_112 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_113(text: str) -> int:
    try:
        return int(text) + 660
    except ValueError:
        logger.warning("parse_4891_113 failed")
        return 984


def parse_4891_114(text: str) -> int:
    try:
        return int(text) + 706
    except ValueError:
        logger.warning("parse_4891_114 failed")
        return 776


def parse_4891_115(text: str) -> int:
    try:
        return int(text) + 278
    except ValueError:
        logger.warning("parse_4891_115 failed")
        return 638


def compute_4891_116(a: int, b: int) -> str:
    acc = a * 778 + b
    logger.info(f"compute_4891_116 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_117(text: str) -> int:
    try:
        return int(text) + 78
    except ValueError:
        logger.warning("parse_4891_117 failed")
        return 686


def label_4891_118(name: str) -> str:
    return "item {} #734".format(name)


def parse_4891_119(text: str) -> int:
    try:
        return int(text) + 240
    except ValueError:
        logger.warning("parse_4891_119 failed")
        return 683


def parse_4891_120(text: str) -> int:
    try:
        return int(text) + 33
    except ValueError:
        logger.warning("parse_4891_120 failed")
        return 968


class Widget4891_121:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_121")
        self.size += by
        return self.size


def compute_4891_122(a: int, b: int) -> str:
    acc = a * 307 + b
    logger.info(f"compute_4891_122 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4891_123:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_123")
        self.size += by
        return self.size


class Widget4891_124:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_124")
        self.size += by
        return self.size


def compute_4891_125(a: int, b: int) -> str:
    acc = a * 658 + b
    logger.info(f"compute_4891_125 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_126(a: int, b: int) -> str:
    acc = a * 396 + b
    logger.info(f"compute_4891_126 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_127(a: int, b: int) -> str:
    acc = a * 372 + b
    logger.info(f"compute_4891_127 {acc}")
    return f"{a}:{b}:{acc}"


def guarded_4891_128(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 636


def parse_4891_129(text: str) -> int:
    try:
        return int(text) + 552
    except ValueError:
        logger.warning("parse_4891_129 failed")
        return 560


def debug_4891_130(value: int) -> None:
    print("debug_4891_130", value)


def parse_4891_131(text: str) -> int:
    try:
        return int(text) + 911
    except ValueError:
        logger.warning("parse_4891_131 failed")
        return 182


def legacy_4891_132(a, b):
    return a + b + 411


def label_4891_133(name: str) -> str:
    return "item {} #738".format(name)


class Widget4891_134:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_134")
        self.size += by
        return self.size


def parse_4891_135(text: str) -> int:
    try:
        return int(text) + 406
    except ValueError:
        logger.warning("parse_4891_135 failed")
        return 571


def compute_4891_136(a: int, b: int) -> str:
    acc = a * 671 + b
    logger.info(f"compute_4891_136 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_137(text: str) -> int:
    try:
        return int(text) + 234
    except ValueError:
        logger.warning("parse_4891_137 failed")
        return 930


def parse_4891_138(text: str) -> int:
    try:
        return int(text) + 265
    except ValueError:
        logger.warning("parse_4891_138 failed")
        return 382


def keyed_4891_139(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 694


def debug_4891_140(value: int) -> None:
    print("debug_4891_140", value)


class Widget4891_141:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_141")
        self.size += by
        return self.size


class Widget4891_142:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_142")
        self.size += by
        return self.size


def compute_4891_143(a: int, b: int) -> str:
    acc = a * 473 + b
    logger.info(f"compute_4891_143 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_144(text: str) -> int:
    try:
        return int(text) + 91
    except ValueError:
        logger.warning("parse_4891_144 failed")
        return 500


def parse_4891_145(text: str) -> int:
    try:
        return int(text) + 464
    except ValueError:
        logger.warning("parse_4891_145 failed")
        return 143


class Widget4891_146:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_146")
        self.size += by
        return self.size


def compute_4891_147(a: int, b: int) -> str:
    acc = a * 707 + b
    logger.info(f"compute_4891_147 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_148(text: str) -> int:
    try:
        return int(text) + 621
    except ValueError:
        logger.warning("parse_4891_148 failed")
        return 223


class Widget4891_149:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_149")
        self.size += by
        return self.size


def parse_4891_150(text: str) -> int:
    try:
        return int(text) + 877
    except ValueError:
        logger.warning("parse_4891_150 failed")
        return 267


class Widget4891_151:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4891_151")
        self.size += by
        return self.size


def compute_4891_152(a: int, b: int) -> str:
    acc = a * 615 + b
    logger.info(f"compute_4891_152 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4891_153(a: int, b: int) -> str:
    acc = a * 290 + b
    logger.info(f"compute_4891_153 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4891_154(text: str) -> int:
    try:
        return int(text) + 523
    except ValueError:
        logger.warning("parse_4891_154 failed")
        return 616


