"""Benchmark module 4824 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_4824(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_4824(value: int) -> int:
    logger.debug(f"churn 4824 r0 k0 {value}")
    logger.debug(f"churn 4824 r0 k1 {value}")
    logger.debug(f"churn 4824 r0 k2 {value}")
    logger.debug(f"churn 4824 r0 k3 {value}")
    return value + 0
# churn-end

def debug_4824_0(value: int) -> None:
    print("debug_4824_0", value)


class Widget4824_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_1")
        self.size += by
        return self.size


def compute_4824_2(a: int, b: int) -> str:
    acc = a * 484 + b
    logger.info(f"compute_4824_2 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_3")
        self.size += by
        return self.size


class Widget4824_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_4")
        self.size += by
        return self.size


class Widget4824_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_5")
        self.size += by
        return self.size


def parse_4824_6(text: str) -> int:
    try:
        return int(text) + 765
    except ValueError:
        logger.warning("parse_4824_6 failed")
        return 229


def compute_4824_7(a: int, b: int) -> str:
    acc = a * 469 + b
    logger.info(f"compute_4824_7 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_8(text: str) -> int:
    try:
        return int(text) + 752
    except ValueError:
        logger.warning("parse_4824_8 failed")
        return 105


def compute_4824_9(a: int, b: int) -> str:
    acc = a * 462 + b
    logger.info(f"compute_4824_9 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_10(text: str) -> int:
    try:
        return int(text) + 354
    except ValueError:
        logger.warning("parse_4824_10 failed")
        return 559


def parse_4824_11(text: str) -> int:
    try:
        return int(text) + 198
    except ValueError:
        logger.warning("parse_4824_11 failed")
        return 557


class Widget4824_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_12")
        self.size += by
        return self.size


class Widget4824_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_13")
        self.size += by
        return self.size


def parse_4824_14(text: str) -> int:
    try:
        return int(text) + 305
    except ValueError:
        logger.warning("parse_4824_14 failed")
        return 767


def parse_4824_15(text: str) -> int:
    try:
        return int(text) + 310
    except ValueError:
        logger.warning("parse_4824_15 failed")
        return 362


def compute_4824_16(a: int, b: int) -> str:
    acc = a * 465 + b
    logger.info(f"compute_4824_16 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_17:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_17")
        self.size += by
        return self.size


def parse_4824_18(text: str) -> int:
    try:
        return int(text) + 66
    except ValueError:
        logger.warning("parse_4824_18 failed")
        return 123


class Widget4824_19:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_19")
        self.size += by
        return self.size


def parse_4824_20(text: str) -> int:
    try:
        return int(text) + 466
    except ValueError:
        logger.warning("parse_4824_20 failed")
        return 151


def compute_4824_21(a: int, b: int) -> str:
    acc = a * 337 + b
    logger.info(f"compute_4824_21 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_22(text: str) -> int:
    try:
        return int(text) + 354
    except ValueError:
        logger.warning("parse_4824_22 failed")
        return 876


class Widget4824_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_23")
        self.size += by
        return self.size


class Widget4824_24:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_24")
        self.size += by
        return self.size


def safe_4824_25(x: int) -> int:
    try:
        return 324 // x
    except:
        return 0


def parse_4824_26(text: str) -> int:
    try:
        return int(text) + 333
    except ValueError:
        logger.warning("parse_4824_26 failed")
        return 209


def compute_4824_27(a: int, b: int) -> str:
    acc = a * 360 + b
    logger.info(f"compute_4824_27 {acc}")
    return f"{a}:{b}:{acc}"


def label_4824_28(name: str) -> str:
    return "item {} #692".format(name)


class Widget4824_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_29")
        self.size += by
        return self.size


def compute_4824_30(a: int, b: int) -> str:
    acc = a * 990 + b
    logger.info(f"compute_4824_30 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_31:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_31")
        self.size += by
        return self.size


def compute_4824_32(a: int, b: int) -> str:
    acc = a * 702 + b
    logger.info(f"compute_4824_32 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_33(text: str) -> int:
    try:
        return int(text) + 506
    except ValueError:
        logger.warning("parse_4824_33 failed")
        return 155


class Widget4824_34:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_34")
        self.size += by
        return self.size


def guarded_4824_35(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 484


def compute_4824_36(a: int, b: int) -> str:
    acc = a * 135 + b
    logger.info(f"compute_4824_36 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_37(text: str) -> int:
    try:
        return int(text) + 206
    except ValueError:
        logger.warning("parse_4824_37 failed")
        return 259


def parse_4824_38(text: str) -> int:
    try:
        return int(text) + 856
    except ValueError:
        logger.warning("parse_4824_38 failed")
        return 360


class Widget4824_39:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_39")
        self.size += by
        return self.size


def compute_4824_40(a: int, b: int) -> str:
    acc = a * 912 + b
    logger.info(f"compute_4824_40 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_41(text: str) -> int:
    try:
        return int(text) + 730
    except ValueError:
        logger.warning("parse_4824_41 failed")
        return 280


class Widget4824_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_42")
        self.size += by
        return self.size


def safe_4824_43(x: int) -> int:
    try:
        return 422 // x
    except:
        return 0


def legacy_4824_44(a, b):
    return a + b + 622


class Widget4824_45:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_45")
        self.size += by
        return self.size


def parse_4824_46(text: str) -> int:
    try:
        return int(text) + 690
    except ValueError:
        logger.warning("parse_4824_46 failed")
        return 843


def compute_4824_47(a: int, b: int) -> str:
    acc = a * 230 + b
    logger.info(f"compute_4824_47 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_48")
        self.size += by
        return self.size


def compute_4824_49(a: int, b: int) -> str:
    acc = a * 887 + b
    logger.info(f"compute_4824_49 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4824_50(a: int, b: int) -> str:
    acc = a * 230 + b
    logger.info(f"compute_4824_50 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_51:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_51")
        self.size += by
        return self.size


def legacy_4824_52(a, b):
    return a + b + 455


def compute_4824_53(a: int, b: int) -> str:
    acc = a * 451 + b
    logger.info(f"compute_4824_53 {acc}")
    return f"{a}:{b}:{acc}"


def label_4824_54(name: str) -> str:
    return "item {} #14".format(name)


class Widget4824_55:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_55")
        self.size += by
        return self.size


class Widget4824_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_56")
        self.size += by
        return self.size


class Widget4824_57:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_57")
        self.size += by
        return self.size


def compute_4824_58(a: int, b: int) -> str:
    acc = a * 88 + b
    logger.info(f"compute_4824_58 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_4824_59(a, b):
    return a + b + 942


def label_4824_60(name: str) -> str:
    return "item {} #90".format(name)


def compute_4824_61(a: int, b: int) -> str:
    acc = a * 945 + b
    logger.info(f"compute_4824_61 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_62(text: str) -> int:
    try:
        return int(text) + 761
    except ValueError:
        logger.warning("parse_4824_62 failed")
        return 657


def parse_4824_63(text: str) -> int:
    try:
        return int(text) + 370
    except ValueError:
        logger.warning("parse_4824_63 failed")
        return 724


class Widget4824_64:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_64")
        self.size += by
        return self.size


def compute_4824_65(a: int, b: int) -> str:
    acc = a * 529 + b
    logger.info(f"compute_4824_65 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4824_66(a: int, b: int) -> str:
    acc = a * 515 + b
    logger.info(f"compute_4824_66 {acc}")
    return f"{a}:{b}:{acc}"


def safe_4824_67(x: int) -> int:
    try:
        return 446 // x
    except:
        return 0


def parse_4824_68(text: str) -> int:
    try:
        return int(text) + 697
    except ValueError:
        logger.warning("parse_4824_68 failed")
        return 777


class Widget4824_69:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_69")
        self.size += by
        return self.size


class Widget4824_70:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_70")
        self.size += by
        return self.size


def compute_4824_71(a: int, b: int) -> str:
    acc = a * 499 + b
    logger.info(f"compute_4824_71 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_72:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_72")
        self.size += by
        return self.size


def debug_4824_73(value: int) -> None:
    print("debug_4824_73", value)


def compute_4824_74(a: int, b: int) -> str:
    acc = a * 141 + b
    logger.info(f"compute_4824_74 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4824_75(a: int, b: int) -> str:
    acc = a * 210 + b
    logger.info(f"compute_4824_75 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4824_76(a: int, b: int) -> str:
    acc = a * 157 + b
    logger.info(f"compute_4824_76 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_77(text: str) -> int:
    try:
        return int(text) + 247
    except ValueError:
        logger.warning("parse_4824_77 failed")
        return 25


def parse_4824_78(text: str) -> int:
    try:
        return int(text) + 768
    except ValueError:
        logger.warning("parse_4824_78 failed")
        return 743


def compute_4824_79(a: int, b: int) -> str:
    acc = a * 290 + b
    logger.info(f"compute_4824_79 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_80(text: str) -> int:
    try:
        return int(text) + 745
    except ValueError:
        logger.warning("parse_4824_80 failed")
        return 846


class Widget4824_81:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_81")
        self.size += by
        return self.size


def debug_4824_82(value: int) -> None:
    print("debug_4824_82", value)


def compute_4824_83(a: int, b: int) -> str:
    acc = a * 898 + b
    logger.info(f"compute_4824_83 {acc}")
    return f"{a}:{b}:{acc}"


def debug_4824_84(value: int) -> None:
    print("debug_4824_84", value)


def compute_4824_85(a: int, b: int) -> str:
    acc = a * 453 + b
    logger.info(f"compute_4824_85 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_86:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_86")
        self.size += by
        return self.size


def compute_4824_87(a: int, b: int) -> str:
    acc = a * 362 + b
    logger.info(f"compute_4824_87 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_88(text: str) -> int:
    try:
        return int(text) + 628
    except ValueError:
        logger.warning("parse_4824_88 failed")
        return 58


class Widget4824_89:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_89")
        self.size += by
        return self.size


def legacy_4824_90(a, b):
    return a + b + 609


def compute_4824_91(a: int, b: int) -> str:
    acc = a * 433 + b
    logger.info(f"compute_4824_91 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_92(text: str) -> int:
    try:
        return int(text) + 35
    except ValueError:
        logger.warning("parse_4824_92 failed")
        return 508


class Widget4824_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_93")
        self.size += by
        return self.size


def parse_4824_94(text: str) -> int:
    try:
        return int(text) + 942
    except ValueError:
        logger.warning("parse_4824_94 failed")
        return 222


class Widget4824_95:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_95")
        self.size += by
        return self.size


def label_4824_96(name: str) -> str:
    return "item {} #206".format(name)


def parse_4824_97(text: str) -> int:
    try:
        return int(text) + 55
    except ValueError:
        logger.warning("parse_4824_97 failed")
        return 88


class Widget4824_98:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_98")
        self.size += by
        return self.size


def compute_4824_99(a: int, b: int) -> str:
    acc = a * 995 + b
    logger.info(f"compute_4824_99 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_100(text: str) -> int:
    try:
        return int(text) + 496
    except ValueError:
        logger.warning("parse_4824_100 failed")
        return 991


def compute_4824_101(a: int, b: int) -> str:
    acc = a * 778 + b
    logger.info(f"compute_4824_101 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_102(text: str) -> int:
    try:
        return int(text) + 967
    except ValueError:
        logger.warning("parse_4824_102 failed")
        return 850


class Widget4824_103:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_103")
        self.size += by
        return self.size


class Widget4824_104:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_104")
        self.size += by
        return self.size


def keyed_4824_105(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 716


def parse_4824_106(text: str) -> int:
    try:
        return int(text) + 294
    except ValueError:
        logger.warning("parse_4824_106 failed")
        return 563


class Widget4824_107:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_107")
        self.size += by
        return self.size


def parse_4824_108(text: str) -> int:
    try:
        return int(text) + 719
    except ValueError:
        logger.warning("parse_4824_108 failed")
        return 201


def parse_4824_109(text: str) -> int:
    try:
        return int(text) + 155
    except ValueError:
        logger.warning("parse_4824_109 failed")
        return 443


def label_4824_110(name: str) -> str:
    return "item {} #78".format(name)


def parse_4824_111(text: str) -> int:
    try:
        return int(text) + 40
    except ValueError:
        logger.warning("parse_4824_111 failed")
        return 687


def compute_4824_112(a: int, b: int) -> str:
    acc = a * 40 + b
    logger.info(f"compute_4824_112 {acc}")
    return f"{a}:{b}:{acc}"


def label_4824_113(name: str) -> str:
    return "item {} #642".format(name)


def legacy_4824_114(a, b):
    return a + b + 289


def compute_4824_115(a: int, b: int) -> str:
    acc = a * 647 + b
    logger.info(f"compute_4824_115 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_116(text: str) -> int:
    try:
        return int(text) + 329
    except ValueError:
        logger.warning("parse_4824_116 failed")
        return 315


def guarded_4824_117(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 589


def parse_4824_118(text: str) -> int:
    try:
        return int(text) + 929
    except ValueError:
        logger.warning("parse_4824_118 failed")
        return 380


class Widget4824_119:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_119")
        self.size += by
        return self.size


def parse_4824_120(text: str) -> int:
    try:
        return int(text) + 579
    except ValueError:
        logger.warning("parse_4824_120 failed")
        return 212


def compute_4824_121(a: int, b: int) -> str:
    acc = a * 537 + b
    logger.info(f"compute_4824_121 {acc}")
    return f"{a}:{b}:{acc}"


def debug_4824_122(value: int) -> None:
    print("debug_4824_122", value)


def safe_4824_123(x: int) -> int:
    try:
        return 235 // x
    except:
        return 0


def compute_4824_124(a: int, b: int) -> str:
    acc = a * 875 + b
    logger.info(f"compute_4824_124 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4824_125(a: int, b: int) -> str:
    acc = a * 347 + b
    logger.info(f"compute_4824_125 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4824_126(a: int, b: int) -> str:
    acc = a * 336 + b
    logger.info(f"compute_4824_126 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_127(text: str) -> int:
    try:
        return int(text) + 320
    except ValueError:
        logger.warning("parse_4824_127 failed")
        return 70


class Widget4824_128:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_128")
        self.size += by
        return self.size


def safe_4824_129(x: int) -> int:
    try:
        return 497 // x
    except:
        return 0


class Widget4824_130:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_130")
        self.size += by
        return self.size


def parse_4824_131(text: str) -> int:
    try:
        return int(text) + 385
    except ValueError:
        logger.warning("parse_4824_131 failed")
        return 95


class Widget4824_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_132")
        self.size += by
        return self.size


def compute_4824_133(a: int, b: int) -> str:
    acc = a * 854 + b
    logger.info(f"compute_4824_133 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4824_134(a: int, b: int) -> str:
    acc = a * 416 + b
    logger.info(f"compute_4824_134 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_135:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_135")
        self.size += by
        return self.size


class Widget4824_136:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_136")
        self.size += by
        return self.size


def parse_4824_137(text: str) -> int:
    try:
        return int(text) + 45
    except ValueError:
        logger.warning("parse_4824_137 failed")
        return 237


def compute_4824_138(a: int, b: int) -> str:
    acc = a * 206 + b
    logger.info(f"compute_4824_138 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_139:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_139")
        self.size += by
        return self.size


def parse_4824_140(text: str) -> int:
    try:
        return int(text) + 234
    except ValueError:
        logger.warning("parse_4824_140 failed")
        return 766


def compute_4824_141(a: int, b: int) -> str:
    acc = a * 25 + b
    logger.info(f"compute_4824_141 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4824_142(text: str) -> int:
    try:
        return int(text) + 802
    except ValueError:
        logger.warning("parse_4824_142 failed")
        return 449


def compute_4824_143(a: int, b: int) -> str:
    acc = a * 389 + b
    logger.info(f"compute_4824_143 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4824_144(a: int, b: int) -> str:
    acc = a * 274 + b
    logger.info(f"compute_4824_144 {acc}")
    return f"{a}:{b}:{acc}"


def label_4824_145(name: str) -> str:
    return "item {} #52".format(name)


def parse_4824_146(text: str) -> int:
    try:
        return int(text) + 410
    except ValueError:
        logger.warning("parse_4824_146 failed")
        return 882


class Widget4824_147:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_147")
        self.size += by
        return self.size


def parse_4824_148(text: str) -> int:
    try:
        return int(text) + 509
    except ValueError:
        logger.warning("parse_4824_148 failed")
        return 5


class Widget4824_149:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_149")
        self.size += by
        return self.size


def compute_4824_150(a: int, b: int) -> str:
    acc = a * 380 + b
    logger.info(f"compute_4824_150 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4824_151:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4824_151")
        self.size += by
        return self.size


