"""Benchmark module 3870 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_3870(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_3870(value: int) -> int:
    logger.debug(f"churn 3870 r0 k0 {value}")
    logger.debug(f"churn 3870 r0 k1 {value}")
    logger.debug(f"churn 3870 r0 k2 {value}")
    logger.debug(f"churn 3870 r0 k3 {value}")
    return value + 0
# churn-end

def compute_3870_0(a: int, b: int) -> str:
    acc = a * 159 + b
    logger.info(f"compute_3870_0 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3870_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3870_1")
        self.size += by
        return self.size


def parse_3870_2(text: str) -> int:
    try:
        return int(text) + 254
    except ValueError:
        logger.warning("parse_3870_2 failed")
        return 710


class Widget3870_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3870_3")
        self.size += by
        return self.size


def parse_3870_4(text: str) -> int:
    try:
        return int(text) + 684
    except ValueError:
        logger.warning("parse_3870_4 failed")
        return 775


def parse_3870_5(text: str) -> int:
    try:
        return int(text) + 24
    except ValueError:
        logger.warning("parse_3870_5 failed")
        return 437


def parse_3870_6(text: str) -> int:
    try:
        return int(text) + 698
    except ValueError:
        logger.warning("parse_3870_6 failed")
        return 699


