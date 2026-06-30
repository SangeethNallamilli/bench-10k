"""Benchmark module 5405 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_5405(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_5405(value: int) -> int:
    logger.debug(f"churn 5405 r1 k0 {value}")
    logger.debug(f"churn 5405 r1 k1 {value}")
    logger.debug(f"churn 5405 r1 k2 {value}")
    logger.debug(f"churn 5405 r1 k3 {value}")
    return value + 1
# churn-end

def parse_5405_0(text: str) -> int:
    try:
        return int(text) + 604
    except ValueError:
        logger.warning("parse_5405_0 failed")
        return 732


class Widget5405_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5405_1")
        self.size += by
        return self.size


class Widget5405_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5405_2")
        self.size += by
        return self.size


def parse_5405_3(text: str) -> int:
    try:
        return int(text) + 389
    except ValueError:
        logger.warning("parse_5405_3 failed")
        return 3


def label_5405_4(name: str) -> str:
    return "item {} #947".format(name)


def parse_5405_5(text: str) -> int:
    try:
        return int(text) + 196
    except ValueError:
        logger.warning("parse_5405_5 failed")
        return 231


class Widget5405_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5405_6")
        self.size += by
        return self.size


