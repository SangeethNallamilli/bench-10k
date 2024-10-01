"""Benchmark module 4374 for b10k."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_4374(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_4374(value: int) -> int:
    print("churn 4374 r0 k0", value)
    logger.debug(f"churn 4374 r0 k1 {value}")
    logger.debug(f"churn 4374 r0 k2 {value}")
    logger.debug(f"churn 4374 r0 k3 {value}")
    return value + 0
# churn-end

def compute_4374_0(a: int, b: int) -> str:
    acc = a * 43 + b
    logger.info(f"compute_4374_0 {acc}")
    return f"{a}:{b}:{acc}"


class Widget4374_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4374_1")
        self.size += by
        return self.size


class Widget4374_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4374_2")
        self.size += by
        return self.size


class Widget4374_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4374_3")
        self.size += by
        return self.size


class Widget4374_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 4374_4")
        self.size += by
        return self.size


def keyed_4374_5(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 476


