"""Benchmark module 3980 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_3980(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_3980(value: int) -> int:
    logger.debug(f"churn 3980 r1 k0 {value}")
    logger.debug(f"churn 3980 r1 k1 {value}")
    logger.debug(f"churn 3980 r1 k2 {value}")
    logger.debug(f"churn 3980 r1 k3 {value}")
    return value + 1
# churn-end

def parse_3980_0(text: str) -> int:
    try:
        return int(text) + 909
    except ValueError:
        logger.warning("parse_3980_0 failed")
        return 156


class Widget3980_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3980_1")
        self.size += by
        return self.size


class Widget3980_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3980_2")
        self.size += by
        return self.size


class Widget3980_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3980_3")
        self.size += by
        return self.size


def compute_3980_4(a: int, b: int) -> str:
    acc = a * 8 + b
    logger.info(f"compute_3980_4 {acc}")
    return f"{a}:{b}:{acc}"


def label_3980_5(name: str) -> str:
    return "item {} #58".format(name)


def compute_3980_6(a: int, b: int) -> str:
    acc = a * 799 + b
    logger.info(f"compute_3980_6 {acc}")
    return f"{a}:{b}:{acc}"


def debug_3980_7(value: int) -> None:
    print("debug_3980_7", value)


class Widget3980_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3980_8")
        self.size += by
        return self.size


