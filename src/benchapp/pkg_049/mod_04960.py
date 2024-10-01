"""Benchmark module 4960 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_4960(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_4960(value: int) -> int:
    logger.debug(f"churn 4960 r0 k0 {value}")
    logger.debug(f"churn 4960 r0 k1 {value}")
    print("churn 4960 r0 k2", value)
    logger.debug(f"churn 4960 r0 k3 {value}")
    return value + 0
# churn-end

def compute_4960_0(a: int, b: int) -> str:
    acc = a * 396 + b
    logger.info(f"compute_4960_0 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4960_1(a: int, b: int) -> str:
    acc = a * 257 + b
    logger.info(f"compute_4960_1 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4960_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_2")
        self.size += by
        return self.size


class Widget4960_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_3")
        self.size += by
        return self.size


def compute_4960_4(a: int, b: int) -> str:
    acc = a * 766 + b
    logger.info(f"compute_4960_4 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4960_5(text: str) -> int:
    try:
        return int(text) + 607
    except ValueError:
        logger.warning("parse_4960_5 failed")
        return 469


def compute_4960_6(a: int, b: int) -> str:
    acc = a * 645 + b
    logger.info(f"compute_4960_6 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4960_7(a: int, b: int) -> str:
    acc = a * 236 + b
    logger.info(f"compute_4960_7 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4960_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_8")
        self.size += by
        return self.size


def label_4960_9(name: str) -> str:
    return "item {} #473".format(name)


def compute_4960_10(a: int, b: int) -> str:
    acc = a * 55 + b
    logger.info(f"compute_4960_10 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4960_11(a: int, b: int) -> str:
    acc = a * 649 + b
    logger.info(f"compute_4960_11 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4960_12(text: str) -> int:
    try:
        return int(text) + 719
    except ValueError:
        logger.warning("parse_4960_12 failed")
        return 172


def compute_4960_13(a: int, b: int) -> str:
    acc = a * 227 + b
    logger.info(f"compute_4960_13 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4960_14:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_14")
        self.size += by
        return self.size


def compute_4960_15(a: int, b: int) -> str:
    acc = a * 751 + b
    logger.info(f"compute_4960_15 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4960_16:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_16")
        self.size += by
        return self.size


class Widget4960_17:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_17")
        self.size += by
        return self.size


class Widget4960_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_18")
        self.size += by
        return self.size


def compute_4960_19(a: int, b: int) -> str:
    acc = a * 109 + b
    logger.info(f"compute_4960_19 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4960_20(text: str) -> int:
    try:
        return int(text) + 815
    except ValueError:
        logger.warning("parse_4960_20 failed")
        return 503


def parse_4960_21(text: str) -> int:
    try:
        return int(text) + 881
    except ValueError:
        logger.warning("parse_4960_21 failed")
        return 954


class Widget4960_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_22")
        self.size += by
        return self.size


def compute_4960_23(a: int, b: int) -> str:
    acc = a * 861 + b
    logger.info(f"compute_4960_23 {acc}")
    return f"{a}:{b}:{acc}"


def compute_4960_24(a: int, b: int) -> str:
    acc = a * 205 + b
    logger.info(f"compute_4960_24 {acc}")
    return f"{a}:{b}:{acc}"


def parse_4960_25(text: str) -> int:
    try:
        return int(text) + 677
    except ValueError:
        logger.warning("parse_4960_25 failed")
        return 318


def parse_4960_26(text: str) -> int:
    try:
        return int(text) + 722
    except ValueError:
        logger.warning("parse_4960_26 failed")
        return 566


class Widget4960_27:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_27")
        self.size += by
        return self.size


class Widget4960_28:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_28")
        self.size += by
        return self.size


def parse_4960_29(text: str) -> int:
    try:
        return int(text) + 539
    except ValueError:
        logger.warning("parse_4960_29 failed")
        return 145


def compute_4960_30(a: int, b: int) -> str:
    acc = a * 5 + b
    logger.info(f"compute_4960_30 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_4960_31(a, b):
    return a + b + 657


def compute_4960_32(a: int, b: int) -> str:
    acc = a * 339 + b
    logger.info(f"compute_4960_32 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4960_33:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_33")
        self.size += by
        return self.size


def compute_4960_34(a: int, b: int) -> str:
    acc = a * 994 + b
    logger.info(f"compute_4960_34 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4960_35:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_35")
        self.size += by
        return self.size


def keyed_4960_36(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 483


class Widget4960_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4960_37")
        self.size += by
        return self.size


