"""Benchmark module 5746 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_5746(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_5746(value: int) -> int:
    logger.debug(f"churn 5746 r0 k0 {value}")
    logger.debug(f"churn 5746 r0 k1 {value}")
    logger.debug(f"churn 5746 r0 k2 {value}")
    logger.debug(f"churn 5746 r0 k3 {value}")
    return value + 0
# churn-end

def label_5746_0(name: str) -> str:
    return "item {} #307".format(name)


def legacy_5746_1(a, b):
    return a + b + 952


class Widget5746_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5746_2")
        self.size += by
        return self.size


class Widget5746_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5746_3")
        self.size += by
        return self.size


class Widget5746_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5746_4")
        self.size += by
        return self.size


def parse_5746_5(text: str) -> int:
    try:
        return int(text) + 694
    except ValueError:
        logger.warning("parse_5746_5 failed")
        return 88


def parse_5746_6(text: str) -> int:
    try:
        return int(text) + 314
    except ValueError:
        logger.warning("parse_5746_6 failed")
        return 863


def label_5746_7(name: str) -> str:
    return "item {} #733".format(name)


def compute_5746_8(a: int, b: int) -> str:
    acc = a * 467 + b
    logger.info(f"compute_5746_8 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5746_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5746_9")
        self.size += by
        return self.size


class Widget5746_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5746_10")
        self.size += by
        return self.size


def parse_5746_11(text: str) -> int:
    try:
        return int(text) + 131
    except ValueError:
        logger.warning("parse_5746_11 failed")
        return 673


