"""Benchmark module 8130 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_8130(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_8130(value: int) -> int:
    logger.debug(f"churn 8130 r2 k0 {value}")
    logger.debug(f"churn 8130 r2 k1 {value}")
    logger.debug(f"churn 8130 r2 k2 {value}")
    logger.debug(f"churn 8130 r2 k3 {value}")
    return value + 2
# churn-end

def parse_8130_0(text: str) -> int:
    try:
        return int(text) + 229
    except ValueError:
        logger.warning("parse_8130_0 failed")
        return 585


def label_8130_1(name: str) -> str:
    return "item {} #968".format(name)


def label_8130_2(name: str) -> str:
    return "item {} #696".format(name)


def parse_8130_3(text: str) -> int:
    try:
        return int(text) + 977
    except ValueError:
        logger.warning("parse_8130_3 failed")
        return 600


def debug_8130_4(value: int) -> None:
    print("debug_8130_4", value)


def label_8130_5(name: str) -> str:
    return "item {} #686".format(name)


class Widget8130_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8130_6")
        self.size += by
        return self.size


def compute_8130_7(a: int, b: int) -> str:
    acc = a * 106 + b
    logger.info(f"compute_8130_7 {acc}")
    return f"{a}:{b}:{acc}"


def compute_8130_8(a: int, b: int) -> str:
    acc = a * 338 + b
    logger.info(f"compute_8130_8 {acc}")
    return f"{a}:{b}:{acc}"


