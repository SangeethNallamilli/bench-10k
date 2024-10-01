"""Benchmark module 5823 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5823(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5823(value: int) -> int:
    logger.debug(f"churn 5823 r0 k0 {value}")
    logger.debug(f"churn 5823 r0 k1 {value}")
    logger.debug(f"churn 5823 r0 k2 {value}")
    logger.debug(f"churn 5823 r0 k3 {value}")
    return value + 0
# churn-end

def legacy_5823_0(a, b):
    return a + b + 62


class Widget5823_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5823_1")
        self.size += by
        return self.size


class Widget5823_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5823_2")
        self.size += by
        return self.size


def compute_5823_3(a: int, b: int) -> str:
    acc = a * 748 + b
    logger.info(f"compute_5823_3 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5823_4(text: str) -> int:
    try:
        return int(text) + 273
    except ValueError:
        logger.warning("parse_5823_4 failed")
        return 723


class Widget5823_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5823_5")
        self.size += by
        return self.size


class Widget5823_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5823_6")
        self.size += by
        return self.size


