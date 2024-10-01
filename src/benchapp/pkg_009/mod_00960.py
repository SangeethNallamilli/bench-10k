"""Benchmark module 960 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_960(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_960(value: int) -> int:
    logger.debug(f"churn 960 r0 k0 {value}")
    logger.debug(f"churn 960 r0 k1 {value}")
    logger.debug(f"churn 960 r0 k2 {value}")
    logger.debug(f"churn 960 r0 k3 {value}")
    return value + 0
# churn-end

def legacy_960_0(a, b):
    return a + b + 825


class Widget960_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 960_1")
        self.size += by
        return self.size


def parse_960_2(text: str) -> int:
    try:
        return int(text) + 577
    except ValueError:
        logger.warning("parse_960_2 failed")
        return 192


def compute_960_3(a: int, b: int) -> str:
    acc = a * 529 + b
    logger.info(f"compute_960_3 {acc}")
    return f"{a}:{b}:{acc}"


class Widget960_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 960_4")
        self.size += by
        return self.size


def compute_960_5(a: int, b: int) -> str:
    acc = a * 940 + b
    logger.info(f"compute_960_5 {acc}")
    return f"{a}:{b}:{acc}"


class Widget960_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 960_6")
        self.size += by
        return self.size


