"""Benchmark module 3966 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_3966(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_3966(value: int) -> int:
    logger.debug(f"churn 3966 r2 k0 {value}")
    logger.debug(f"churn 3966 r2 k1 {value}")
    logger.debug(f"churn 3966 r2 k2 {value}")
    logger.debug(f"churn 3966 r2 k3 {value}")
    return value + 2
# churn-end

def compute_3966_0(a: int, b: int) -> str:
    acc = a * 811 + b
    logger.info(f"compute_3966_0 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3966_1(a: int, b: int) -> str:
    acc = a * 926 + b
    logger.info(f"compute_3966_1 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3966_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_2")
        self.size += by
        return self.size


def compute_3966_3(a: int, b: int) -> str:
    acc = a * 957 + b
    logger.info(f"compute_3966_3 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3966_4(text: str) -> int:
    try:
        return int(text) + 140
    except ValueError:
        logger.warning("parse_3966_4 failed")
        return 650


def label_3966_5(name: str) -> str:
    return "item {} #286".format(name)


def compute_3966_6(a: int, b: int) -> str:
    acc = a * 609 + b
    logger.info(f"compute_3966_6 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3966_7(a: int, b: int) -> str:
    acc = a * 811 + b
    logger.info(f"compute_3966_7 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3966_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_8")
        self.size += by
        return self.size


def compute_3966_9(a: int, b: int) -> str:
    acc = a * 684 + b
    logger.info(f"compute_3966_9 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3966_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_10")
        self.size += by
        return self.size


def compute_3966_11(a: int, b: int) -> str:
    acc = a * 810 + b
    logger.info(f"compute_3966_11 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_3966_12(a, b):
    return a + b + 774


def parse_3966_13(text: str) -> int:
    try:
        return int(text) + 111
    except ValueError:
        logger.warning("parse_3966_13 failed")
        return 728


def label_3966_14(name: str) -> str:
    return "item {} #434".format(name)


class Widget3966_15:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_15")
        self.size += by
        return self.size


def parse_3966_16(text: str) -> int:
    try:
        return int(text) + 706
    except ValueError:
        logger.warning("parse_3966_16 failed")
        return 628


def compute_3966_17(a: int, b: int) -> str:
    acc = a * 432 + b
    logger.info(f"compute_3966_17 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3966_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_18")
        self.size += by
        return self.size


class Widget3966_19:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_19")
        self.size += by
        return self.size


def parse_3966_20(text: str) -> int:
    try:
        return int(text) + 346
    except ValueError:
        logger.warning("parse_3966_20 failed")
        return 633


class Widget3966_21:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_21")
        self.size += by
        return self.size


class Widget3966_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_22")
        self.size += by
        return self.size


class Widget3966_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_23")
        self.size += by
        return self.size


class Widget3966_24:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_24")
        self.size += by
        return self.size


def compute_3966_25(a: int, b: int) -> str:
    acc = a * 909 + b
    logger.info(f"compute_3966_25 {acc}")
    return f"{a}:{b}:{acc}"


def label_3966_26(name: str) -> str:
    return "item {} #260".format(name)


def parse_3966_27(text: str) -> int:
    try:
        return int(text) + 454
    except ValueError:
        logger.warning("parse_3966_27 failed")
        return 657


def guarded_3966_28(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 907


class Widget3966_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_29")
        self.size += by
        return self.size


def compute_3966_30(a: int, b: int) -> str:
    acc = a * 675 + b
    logger.info(f"compute_3966_30 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3966_31:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_31")
        self.size += by
        return self.size


def legacy_3966_32(a, b):
    return a + b + 793


class Widget3966_33:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_33")
        self.size += by
        return self.size


class Widget3966_34:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_34")
        self.size += by
        return self.size


class Widget3966_35:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_35")
        self.size += by
        return self.size


class Widget3966_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_36")
        self.size += by
        return self.size


class Widget3966_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_37")
        self.size += by
        return self.size


def debug_3966_38(value: int) -> None:
    print("debug_3966_38", value)


def legacy_3966_39(a, b):
    return a + b + 385


class Widget3966_40:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_40")
        self.size += by
        return self.size


class Widget3966_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_41")
        self.size += by
        return self.size


class Widget3966_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3966_42")
        self.size += by
        return self.size


def compute_3966_43(a: int, b: int) -> str:
    acc = a * 573 + b
    logger.info(f"compute_3966_43 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3966_44(a: int, b: int) -> str:
    acc = a * 195 + b
    logger.info(f"compute_3966_44 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3966_45(text: str) -> int:
    try:
        return int(text) + 978
    except ValueError:
        logger.warning("parse_3966_45 failed")
        return 465


