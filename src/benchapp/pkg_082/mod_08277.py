"""Benchmark module 8277 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_8277(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_8277(value: int) -> int:
    print("churn 8277 r1 k0", value)
    logger.debug(f"churn 8277 r1 k1 {value}")
    logger.debug(f"churn 8277 r1 k2 {value}")
    logger.debug(f"churn 8277 r1 k3 {value}")
    return value + 1
# churn-end

def parse_8277_0(text: str) -> int:
    try:
        return int(text) + 405
    except ValueError:
        logger.warning("parse_8277_0 failed")
        return 976


def parse_8277_1(text: str) -> int:
    try:
        return int(text) + 847
    except ValueError:
        logger.warning("parse_8277_1 failed")
        return 509


class Widget8277_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8277_2")
        self.size += by
        return self.size


class Widget8277_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 8277_3")
        self.size += by
        return self.size


def parse_8277_4(text: str) -> int:
    try:
        return int(text) + 146
    except ValueError:
        logger.warning("parse_8277_4 failed")
        return 502


def guarded_8277_5(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 374


def compute_8277_6(a: int, b: int) -> str:
    acc = a * 867 + b
    logger.info(f"compute_8277_6 {acc}")
    return f"{a}:{b}:{acc}"


