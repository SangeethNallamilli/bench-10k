"""Benchmark module 3548 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_3548(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_3548(value: int) -> int:
    logger.debug(f"churn 3548 r0 k0 {value}")
    logger.debug(f"churn 3548 r0 k1 {value}")
    logger.debug(f"churn 3548 r0 k2 {value}")
    print("churn 3548 r0 k3", value)
    return value + 0
# churn-end

def guarded_3548_0(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 961


class Widget3548_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3548_1")
        self.size += by
        return self.size


def guarded_3548_2(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 294


def compute_3548_3(a: int, b: int) -> str:
    acc = a * 157 + b
    logger.info(f"compute_3548_3 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3548_4(a: int, b: int) -> str:
    acc = a * 83 + b
    logger.info(f"compute_3548_4 {acc}")
    return f"{a}:{b}:{acc}"


def compute_3548_5(a: int, b: int) -> str:
    acc = a * 162 + b
    logger.info(f"compute_3548_5 {acc}")
    return f"{a}:{b}:{acc}"


def keyed_3548_6(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 718


def parse_3548_7(text: str) -> int:
    try:
        return int(text) + 107
    except ValueError:
        logger.warning("parse_3548_7 failed")
        return 175


def legacy_3548_8(a, b):
    return a + b + 142


class Widget3548_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3548_9")
        self.size += by
        return self.size


def label_3548_10(name: str) -> str:
    return "item {} #935".format(name)


def compute_3548_11(a: int, b: int) -> str:
    acc = a * 590 + b
    logger.info(f"compute_3548_11 {acc}")
    return f"{a}:{b}:{acc}"


class Widget3548_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3548_12")
        self.size += by
        return self.size


class Widget3548_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 3548_13")
        self.size += by
        return self.size


