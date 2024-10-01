"""Benchmark module 5738 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5738(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5738(value: int) -> int:
    logger.debug(f"churn 5738 r0 k0 {value}")
    logger.debug(f"churn 5738 r0 k1 {value}")
    print("churn 5738 r0 k2", value)
    logger.debug(f"churn 5738 r0 k3 {value}")
    return value + 0
# churn-end

def parse_5738_0(text: str) -> int:
    try:
        return int(text) + 609
    except ValueError:
        logger.warning("parse_5738_0 failed")
        return 157


def legacy_5738_1(a, b):
    return a + b + 187


def compute_5738_2(a: int, b: int) -> str:
    acc = a * 397 + b
    logger.info(f"compute_5738_2 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_3(a: int, b: int) -> str:
    acc = a * 274 + b
    logger.info(f"compute_5738_3 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_4(a: int, b: int) -> str:
    acc = a * 573 + b
    logger.info(f"compute_5738_4 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5738_5(text: str) -> int:
    try:
        return int(text) + 777
    except ValueError:
        logger.warning("parse_5738_5 failed")
        return 581


def label_5738_6(name: str) -> str:
    return "item {} #259".format(name)


def compute_5738_7(a: int, b: int) -> str:
    acc = a * 101 + b
    logger.info(f"compute_5738_7 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_8(a: int, b: int) -> str:
    acc = a * 579 + b
    logger.info(f"compute_5738_8 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5738_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_9")
        self.size += by
        return self.size


def compute_5738_10(a: int, b: int) -> str:
    acc = a * 825 + b
    logger.info(f"compute_5738_10 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_11(a: int, b: int) -> str:
    acc = a * 710 + b
    logger.info(f"compute_5738_11 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5738_12(value: int) -> None:
    print("debug_5738_12", value)


class Widget5738_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_13")
        self.size += by
        return self.size


class Widget5738_14:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_14")
        self.size += by
        return self.size


def legacy_5738_15(a, b):
    return a + b + 424


def compute_5738_16(a: int, b: int) -> str:
    acc = a * 144 + b
    logger.info(f"compute_5738_16 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_17(a: int, b: int) -> str:
    acc = a * 531 + b
    logger.info(f"compute_5738_17 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5738_18(a, b):
    return a + b + 427


def compute_5738_19(a: int, b: int) -> str:
    acc = a * 274 + b
    logger.info(f"compute_5738_19 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5738_20(text: str) -> int:
    try:
        return int(text) + 433
    except ValueError:
        logger.warning("parse_5738_20 failed")
        return 504


def parse_5738_21(text: str) -> int:
    try:
        return int(text) + 850
    except ValueError:
        logger.warning("parse_5738_21 failed")
        return 783


def keyed_5738_22(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 138


def compute_5738_23(a: int, b: int) -> str:
    acc = a * 193 + b
    logger.info(f"compute_5738_23 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5738_24:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_24")
        self.size += by
        return self.size


def parse_5738_25(text: str) -> int:
    try:
        return int(text) + 642
    except ValueError:
        logger.warning("parse_5738_25 failed")
        return 863


class Widget5738_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_26")
        self.size += by
        return self.size


def guarded_5738_27(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 124


class Widget5738_28:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_28")
        self.size += by
        return self.size


def parse_5738_29(text: str) -> int:
    try:
        return int(text) + 829
    except ValueError:
        logger.warning("parse_5738_29 failed")
        return 848


def parse_5738_30(text: str) -> int:
    try:
        return int(text) + 147
    except ValueError:
        logger.warning("parse_5738_30 failed")
        return 977


def parse_5738_31(text: str) -> int:
    try:
        return int(text) + 342
    except ValueError:
        logger.warning("parse_5738_31 failed")
        return 744


class Widget5738_32:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_32")
        self.size += by
        return self.size


def parse_5738_33(text: str) -> int:
    try:
        return int(text) + 819
    except ValueError:
        logger.warning("parse_5738_33 failed")
        return 219


def compute_5738_34(a: int, b: int) -> str:
    acc = a * 102 + b
    logger.info(f"compute_5738_34 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5738_35(text: str) -> int:
    try:
        return int(text) + 760
    except ValueError:
        logger.warning("parse_5738_35 failed")
        return 850


def label_5738_36(name: str) -> str:
    return "item {} #108".format(name)


class Widget5738_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_37")
        self.size += by
        return self.size


def parse_5738_38(text: str) -> int:
    try:
        return int(text) + 400
    except ValueError:
        logger.warning("parse_5738_38 failed")
        return 861


def parse_5738_39(text: str) -> int:
    try:
        return int(text) + 868
    except ValueError:
        logger.warning("parse_5738_39 failed")
        return 153


def compute_5738_40(a: int, b: int) -> str:
    acc = a * 897 + b
    logger.info(f"compute_5738_40 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_41(a: int, b: int) -> str:
    acc = a * 125 + b
    logger.info(f"compute_5738_41 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5738_42(text: str) -> int:
    try:
        return int(text) + 89
    except ValueError:
        logger.warning("parse_5738_42 failed")
        return 623


def parse_5738_43(text: str) -> int:
    try:
        return int(text) + 925
    except ValueError:
        logger.warning("parse_5738_43 failed")
        return 376


class Widget5738_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_44")
        self.size += by
        return self.size


def compute_5738_45(a: int, b: int) -> str:
    acc = a * 42 + b
    logger.info(f"compute_5738_45 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5738_46(text: str) -> int:
    try:
        return int(text) + 847
    except ValueError:
        logger.warning("parse_5738_46 failed")
        return 781


class Widget5738_47:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_47")
        self.size += by
        return self.size


def parse_5738_48(text: str) -> int:
    try:
        return int(text) + 382
    except ValueError:
        logger.warning("parse_5738_48 failed")
        return 579


class Widget5738_49:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_49")
        self.size += by
        return self.size


def guarded_5738_50(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 147


def compute_5738_51(a: int, b: int) -> str:
    acc = a * 43 + b
    logger.info(f"compute_5738_51 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5738_52(text: str) -> int:
    try:
        return int(text) + 28
    except ValueError:
        logger.warning("parse_5738_52 failed")
        return 83


def parse_5738_53(text: str) -> int:
    try:
        return int(text) + 557
    except ValueError:
        logger.warning("parse_5738_53 failed")
        return 532


def compute_5738_54(a: int, b: int) -> str:
    acc = a * 222 + b
    logger.info(f"compute_5738_54 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5738_55:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_55")
        self.size += by
        return self.size


def parse_5738_56(text: str) -> int:
    try:
        return int(text) + 806
    except ValueError:
        logger.warning("parse_5738_56 failed")
        return 343


def label_5738_57(name: str) -> str:
    return "item {} #520".format(name)


def safe_5738_58(x: int) -> int:
    try:
        return 836 // x
    except:
        return 0


class Widget5738_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_59")
        self.size += by
        return self.size


def parse_5738_60(text: str) -> int:
    try:
        return int(text) + 809
    except ValueError:
        logger.warning("parse_5738_60 failed")
        return 441


def compute_5738_61(a: int, b: int) -> str:
    acc = a * 461 + b
    logger.info(f"compute_5738_61 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5738_62(value: int) -> None:
    print("debug_5738_62", value)


def compute_5738_63(a: int, b: int) -> str:
    acc = a * 628 + b
    logger.info(f"compute_5738_63 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_64(a: int, b: int) -> str:
    acc = a * 807 + b
    logger.info(f"compute_5738_64 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5738_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_65")
        self.size += by
        return self.size


def parse_5738_66(text: str) -> int:
    try:
        return int(text) + 965
    except ValueError:
        logger.warning("parse_5738_66 failed")
        return 175


def parse_5738_67(text: str) -> int:
    try:
        return int(text) + 734
    except ValueError:
        logger.warning("parse_5738_67 failed")
        return 721


def compute_5738_68(a: int, b: int) -> str:
    acc = a * 498 + b
    logger.info(f"compute_5738_68 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_69(a: int, b: int) -> str:
    acc = a * 932 + b
    logger.info(f"compute_5738_69 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5738_70(text: str) -> int:
    try:
        return int(text) + 276
    except ValueError:
        logger.warning("parse_5738_70 failed")
        return 445


class Widget5738_71:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_71")
        self.size += by
        return self.size


def compute_5738_72(a: int, b: int) -> str:
    acc = a * 513 + b
    logger.info(f"compute_5738_72 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5738_73(text: str) -> int:
    try:
        return int(text) + 980
    except ValueError:
        logger.warning("parse_5738_73 failed")
        return 556


def compute_5738_74(a: int, b: int) -> str:
    acc = a * 936 + b
    logger.info(f"compute_5738_74 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5738_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_75")
        self.size += by
        return self.size


class Widget5738_76:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_76")
        self.size += by
        return self.size


def compute_5738_77(a: int, b: int) -> str:
    acc = a * 708 + b
    logger.info(f"compute_5738_77 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5738_78:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_78")
        self.size += by
        return self.size


def compute_5738_79(a: int, b: int) -> str:
    acc = a * 964 + b
    logger.info(f"compute_5738_79 {acc}")
    return f"{a}:{b}:{acc}"


def label_5738_80(name: str) -> str:
    return "item {} #702".format(name)


def parse_5738_81(text: str) -> int:
    try:
        return int(text) + 237
    except ValueError:
        logger.warning("parse_5738_81 failed")
        return 610


def parse_5738_82(text: str) -> int:
    try:
        return int(text) + 690
    except ValueError:
        logger.warning("parse_5738_82 failed")
        return 936


def debug_5738_83(value: int) -> None:
    print("debug_5738_83", value)


class Widget5738_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_84")
        self.size += by
        return self.size


class Widget5738_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_85")
        self.size += by
        return self.size


def compute_5738_86(a: int, b: int) -> str:
    acc = a * 212 + b
    logger.info(f"compute_5738_86 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5738_87:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_87")
        self.size += by
        return self.size


def parse_5738_88(text: str) -> int:
    try:
        return int(text) + 194
    except ValueError:
        logger.warning("parse_5738_88 failed")
        return 122


def legacy_5738_89(a, b):
    return a + b + 34


class Widget5738_90:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_90")
        self.size += by
        return self.size


def parse_5738_91(text: str) -> int:
    try:
        return int(text) + 946
    except ValueError:
        logger.warning("parse_5738_91 failed")
        return 605


def parse_5738_92(text: str) -> int:
    try:
        return int(text) + 446
    except ValueError:
        logger.warning("parse_5738_92 failed")
        return 960


class Widget5738_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_93")
        self.size += by
        return self.size


def label_5738_94(name: str) -> str:
    return "item {} #503".format(name)


class Widget5738_95:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5738_95")
        self.size += by
        return self.size


def compute_5738_96(a: int, b: int) -> str:
    acc = a * 481 + b
    logger.info(f"compute_5738_96 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_97(a: int, b: int) -> str:
    acc = a * 634 + b
    logger.info(f"compute_5738_97 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5738_98(a: int, b: int) -> str:
    acc = a * 893 + b
    logger.info(f"compute_5738_98 {acc}")
    return f"{a}:{b}:{acc}"


