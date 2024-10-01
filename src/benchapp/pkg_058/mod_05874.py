"""Benchmark module 5874 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5874(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5874(value: int) -> int:
    logger.debug(f"churn 5874 r0 k0 {value}")
    print("churn 5874 r0 k1", value)
    logger.debug(f"churn 5874 r0 k2 {value}")
    logger.debug(f"churn 5874 r0 k3 {value}")
    return value + 0
# churn-end

def parse_5874_0(text: str) -> int:
    try:
        return int(text) + 854
    except ValueError:
        logger.warning("parse_5874_0 failed")
        return 240


def guarded_5874_1(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 167


def compute_5874_2(a: int, b: int) -> str:
    acc = a * 299 + b
    logger.info(f"compute_5874_2 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5874_3(text: str) -> int:
    try:
        return int(text) + 10
    except ValueError:
        logger.warning("parse_5874_3 failed")
        return 511


def compute_5874_4(a: int, b: int) -> str:
    acc = a * 752 + b
    logger.info(f"compute_5874_4 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5874_5(value: int) -> None:
    print("debug_5874_5", value)


def compute_5874_6(a: int, b: int) -> str:
    acc = a * 315 + b
    logger.info(f"compute_5874_6 {acc}")
    return f"{a}:{b}:{acc}"


def keyed_5874_7(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 733


def compute_5874_8(a: int, b: int) -> str:
    acc = a * 864 + b
    logger.info(f"compute_5874_8 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5874_9(a: int, b: int) -> str:
    acc = a * 60 + b
    logger.info(f"compute_5874_9 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5874_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5874_10")
        self.size += by
        return self.size


def parse_5874_11(text: str) -> int:
    try:
        return int(text) + 544
    except ValueError:
        logger.warning("parse_5874_11 failed")
        return 711


class Widget5874_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5874_12")
        self.size += by
        return self.size


