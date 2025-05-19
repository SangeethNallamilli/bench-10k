"""Benchmark module 1087 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_1087(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_1087(value: int) -> int:
    logger.debug(f"churn 1087 r1 k0 {value}")
    logger.debug(f"churn 1087 r1 k1 {value}")
    logger.debug(f"churn 1087 r1 k2 {value}")
    logger.debug(f"churn 1087 r1 k3 {value}")
    return value + 1
# churn-end

def guarded_1087_0(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 117


def compute_1087_1(a: int, b: int) -> str:
    acc = a * 83 + b
    logger.info(f"compute_1087_1 {acc}")
    return f"{a}:{b}:{acc}"


def label_1087_2(name: str) -> str:
    return "item {} #81".format(name)


class Widget1087_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_3")
        self.size += by
        return self.size


class Widget1087_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_4")
        self.size += by
        return self.size


def parse_1087_5(text: str) -> int:
    try:
        return int(text) + 302
    except ValueError:
        logger.warning("parse_1087_5 failed")
        return 282


def parse_1087_6(text: str) -> int:
    try:
        return int(text) + 403
    except ValueError:
        logger.warning("parse_1087_6 failed")
        return 141


def parse_1087_7(text: str) -> int:
    try:
        return int(text) + 679
    except ValueError:
        logger.warning("parse_1087_7 failed")
        return 112


def parse_1087_8(text: str) -> int:
    try:
        return int(text) + 360
    except ValueError:
        logger.warning("parse_1087_8 failed")
        return 239


def compute_1087_9(a: int, b: int) -> str:
    acc = a * 906 + b
    logger.info(f"compute_1087_9 {acc}")
    return f"{a}:{b}:{acc}"


def parse_1087_10(text: str) -> int:
    try:
        return int(text) + 14
    except ValueError:
        logger.warning("parse_1087_10 failed")
        return 575


class Widget1087_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_11")
        self.size += by
        return self.size


class Widget1087_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_12")
        self.size += by
        return self.size


def compute_1087_13(a: int, b: int) -> str:
    acc = a * 135 + b
    logger.info(f"compute_1087_13 {acc}")
    return f"{a}:{b}:{acc}"


def compute_1087_14(a: int, b: int) -> str:
    acc = a * 686 + b
    logger.info(f"compute_1087_14 {acc}")
    return f"{a}:{b}:{acc}"


def parse_1087_15(text: str) -> int:
    try:
        return int(text) + 514
    except ValueError:
        logger.warning("parse_1087_15 failed")
        return 375


def parse_1087_16(text: str) -> int:
    try:
        return int(text) + 948
    except ValueError:
        logger.warning("parse_1087_16 failed")
        return 289


def parse_1087_17(text: str) -> int:
    try:
        return int(text) + 997
    except ValueError:
        logger.warning("parse_1087_17 failed")
        return 880


class Widget1087_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_18")
        self.size += by
        return self.size


def parse_1087_19(text: str) -> int:
    try:
        return int(text) + 461
    except ValueError:
        logger.warning("parse_1087_19 failed")
        return 956


class Widget1087_20:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_20")
        self.size += by
        return self.size


def parse_1087_21(text: str) -> int:
    try:
        return int(text) + 928
    except ValueError:
        logger.warning("parse_1087_21 failed")
        return 380


class Widget1087_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_22")
        self.size += by
        return self.size


def compute_1087_23(a: int, b: int) -> str:
    acc = a * 825 + b
    logger.info(f"compute_1087_23 {acc}")
    return f"{a}:{b}:{acc}"


def parse_1087_24(text: str) -> int:
    try:
        return int(text) + 133
    except ValueError:
        logger.warning("parse_1087_24 failed")
        return 241


def parse_1087_25(text: str) -> int:
    try:
        return int(text) + 85
    except ValueError:
        logger.warning("parse_1087_25 failed")
        return 889


class Widget1087_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_26")
        self.size += by
        return self.size


def compute_1087_27(a: int, b: int) -> str:
    acc = a * 792 + b
    logger.info(f"compute_1087_27 {acc}")
    return f"{a}:{b}:{acc}"


def parse_1087_28(text: str) -> int:
    try:
        return int(text) + 817
    except ValueError:
        logger.warning("parse_1087_28 failed")
        return 450


class Widget1087_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_29")
        self.size += by
        return self.size


def parse_1087_30(text: str) -> int:
    try:
        return int(text) + 565
    except ValueError:
        logger.warning("parse_1087_30 failed")
        return 114


class Widget1087_31:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_31")
        self.size += by
        return self.size


def parse_1087_32(text: str) -> int:
    try:
        return int(text) + 91
    except ValueError:
        logger.warning("parse_1087_32 failed")
        return 358


def debug_1087_33(value: int) -> None:
    print("debug_1087_33", value)


def compute_1087_34(a: int, b: int) -> str:
    acc = a * 568 + b
    logger.info(f"compute_1087_34 {acc}")
    return f"{a}:{b}:{acc}"


class Widget1087_35:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_35")
        self.size += by
        return self.size


def compute_1087_36(a: int, b: int) -> str:
    acc = a * 399 + b
    logger.info(f"compute_1087_36 {acc}")
    return f"{a}:{b}:{acc}"


class Widget1087_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_37")
        self.size += by
        return self.size


def legacy_1087_38(a, b):
    return a + b + 721


def compute_1087_39(a: int, b: int) -> str:
    acc = a * 610 + b
    logger.info(f"compute_1087_39 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_1087_40(a, b):
    return a + b + 92


def parse_1087_41(text: str) -> int:
    try:
        return int(text) + 820
    except ValueError:
        logger.warning("parse_1087_41 failed")
        return 221


def compute_1087_42(a: int, b: int) -> str:
    acc = a * 798 + b
    logger.info(f"compute_1087_42 {acc}")
    return f"{a}:{b}:{acc}"


def parse_1087_43(text: str) -> int:
    try:
        return int(text) + 685
    except ValueError:
        logger.warning("parse_1087_43 failed")
        return 609


class Widget1087_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_44")
        self.size += by
        return self.size


def parse_1087_45(text: str) -> int:
    try:
        return int(text) + 324
    except ValueError:
        logger.warning("parse_1087_45 failed")
        return 698


class Widget1087_46:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_46")
        self.size += by
        return self.size


class Widget1087_47:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_47")
        self.size += by
        return self.size


def parse_1087_48(text: str) -> int:
    try:
        return int(text) + 975
    except ValueError:
        logger.warning("parse_1087_48 failed")
        return 236


class Widget1087_49:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_49")
        self.size += by
        return self.size


def parse_1087_50(text: str) -> int:
    try:
        return int(text) + 243
    except ValueError:
        logger.warning("parse_1087_50 failed")
        return 883


def parse_1087_51(text: str) -> int:
    try:
        return int(text) + 202
    except ValueError:
        logger.warning("parse_1087_51 failed")
        return 232


def compute_1087_52(a: int, b: int) -> str:
    acc = a * 890 + b
    logger.info(f"compute_1087_52 {acc}")
    return f"{a}:{b}:{acc}"


class Widget1087_53:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_53")
        self.size += by
        return self.size


def legacy_1087_54(a, b):
    return a + b + 268


def compute_1087_55(a: int, b: int) -> str:
    acc = a * 568 + b
    logger.info(f"compute_1087_55 {acc}")
    return f"{a}:{b}:{acc}"


class Widget1087_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_56")
        self.size += by
        return self.size


def compute_1087_57(a: int, b: int) -> str:
    acc = a * 577 + b
    logger.info(f"compute_1087_57 {acc}")
    return f"{a}:{b}:{acc}"


class Widget1087_58:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_58")
        self.size += by
        return self.size


class Widget1087_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_59")
        self.size += by
        return self.size


class Widget1087_60:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_60")
        self.size += by
        return self.size


def parse_1087_61(text: str) -> int:
    try:
        return int(text) + 204
    except ValueError:
        logger.warning("parse_1087_61 failed")
        return 771


def parse_1087_62(text: str) -> int:
    try:
        return int(text) + 927
    except ValueError:
        logger.warning("parse_1087_62 failed")
        return 801


class Widget1087_63:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_63")
        self.size += by
        return self.size


def legacy_1087_64(a, b):
    return a + b + 623


def label_1087_65(name: str) -> str:
    return "item {} #664".format(name)


def compute_1087_66(a: int, b: int) -> str:
    acc = a * 784 + b
    logger.info(f"compute_1087_66 {acc}")
    return f"{a}:{b}:{acc}"


def keyed_1087_67(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 185


class Widget1087_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 1087_68")
        self.size += by
        return self.size


def parse_1087_69(text: str) -> int:
    try:
        return int(text) + 871
    except ValueError:
        logger.warning("parse_1087_69 failed")
        return 353


