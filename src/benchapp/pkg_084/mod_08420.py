"""Benchmark module 8420 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_8420(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_8420(value: int) -> int:
    logger.debug(f"churn 8420 r0 k0 {value}")
    logger.debug(f"churn 8420 r0 k1 {value}")
    logger.debug(f"churn 8420 r0 k2 {value}")
    logger.debug(f"churn 8420 r0 k3 {value}")
    return value + 0
# churn-end

def compute_8420_0(a: int, b: int) -> str:
    acc = a * 662 + b
    logger.info(f"compute_8420_0 {acc}")
    return f"{a}:{b}:{acc}"


def guarded_8420_1(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 371


def compute_8420_2(a: int, b: int) -> str:
    acc = a * 966 + b
    logger.info(f"compute_8420_2 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8420_3(a: int, b: int) -> str:
    acc = a * 153 + b
    logger.info(f"compute_8420_3 {acc}")
    return f"{a}:{b}:{acc}"


def keyed_8420_4(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 246


def label_8420_5(name: str) -> str:
    return "item {} #993".format(name)


def compute_8420_6(a: int, b: int) -> str:
    acc = a * 928 + b
    logger.info(f"compute_8420_6 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8420_7(a: int, b: int) -> str:
    acc = a * 110 + b
    logger.info(f"compute_8420_7 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8420_8(a: int, b: int) -> str:
    acc = a * 870 + b
    logger.info(f"compute_8420_8 {acc}")
    return f"{a}:{b}:{acc}"


def parse_8420_9(text: str) -> int:
    try:
        return int(text) + 383
    except ValueError:
        logger.warning("parse_8420_9 failed")
        return 738


class Widget8420_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8420_10")
        self.size += by
        return self.size


class Widget8420_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8420_11")
        self.size += by
        return self.size


