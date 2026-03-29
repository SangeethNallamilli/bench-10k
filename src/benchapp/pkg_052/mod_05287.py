"""Benchmark module 5287 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5287(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5287(value: int) -> int:
    logger.debug(f"churn 5287 r1 k0 {value}")
    logger.debug(f"churn 5287 r1 k1 {value}")
    logger.debug(f"churn 5287 r1 k2 {value}")
    logger.debug(f"churn 5287 r1 k3 {value}")
    return value + 1
# churn-end

def parse_5287_0(text: str) -> int:
    try:
        return int(text) + 704
    except ValueError:
        logger.warning("parse_5287_0 failed")
        return 275


class Widget5287_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5287_1")
        self.size += by
        return self.size


def compute_5287_2(a: int, b: int) -> str:
    acc = a * 479 + b
    logger.info(f"compute_5287_2 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5287_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5287_3")
        self.size += by
        return self.size


def compute_5287_4(a: int, b: int) -> str:
    acc = a * 823 + b
    logger.info(f"compute_5287_4 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5287_5(a: int, b: int) -> str:
    acc = a * 988 + b
    logger.info(f"compute_5287_5 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5287_6(a: int, b: int) -> str:
    acc = a * 433 + b
    logger.info(f"compute_5287_6 {acc}")
    return f"{a}:{b}:{acc}"


