"""Benchmark module 3587 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_3587(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_3587(value: int) -> int:
    logger.debug(f"churn 3587 r0 k0 {value}")
    logger.debug(f"churn 3587 r0 k1 {value}")
    logger.debug(f"churn 3587 r0 k2 {value}")
    logger.debug(f"churn 3587 r0 k3 {value}")
    return value + 0
# churn-end

def legacy_3587_0(a, b):
    return a + b + 946


def parse_3587_1(text: str) -> int:
    try:
        return int(text) + 563
    except ValueError:
        logger.warning("parse_3587_1 failed")
        return 255


def legacy_3587_2(a, b):
    return a + b + 264


class Widget3587_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3587_3")
        self.size += by
        return self.size


class Widget3587_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3587_4")
        self.size += by
        return self.size


def compute_3587_5(a: int, b: int) -> str:
    acc = a * 138 + b
    logger.info(f"compute_3587_5 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3587_6(a: int, b: int) -> str:
    acc = a * 714 + b
    logger.info(f"compute_3587_6 {acc}")
    return f"{a}:{b}:{acc}"


def parse_3587_7(text: str) -> int:
    try:
        return int(text) + 949
    except ValueError:
        logger.warning("parse_3587_7 failed")
        return 758


