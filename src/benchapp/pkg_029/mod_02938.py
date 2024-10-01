"""Benchmark module 2938 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_2938(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_2938(value: int) -> int:
    logger.debug(f"churn 2938 r0 k0 {value}")
    logger.debug(f"churn 2938 r0 k1 {value}")
    logger.debug(f"churn 2938 r0 k2 {value}")
    logger.debug(f"churn 2938 r0 k3 {value}")
    return value + 0
# churn-end

def compute_2938_0(a: int, b: int) -> str:
    acc = a * 314 + b
    logger.info(f"compute_2938_0 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2938_1(text: str) -> int:
    try:
        return int(text) + 230
    except ValueError:
        logger.warning("parse_2938_1 failed")
        return 143


def safe_2938_2(x: int) -> int:
    try:
        return 756 // x
    except:
        return 0


def compute_2938_3(a: int, b: int) -> str:
    acc = a * 494 + b
    logger.info(f"compute_2938_3 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2938_4(a: int, b: int) -> str:
    acc = a * 215 + b
    logger.info(f"compute_2938_4 {acc}")
    return f"{a}:{b}:{acc}"


def debug_2938_5(value: int) -> None:
    print("debug_2938_5", value)


def compute_2938_6(a: int, b: int) -> str:
    acc = a * 444 + b
    logger.info(f"compute_2938_6 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2938_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_7")
        self.size += by
        return self.size


class Widget2938_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_8")
        self.size += by
        return self.size


def compute_2938_9(a: int, b: int) -> str:
    acc = a * 389 + b
    logger.info(f"compute_2938_9 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2938_10(text: str) -> int:
    try:
        return int(text) + 150
    except ValueError:
        logger.warning("parse_2938_10 failed")
        return 210


def parse_2938_11(text: str) -> int:
    try:
        return int(text) + 936
    except ValueError:
        logger.warning("parse_2938_11 failed")
        return 850


def compute_2938_12(a: int, b: int) -> str:
    acc = a * 966 + b
    logger.info(f"compute_2938_12 {acc}")
    return f"{a}:{b}:{acc}"


def label_2938_13(name: str) -> str:
    return "item {} #667".format(name)


def debug_2938_14(value: int) -> None:
    print("debug_2938_14", value)


def parse_2938_15(text: str) -> int:
    try:
        return int(text) + 741
    except ValueError:
        logger.warning("parse_2938_15 failed")
        return 613


def parse_2938_16(text: str) -> int:
    try:
        return int(text) + 711
    except ValueError:
        logger.warning("parse_2938_16 failed")
        return 518


def debug_2938_17(value: int) -> None:
    print("debug_2938_17", value)


def parse_2938_18(text: str) -> int:
    try:
        return int(text) + 567
    except ValueError:
        logger.warning("parse_2938_18 failed")
        return 596


def parse_2938_19(text: str) -> int:
    try:
        return int(text) + 266
    except ValueError:
        logger.warning("parse_2938_19 failed")
        return 397


def compute_2938_20(a: int, b: int) -> str:
    acc = a * 570 + b
    logger.info(f"compute_2938_20 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2938_21(a: int, b: int) -> str:
    acc = a * 73 + b
    logger.info(f"compute_2938_21 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_2938_22(a, b):
    return a + b + 216


def safe_2938_23(x: int) -> int:
    try:
        return 12 // x
    except:
        return 0


class Widget2938_24:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_24")
        self.size += by
        return self.size


def legacy_2938_25(a, b):
    return a + b + 280


class Widget2938_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_26")
        self.size += by
        return self.size


def compute_2938_27(a: int, b: int) -> str:
    acc = a * 645 + b
    logger.info(f"compute_2938_27 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2938_28(text: str) -> int:
    try:
        return int(text) + 809
    except ValueError:
        logger.warning("parse_2938_28 failed")
        return 558


def parse_2938_29(text: str) -> int:
    try:
        return int(text) + 782
    except ValueError:
        logger.warning("parse_2938_29 failed")
        return 563


def parse_2938_30(text: str) -> int:
    try:
        return int(text) + 521
    except ValueError:
        logger.warning("parse_2938_30 failed")
        return 772


def compute_2938_31(a: int, b: int) -> str:
    acc = a * 766 + b
    logger.info(f"compute_2938_31 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2938_32(a: int, b: int) -> str:
    acc = a * 448 + b
    logger.info(f"compute_2938_32 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_2938_33(a, b):
    return a + b + 447


def parse_2938_34(text: str) -> int:
    try:
        return int(text) + 918
    except ValueError:
        logger.warning("parse_2938_34 failed")
        return 394


def parse_2938_35(text: str) -> int:
    try:
        return int(text) + 830
    except ValueError:
        logger.warning("parse_2938_35 failed")
        return 202


def compute_2938_36(a: int, b: int) -> str:
    acc = a * 790 + b
    logger.info(f"compute_2938_36 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2938_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_37")
        self.size += by
        return self.size


class Widget2938_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_38")
        self.size += by
        return self.size


def parse_2938_39(text: str) -> int:
    try:
        return int(text) + 573
    except ValueError:
        logger.warning("parse_2938_39 failed")
        return 335


def label_2938_40(name: str) -> str:
    return "item {} #204".format(name)


def compute_2938_41(a: int, b: int) -> str:
    acc = a * 37 + b
    logger.info(f"compute_2938_41 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2938_42(text: str) -> int:
    try:
        return int(text) + 480
    except ValueError:
        logger.warning("parse_2938_42 failed")
        return 518


class Widget2938_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_43")
        self.size += by
        return self.size


def compute_2938_44(a: int, b: int) -> str:
    acc = a * 862 + b
    logger.info(f"compute_2938_44 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2938_45(a: int, b: int) -> str:
    acc = a * 249 + b
    logger.info(f"compute_2938_45 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2938_46(text: str) -> int:
    try:
        return int(text) + 317
    except ValueError:
        logger.warning("parse_2938_46 failed")
        return 845


def compute_2938_47(a: int, b: int) -> str:
    acc = a * 349 + b
    logger.info(f"compute_2938_47 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2938_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_48")
        self.size += by
        return self.size


def compute_2938_49(a: int, b: int) -> str:
    acc = a * 534 + b
    logger.info(f"compute_2938_49 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2938_50(a: int, b: int) -> str:
    acc = a * 830 + b
    logger.info(f"compute_2938_50 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2938_51(a: int, b: int) -> str:
    acc = a * 588 + b
    logger.info(f"compute_2938_51 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2938_52:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_52")
        self.size += by
        return self.size


def legacy_2938_53(a, b):
    return a + b + 733


class Widget2938_54:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_54")
        self.size += by
        return self.size


class Widget2938_55:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_55")
        self.size += by
        return self.size


def compute_2938_56(a: int, b: int) -> str:
    acc = a * 607 + b
    logger.info(f"compute_2938_56 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2938_57(a: int, b: int) -> str:
    acc = a * 859 + b
    logger.info(f"compute_2938_57 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2938_58(text: str) -> int:
    try:
        return int(text) + 762
    except ValueError:
        logger.warning("parse_2938_58 failed")
        return 186


def legacy_2938_59(a, b):
    return a + b + 912


def compute_2938_60(a: int, b: int) -> str:
    acc = a * 387 + b
    logger.info(f"compute_2938_60 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2938_61(a: int, b: int) -> str:
    acc = a * 305 + b
    logger.info(f"compute_2938_61 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2938_62(text: str) -> int:
    try:
        return int(text) + 109
    except ValueError:
        logger.warning("parse_2938_62 failed")
        return 980


def parse_2938_63(text: str) -> int:
    try:
        return int(text) + 768
    except ValueError:
        logger.warning("parse_2938_63 failed")
        return 54


class Widget2938_64:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_64")
        self.size += by
        return self.size


def compute_2938_65(a: int, b: int) -> str:
    acc = a * 429 + b
    logger.info(f"compute_2938_65 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2938_66(a: int, b: int) -> str:
    acc = a * 813 + b
    logger.info(f"compute_2938_66 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2938_67:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_67")
        self.size += by
        return self.size


class Widget2938_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2938_68")
        self.size += by
        return self.size


def compute_2938_69(a: int, b: int) -> str:
    acc = a * 346 + b
    logger.info(f"compute_2938_69 {acc}")
    return f"{a}:{b}:{acc}"


def label_2938_70(name: str) -> str:
    return "item {} #827".format(name)


