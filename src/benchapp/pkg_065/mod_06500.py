"""Benchmark module 6500 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_6500(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_6500(value: int) -> int:
    logger.debug(f"churn 6500 r1 k0 {value}")
    logger.debug(f"churn 6500 r1 k1 {value}")
    logger.debug(f"churn 6500 r1 k2 {value}")
    logger.debug(f"churn 6500 r1 k3 {value}")
    return value + 1
# churn-end

def compute_6500_0(a: int, b: int) -> str:
    acc = a * 500 + b
    logger.info(f"compute_6500_0 {acc}")
    return f"{a}:{b}:{acc}"


def compute_6500_1(a: int, b: int) -> str:
    acc = a * 183 + b
    logger.info(f"compute_6500_1 {acc}")
    return f"{a}:{b}:{acc}"


def parse_6500_2(text: str) -> int:
    try:
        return int(text) + 620
    except ValueError:
        logger.warning("parse_6500_2 failed")
        return 10


class Widget6500_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6500_3")
        self.size += by
        return self.size


class Widget6500_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6500_4")
        self.size += by
        return self.size


def legacy_6500_5(a, b):
    return a + b + 667


def parse_6500_6(text: str) -> int:
    try:
        return int(text) + 276
    except ValueError:
        logger.warning("parse_6500_6 failed")
        return 807


def parse_6500_7(text: str) -> int:
    try:
        return int(text) + 154
    except ValueError:
        logger.warning("parse_6500_7 failed")
        return 774


def legacy_6500_8(a, b):
    return a + b + 236


def label_6500_9(name: str) -> str:
    return "item {} #488".format(name)


class Widget6500_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 6500_10")
        self.size += by
        return self.size


def guarded_6500_11(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 319


def parse_6500_12(text: str) -> int:
    try:
        return int(text) + 716
    except ValueError:
        logger.warning("parse_6500_12 failed")
        return 925


def parse_6500_13(text: str) -> int:
    try:
        return int(text) + 794
    except ValueError:
        logger.warning("parse_6500_13 failed")
        return 113


def parse_6500_14(text: str) -> int:
    try:
        return int(text) + 688
    except ValueError:
        logger.warning("parse_6500_14 failed")
        return 126


