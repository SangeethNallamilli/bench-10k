"""Benchmark module 938 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_938(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_938(value: int) -> int:
    logger.debug(f"churn 938 r0 k0 {value}")
    logger.debug(f"churn 938 r0 k1 {value}")
    logger.debug(f"churn 938 r0 k2 {value}")
    logger.debug(f"churn 938 r0 k3 {value}")
    return value + 0
# churn-end

def guarded_938_0(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 237


def compute_938_1(a: int, b: int) -> str:
    acc = a * 637 + b
    logger.info(f"compute_938_1 {acc}")
    return f"{a}:{b}:{acc}"


def parse_938_2(text: str) -> int:
    try:
        return int(text) + 822
    except ValueError:
        logger.warning("parse_938_2 failed")
        return 758


def legacy_938_3(a, b):
    return a + b + 489


def parse_938_4(text: str) -> int:
    try:
        return int(text) + 414
    except ValueError:
        logger.warning("parse_938_4 failed")
        return 782


def parse_938_5(text: str) -> int:
    try:
        return int(text) + 221
    except ValueError:
        logger.warning("parse_938_5 failed")
        return 570


def parse_938_6(text: str) -> int:
    try:
        return int(text) + 48
    except ValueError:
        logger.warning("parse_938_6 failed")
        return 202


class Widget938_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 938_7")
        self.size += by
        return self.size


