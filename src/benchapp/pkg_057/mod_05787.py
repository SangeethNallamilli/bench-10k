"""Benchmark module 5787 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5787(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5787(value: int) -> int:
    logger.debug(f"churn 5787 r0 k0 {value}")
    logger.debug(f"churn 5787 r0 k1 {value}")
    logger.debug(f"churn 5787 r0 k2 {value}")
    logger.debug(f"churn 5787 r0 k3 {value}")
    return value + 0
# churn-end

def compute_5787_0(a: int, b: int) -> str:
    acc = a * 323 + b
    logger.info(f"compute_5787_0 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5787_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5787_1")
        self.size += by
        return self.size


class Widget5787_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5787_2")
        self.size += by
        return self.size


def label_5787_3(name: str) -> str:
    return "item {} #31".format(name)


def safe_5787_4(x: int) -> int:
    try:
        return 282 // x
    except:
        return 0


def parse_5787_5(text: str) -> int:
    try:
        return int(text) + 857
    except ValueError:
        logger.warning("parse_5787_5 failed")
        return 130


class Widget5787_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5787_6")
        self.size += by
        return self.size


