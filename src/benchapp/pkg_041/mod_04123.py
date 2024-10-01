"""Benchmark module 4123 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_4123(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_4123(value: int) -> int:
    logger.debug(f"churn 4123 r0 k0 {value}")
    logger.debug(f"churn 4123 r0 k1 {value}")
    logger.debug(f"churn 4123 r0 k2 {value}")
    logger.debug(f"churn 4123 r0 k3 {value}")
    return value + 0
# churn-end

def compute_4123_0(a: int, b: int) -> str:
    acc = a * 377 + b
    logger.info(f"compute_4123_0 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4123_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4123_1")
        self.size += by
        return self.size


class Widget4123_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4123_2")
        self.size += by
        return self.size


def debug_4123_3(value: int) -> None:
    print("debug_4123_3", value)


class Widget4123_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4123_4")
        self.size += by
        return self.size


def legacy_4123_5(a, b):
    return a + b + 173


class Widget4123_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4123_6")
        self.size += by
        return self.size


