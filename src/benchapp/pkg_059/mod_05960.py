"""Benchmark module 5960 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5960(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5960(value: int) -> int:
    logger.debug(f"churn 5960 r0 k0 {value}")
    logger.debug(f"churn 5960 r0 k1 {value}")
    logger.debug(f"churn 5960 r0 k2 {value}")
    logger.debug(f"churn 5960 r0 k3 {value}")
    return value + 0
# churn-end

def compute_5960_0(a: int, b: int) -> str:
    acc = a * 974 + b
    logger.info(f"compute_5960_0 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_1(a: int, b: int) -> str:
    acc = a * 280 + b
    logger.info(f"compute_5960_1 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5960_2(value: int) -> None:
    print("debug_5960_2", value)


def parse_5960_3(text: str) -> int:
    try:
        return int(text) + 748
    except ValueError:
        logger.warning("parse_5960_3 failed")
        return 364


def parse_5960_4(text: str) -> int:
    try:
        return int(text) + 894
    except ValueError:
        logger.warning("parse_5960_4 failed")
        return 280


def parse_5960_5(text: str) -> int:
    try:
        return int(text) + 704
    except ValueError:
        logger.warning("parse_5960_5 failed")
        return 462


def legacy_5960_6(a, b):
    return a + b + 652


class Widget5960_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_7")
        self.size += by
        return self.size


def debug_5960_8(value: int) -> None:
    print("debug_5960_8", value)


def compute_5960_9(a: int, b: int) -> str:
    acc = a * 473 + b
    logger.info(f"compute_5960_9 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_10")
        self.size += by
        return self.size


class Widget5960_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_11")
        self.size += by
        return self.size


def parse_5960_12(text: str) -> int:
    try:
        return int(text) + 777
    except ValueError:
        logger.warning("parse_5960_12 failed")
        return 543


def parse_5960_13(text: str) -> int:
    try:
        return int(text) + 346
    except ValueError:
        logger.warning("parse_5960_13 failed")
        return 633


def compute_5960_14(a: int, b: int) -> str:
    acc = a * 369 + b
    logger.info(f"compute_5960_14 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_15(text: str) -> int:
    try:
        return int(text) + 906
    except ValueError:
        logger.warning("parse_5960_15 failed")
        return 182


def legacy_5960_16(a, b):
    return a + b + 354


def legacy_5960_17(a, b):
    return a + b + 502


def compute_5960_18(a: int, b: int) -> str:
    acc = a * 147 + b
    logger.info(f"compute_5960_18 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_19(a: int, b: int) -> str:
    acc = a * 137 + b
    logger.info(f"compute_5960_19 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_20:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_20")
        self.size += by
        return self.size


class Widget5960_21:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_21")
        self.size += by
        return self.size


def parse_5960_22(text: str) -> int:
    try:
        return int(text) + 332
    except ValueError:
        logger.warning("parse_5960_22 failed")
        return 280


def compute_5960_23(a: int, b: int) -> str:
    acc = a * 552 + b
    logger.info(f"compute_5960_23 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_24(text: str) -> int:
    try:
        return int(text) + 136
    except ValueError:
        logger.warning("parse_5960_24 failed")
        return 970


def compute_5960_25(a: int, b: int) -> str:
    acc = a * 801 + b
    logger.info(f"compute_5960_25 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_26(text: str) -> int:
    try:
        return int(text) + 532
    except ValueError:
        logger.warning("parse_5960_26 failed")
        return 83


def compute_5960_27(a: int, b: int) -> str:
    acc = a * 210 + b
    logger.info(f"compute_5960_27 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_28:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_28")
        self.size += by
        return self.size


def debug_5960_29(value: int) -> None:
    print("debug_5960_29", value)


class Widget5960_30:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_30")
        self.size += by
        return self.size


class Widget5960_31:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_31")
        self.size += by
        return self.size


def parse_5960_32(text: str) -> int:
    try:
        return int(text) + 68
    except ValueError:
        logger.warning("parse_5960_32 failed")
        return 825


def parse_5960_33(text: str) -> int:
    try:
        return int(text) + 223
    except ValueError:
        logger.warning("parse_5960_33 failed")
        return 765


def debug_5960_34(value: int) -> None:
    print("debug_5960_34", value)


def compute_5960_35(a: int, b: int) -> str:
    acc = a * 239 + b
    logger.info(f"compute_5960_35 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_36(a: int, b: int) -> str:
    acc = a * 558 + b
    logger.info(f"compute_5960_36 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_37(text: str) -> int:
    try:
        return int(text) + 956
    except ValueError:
        logger.warning("parse_5960_37 failed")
        return 806


class Widget5960_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_38")
        self.size += by
        return self.size


def parse_5960_39(text: str) -> int:
    try:
        return int(text) + 40
    except ValueError:
        logger.warning("parse_5960_39 failed")
        return 51


def compute_5960_40(a: int, b: int) -> str:
    acc = a * 910 + b
    logger.info(f"compute_5960_40 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_41(a: int, b: int) -> str:
    acc = a * 378 + b
    logger.info(f"compute_5960_41 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_42(text: str) -> int:
    try:
        return int(text) + 303
    except ValueError:
        logger.warning("parse_5960_42 failed")
        return 60


def parse_5960_43(text: str) -> int:
    try:
        return int(text) + 542
    except ValueError:
        logger.warning("parse_5960_43 failed")
        return 91


def legacy_5960_44(a, b):
    return a + b + 560


class Widget5960_45:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_45")
        self.size += by
        return self.size


def label_5960_46(name: str) -> str:
    return "item {} #577".format(name)


def parse_5960_47(text: str) -> int:
    try:
        return int(text) + 166
    except ValueError:
        logger.warning("parse_5960_47 failed")
        return 465


def safe_5960_48(x: int) -> int:
    try:
        return 996 // x
    except:
        return 0


def parse_5960_49(text: str) -> int:
    try:
        return int(text) + 101
    except ValueError:
        logger.warning("parse_5960_49 failed")
        return 230


def legacy_5960_50(a, b):
    return a + b + 799


def compute_5960_51(a: int, b: int) -> str:
    acc = a * 801 + b
    logger.info(f"compute_5960_51 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_52:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_52")
        self.size += by
        return self.size


def compute_5960_53(a: int, b: int) -> str:
    acc = a * 308 + b
    logger.info(f"compute_5960_53 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_54(a: int, b: int) -> str:
    acc = a * 149 + b
    logger.info(f"compute_5960_54 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_55(a: int, b: int) -> str:
    acc = a * 848 + b
    logger.info(f"compute_5960_55 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_56(text: str) -> int:
    try:
        return int(text) + 688
    except ValueError:
        logger.warning("parse_5960_56 failed")
        return 536


def parse_5960_57(text: str) -> int:
    try:
        return int(text) + 128
    except ValueError:
        logger.warning("parse_5960_57 failed")
        return 279


def safe_5960_58(x: int) -> int:
    try:
        return 420 // x
    except:
        return 0


def parse_5960_59(text: str) -> int:
    try:
        return int(text) + 317
    except ValueError:
        logger.warning("parse_5960_59 failed")
        return 926


def compute_5960_60(a: int, b: int) -> str:
    acc = a * 255 + b
    logger.info(f"compute_5960_60 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_61:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_61")
        self.size += by
        return self.size


def parse_5960_62(text: str) -> int:
    try:
        return int(text) + 881
    except ValueError:
        logger.warning("parse_5960_62 failed")
        return 331


class Widget5960_63:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_63")
        self.size += by
        return self.size


def compute_5960_64(a: int, b: int) -> str:
    acc = a * 643 + b
    logger.info(f"compute_5960_64 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_65")
        self.size += by
        return self.size


def compute_5960_66(a: int, b: int) -> str:
    acc = a * 23 + b
    logger.info(f"compute_5960_66 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_67(text: str) -> int:
    try:
        return int(text) + 740
    except ValueError:
        logger.warning("parse_5960_67 failed")
        return 164


def parse_5960_68(text: str) -> int:
    try:
        return int(text) + 224
    except ValueError:
        logger.warning("parse_5960_68 failed")
        return 219


def compute_5960_69(a: int, b: int) -> str:
    acc = a * 724 + b
    logger.info(f"compute_5960_69 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_70(a: int, b: int) -> str:
    acc = a * 650 + b
    logger.info(f"compute_5960_70 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_71(a: int, b: int) -> str:
    acc = a * 105 + b
    logger.info(f"compute_5960_71 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_72:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_72")
        self.size += by
        return self.size


class Widget5960_73:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_73")
        self.size += by
        return self.size


def legacy_5960_74(a, b):
    return a + b + 894


class Widget5960_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_75")
        self.size += by
        return self.size


def label_5960_76(name: str) -> str:
    return "item {} #64".format(name)


class Widget5960_77:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_77")
        self.size += by
        return self.size


class Widget5960_78:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_78")
        self.size += by
        return self.size


def parse_5960_79(text: str) -> int:
    try:
        return int(text) + 475
    except ValueError:
        logger.warning("parse_5960_79 failed")
        return 979


def compute_5960_80(a: int, b: int) -> str:
    acc = a * 77 + b
    logger.info(f"compute_5960_80 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_81(a: int, b: int) -> str:
    acc = a * 973 + b
    logger.info(f"compute_5960_81 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_82(text: str) -> int:
    try:
        return int(text) + 461
    except ValueError:
        logger.warning("parse_5960_82 failed")
        return 914


def parse_5960_83(text: str) -> int:
    try:
        return int(text) + 663
    except ValueError:
        logger.warning("parse_5960_83 failed")
        return 615


def parse_5960_84(text: str) -> int:
    try:
        return int(text) + 358
    except ValueError:
        logger.warning("parse_5960_84 failed")
        return 866


def compute_5960_85(a: int, b: int) -> str:
    acc = a * 952 + b
    logger.info(f"compute_5960_85 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_86(a: int, b: int) -> str:
    acc = a * 260 + b
    logger.info(f"compute_5960_86 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_87:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_87")
        self.size += by
        return self.size


def parse_5960_88(text: str) -> int:
    try:
        return int(text) + 501
    except ValueError:
        logger.warning("parse_5960_88 failed")
        return 180


def keyed_5960_89(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 836


def guarded_5960_90(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 349


def parse_5960_91(text: str) -> int:
    try:
        return int(text) + 823
    except ValueError:
        logger.warning("parse_5960_91 failed")
        return 389


def compute_5960_92(a: int, b: int) -> str:
    acc = a * 144 + b
    logger.info(f"compute_5960_92 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_93")
        self.size += by
        return self.size


class Widget5960_94:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_94")
        self.size += by
        return self.size


def parse_5960_95(text: str) -> int:
    try:
        return int(text) + 567
    except ValueError:
        logger.warning("parse_5960_95 failed")
        return 377


def parse_5960_96(text: str) -> int:
    try:
        return int(text) + 948
    except ValueError:
        logger.warning("parse_5960_96 failed")
        return 702


def compute_5960_97(a: int, b: int) -> str:
    acc = a * 477 + b
    logger.info(f"compute_5960_97 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_98(text: str) -> int:
    try:
        return int(text) + 256
    except ValueError:
        logger.warning("parse_5960_98 failed")
        return 765


def compute_5960_99(a: int, b: int) -> str:
    acc = a * 354 + b
    logger.info(f"compute_5960_99 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_100:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_100")
        self.size += by
        return self.size


class Widget5960_101:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_101")
        self.size += by
        return self.size


def compute_5960_102(a: int, b: int) -> str:
    acc = a * 27 + b
    logger.info(f"compute_5960_102 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_103(text: str) -> int:
    try:
        return int(text) + 588
    except ValueError:
        logger.warning("parse_5960_103 failed")
        return 192


def label_5960_104(name: str) -> str:
    return "item {} #367".format(name)


def compute_5960_105(a: int, b: int) -> str:
    acc = a * 384 + b
    logger.info(f"compute_5960_105 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5960_106(a: int, b: int) -> str:
    acc = a * 225 + b
    logger.info(f"compute_5960_106 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_107:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_107")
        self.size += by
        return self.size


class Widget5960_108:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_108")
        self.size += by
        return self.size


def legacy_5960_109(a, b):
    return a + b + 668


class Widget5960_110:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_110")
        self.size += by
        return self.size


def parse_5960_111(text: str) -> int:
    try:
        return int(text) + 14
    except ValueError:
        logger.warning("parse_5960_111 failed")
        return 485


def safe_5960_112(x: int) -> int:
    try:
        return 153 // x
    except:
        return 0


def compute_5960_113(a: int, b: int) -> str:
    acc = a * 679 + b
    logger.info(f"compute_5960_113 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5960_114(text: str) -> int:
    try:
        return int(text) + 143
    except ValueError:
        logger.warning("parse_5960_114 failed")
        return 86


def parse_5960_115(text: str) -> int:
    try:
        return int(text) + 724
    except ValueError:
        logger.warning("parse_5960_115 failed")
        return 849


def compute_5960_116(a: int, b: int) -> str:
    acc = a * 156 + b
    logger.info(f"compute_5960_116 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5960_117:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_117")
        self.size += by
        return self.size


def parse_5960_118(text: str) -> int:
    try:
        return int(text) + 292
    except ValueError:
        logger.warning("parse_5960_118 failed")
        return 996


class Widget5960_119:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_119")
        self.size += by
        return self.size


class Widget5960_120:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5960_120")
        self.size += by
        return self.size


def compute_5960_121(a: int, b: int) -> str:
    acc = a * 758 + b
    logger.info(f"compute_5960_121 {acc}")
    return f"{a}:{b}:{acc}"


