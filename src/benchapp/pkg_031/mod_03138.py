"""Benchmark module 3138 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_3138(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_3138(value: int) -> int:
    logger.debug(f"churn 3138 r0 k0 {value}")
    logger.debug(f"churn 3138 r0 k1 {value}")
    logger.debug(f"churn 3138 r0 k2 {value}")
    print("churn 3138 r0 k3", value)
    return value + 0
# churn-end

def parse_3138_0(text: str) -> int:
    try:
        return int(text) + 414
    except ValueError:
        logger.warning("parse_3138_0 failed")
        return 413


def compute_3138_1(a: int, b: int) -> str:
    acc = a * 591 + b
    logger.info(f"compute_3138_1 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3138_2(a: int, b: int) -> str:
    acc = a * 559 + b
    logger.info(f"compute_3138_2 {acc}")
    return f"{a}:{b}:{acc}"


def label_3138_3(name: str) -> str:
    return "item {} #72".format(name)


def compute_3138_4(a: int, b: int) -> str:
    acc = a * 487 + b
    logger.info(f"compute_3138_4 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3138_5(a: int, b: int) -> str:
    acc = a * 358 + b
    logger.info(f"compute_3138_5 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3138_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3138_6")
        self.size += by
        return self.size


def parse_3138_7(text: str) -> int:
    try:
        return int(text) + 137
    except ValueError:
        logger.warning("parse_3138_7 failed")
        return 224


class Widget3138_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3138_8")
        self.size += by
        return self.size


def guarded_3138_9(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 98


class Widget3138_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3138_10")
        self.size += by
        return self.size


class Widget3138_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3138_11")
        self.size += by
        return self.size


class Widget3138_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3138_12")
        self.size += by
        return self.size


class Widget3138_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3138_13")
        self.size += by
        return self.size


