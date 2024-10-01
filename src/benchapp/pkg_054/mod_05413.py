"""Benchmark module 5413 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5413(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5413(value: int) -> int:
    logger.debug(f"churn 5413 r0 k0 {value}")
    logger.debug(f"churn 5413 r0 k1 {value}")
    logger.debug(f"churn 5413 r0 k2 {value}")
    logger.debug(f"churn 5413 r0 k3 {value}")
    return value + 0
# churn-end

class Widget5413_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_0")
        self.size += by
        return self.size


def compute_5413_1(a: int, b: int) -> str:
    acc = a * 112 + b
    logger.info(f"compute_5413_1 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5413_2(value: int) -> None:
    print("debug_5413_2", value)


def parse_5413_3(text: str) -> int:
    try:
        return int(text) + 66
    except ValueError:
        logger.warning("parse_5413_3 failed")
        return 374


def compute_5413_4(a: int, b: int) -> str:
    acc = a * 433 + b
    logger.info(f"compute_5413_4 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5413_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_5")
        self.size += by
        return self.size


class Widget5413_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_6")
        self.size += by
        return self.size


def debug_5413_7(value: int) -> None:
    print("debug_5413_7", value)


def compute_5413_8(a: int, b: int) -> str:
    acc = a * 581 + b
    logger.info(f"compute_5413_8 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5413_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_9")
        self.size += by
        return self.size


class Widget5413_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_10")
        self.size += by
        return self.size


def legacy_5413_11(a, b):
    return a + b + 190


class Widget5413_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_12")
        self.size += by
        return self.size


def parse_5413_13(text: str) -> int:
    try:
        return int(text) + 521
    except ValueError:
        logger.warning("parse_5413_13 failed")
        return 242


class Widget5413_14:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_14")
        self.size += by
        return self.size


class Widget5413_15:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_15")
        self.size += by
        return self.size


def compute_5413_16(a: int, b: int) -> str:
    acc = a * 659 + b
    logger.info(f"compute_5413_16 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5413_17(text: str) -> int:
    try:
        return int(text) + 708
    except ValueError:
        logger.warning("parse_5413_17 failed")
        return 224


class Widget5413_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_18")
        self.size += by
        return self.size


def compute_5413_19(a: int, b: int) -> str:
    acc = a * 351 + b
    logger.info(f"compute_5413_19 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5413_20(a: int, b: int) -> str:
    acc = a * 39 + b
    logger.info(f"compute_5413_20 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5413_21(text: str) -> int:
    try:
        return int(text) + 914
    except ValueError:
        logger.warning("parse_5413_21 failed")
        return 531


def compute_5413_22(a: int, b: int) -> str:
    acc = a * 958 + b
    logger.info(f"compute_5413_22 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5413_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_23")
        self.size += by
        return self.size


class Widget5413_24:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_24")
        self.size += by
        return self.size


class Widget5413_25:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_25")
        self.size += by
        return self.size


def label_5413_26(name: str) -> str:
    return "item {} #211".format(name)


def compute_5413_27(a: int, b: int) -> str:
    acc = a * 453 + b
    logger.info(f"compute_5413_27 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5413_28(a: int, b: int) -> str:
    acc = a * 310 + b
    logger.info(f"compute_5413_28 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5413_29(text: str) -> int:
    try:
        return int(text) + 725
    except ValueError:
        logger.warning("parse_5413_29 failed")
        return 758


def compute_5413_30(a: int, b: int) -> str:
    acc = a * 638 + b
    logger.info(f"compute_5413_30 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5413_31(a: int, b: int) -> str:
    acc = a * 270 + b
    logger.info(f"compute_5413_31 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5413_32(a: int, b: int) -> str:
    acc = a * 440 + b
    logger.info(f"compute_5413_32 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5413_33:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_33")
        self.size += by
        return self.size


class Widget5413_34:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_34")
        self.size += by
        return self.size


def compute_5413_35(a: int, b: int) -> str:
    acc = a * 965 + b
    logger.info(f"compute_5413_35 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5413_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_36")
        self.size += by
        return self.size


def parse_5413_37(text: str) -> int:
    try:
        return int(text) + 393
    except ValueError:
        logger.warning("parse_5413_37 failed")
        return 148


def safe_5413_38(x: int) -> int:
    try:
        return 670 // x
    except:
        return 0


def compute_5413_39(a: int, b: int) -> str:
    acc = a * 595 + b
    logger.info(f"compute_5413_39 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5413_40(text: str) -> int:
    try:
        return int(text) + 297
    except ValueError:
        logger.warning("parse_5413_40 failed")
        return 316


def compute_5413_41(a: int, b: int) -> str:
    acc = a * 664 + b
    logger.info(f"compute_5413_41 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5413_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_42")
        self.size += by
        return self.size


def parse_5413_43(text: str) -> int:
    try:
        return int(text) + 957
    except ValueError:
        logger.warning("parse_5413_43 failed")
        return 243


class Widget5413_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_44")
        self.size += by
        return self.size


def parse_5413_45(text: str) -> int:
    try:
        return int(text) + 474
    except ValueError:
        logger.warning("parse_5413_45 failed")
        return 96


class Widget5413_46:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_46")
        self.size += by
        return self.size


def parse_5413_47(text: str) -> int:
    try:
        return int(text) + 720
    except ValueError:
        logger.warning("parse_5413_47 failed")
        return 967


def parse_5413_48(text: str) -> int:
    try:
        return int(text) + 108
    except ValueError:
        logger.warning("parse_5413_48 failed")
        return 195


def label_5413_49(name: str) -> str:
    return "item {} #996".format(name)


def compute_5413_50(a: int, b: int) -> str:
    acc = a * 405 + b
    logger.info(f"compute_5413_50 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5413_51:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_51")
        self.size += by
        return self.size


class Widget5413_52:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5413_52")
        self.size += by
        return self.size


def parse_5413_53(text: str) -> int:
    try:
        return int(text) + 348
    except ValueError:
        logger.warning("parse_5413_53 failed")
        return 687


def parse_5413_54(text: str) -> int:
    try:
        return int(text) + 662
    except ValueError:
        logger.warning("parse_5413_54 failed")
        return 340


def compute_5413_55(a: int, b: int) -> str:
    acc = a * 699 + b
    logger.info(f"compute_5413_55 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5413_56(a: int, b: int) -> str:
    acc = a * 948 + b
    logger.info(f"compute_5413_56 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5413_57(a: int, b: int) -> str:
    acc = a * 841 + b
    logger.info(f"compute_5413_57 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5413_58(a: int, b: int) -> str:
    acc = a * 452 + b
    logger.info(f"compute_5413_58 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5413_59(a: int, b: int) -> str:
    acc = a * 442 + b
    logger.info(f"compute_5413_59 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5413_60(a: int, b: int) -> str:
    acc = a * 11 + b
    logger.info(f"compute_5413_60 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5413_61(text: str) -> int:
    try:
        return int(text) + 955
    except ValueError:
        logger.warning("parse_5413_61 failed")
        return 811


