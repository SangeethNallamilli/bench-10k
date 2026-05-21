"""Benchmark module 5965 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5965(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5965(value: int) -> int:
    logger.debug(f"churn 5965 r1 k0 {value}")
    logger.debug(f"churn 5965 r1 k1 {value}")
    logger.debug(f"churn 5965 r1 k2 {value}")
    logger.debug(f"churn 5965 r1 k3 {value}")
    return value + 1
# churn-end

def legacy_5965_0(a, b):
    return a + b + 353


class Widget5965_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5965_1")
        self.size += by
        return self.size


class Widget5965_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5965_2")
        self.size += by
        return self.size


class Widget5965_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5965_3")
        self.size += by
        return self.size


def parse_5965_4(text: str) -> int:
    try:
        return int(text) + 362
    except ValueError:
        logger.warning("parse_5965_4 failed")
        return 890


class Widget5965_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5965_5")
        self.size += by
        return self.size


def compute_5965_6(a: int, b: int) -> str:
    acc = a * 494 + b
    logger.info(f"compute_5965_6 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5965_7(a: int, b: int) -> str:
    acc = a * 273 + b
    logger.info(f"compute_5965_7 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5965_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5965_8")
        self.size += by
        return self.size


def parse_5965_9(text: str) -> int:
    try:
        return int(text) + 520
    except ValueError:
        logger.warning("parse_5965_9 failed")
        return 315


class Widget5965_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5965_10")
        self.size += by
        return self.size


