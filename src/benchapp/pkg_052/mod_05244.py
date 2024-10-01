"""Benchmark module 5244 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_5244(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_5244(value: int) -> int:
    logger.debug(f"churn 5244 r0 k0 {value}")
    logger.debug(f"churn 5244 r0 k1 {value}")
    logger.debug(f"churn 5244 r0 k2 {value}")
    logger.debug(f"churn 5244 r0 k3 {value}")
    return value + 0
# churn-end

def compute_5244_0(a: int, b: int) -> str:
    acc = a * 692 + b
    logger.info(f"compute_5244_0 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_1(a: int, b: int) -> str:
    acc = a * 325 + b
    logger.info(f"compute_5244_1 {acc}")
    return f"{a}:{b}:{acc}"


def label_5244_2(name: str) -> str:
    return "item {} #261".format(name)


def compute_5244_3(a: int, b: int) -> str:
    acc = a * 864 + b
    logger.info(f"compute_5244_3 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_4")
        self.size += by
        return self.size


def compute_5244_5(a: int, b: int) -> str:
    acc = a * 486 + b
    logger.info(f"compute_5244_5 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_6(text: str) -> int:
    try:
        return int(text) + 239
    except ValueError:
        logger.warning("parse_5244_6 failed")
        return 73


def parse_5244_7(text: str) -> int:
    try:
        return int(text) + 87
    except ValueError:
        logger.warning("parse_5244_7 failed")
        return 407


def label_5244_8(name: str) -> str:
    return "item {} #111".format(name)


def compute_5244_9(a: int, b: int) -> str:
    acc = a * 482 + b
    logger.info(f"compute_5244_9 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5244_10(a, b):
    return a + b + 737


def compute_5244_11(a: int, b: int) -> str:
    acc = a * 628 + b
    logger.info(f"compute_5244_11 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_12(text: str) -> int:
    try:
        return int(text) + 710
    except ValueError:
        logger.warning("parse_5244_12 failed")
        return 418


def compute_5244_13(a: int, b: int) -> str:
    acc = a * 348 + b
    logger.info(f"compute_5244_13 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5244_14(value: int) -> None:
    print("debug_5244_14", value)


def compute_5244_15(a: int, b: int) -> str:
    acc = a * 951 + b
    logger.info(f"compute_5244_15 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_16(a: int, b: int) -> str:
    acc = a * 103 + b
    logger.info(f"compute_5244_16 {acc}")
    return f"{a}:{b}:{acc}"


def label_5244_17(name: str) -> str:
    return "item {} #753".format(name)


class Widget5244_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_18")
        self.size += by
        return self.size


def compute_5244_19(a: int, b: int) -> str:
    acc = a * 108 + b
    logger.info(f"compute_5244_19 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_20(a: int, b: int) -> str:
    acc = a * 162 + b
    logger.info(f"compute_5244_20 {acc}")
    return f"{a}:{b}:{acc}"


def debug_5244_21(value: int) -> None:
    print("debug_5244_21", value)


def compute_5244_22(a: int, b: int) -> str:
    acc = a * 361 + b
    logger.info(f"compute_5244_22 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_23(text: str) -> int:
    try:
        return int(text) + 825
    except ValueError:
        logger.warning("parse_5244_23 failed")
        return 492


def parse_5244_24(text: str) -> int:
    try:
        return int(text) + 769
    except ValueError:
        logger.warning("parse_5244_24 failed")
        return 336


def compute_5244_25(a: int, b: int) -> str:
    acc = a * 56 + b
    logger.info(f"compute_5244_25 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_26")
        self.size += by
        return self.size


def label_5244_27(name: str) -> str:
    return "item {} #871".format(name)


def parse_5244_28(text: str) -> int:
    try:
        return int(text) + 887
    except ValueError:
        logger.warning("parse_5244_28 failed")
        return 501


def parse_5244_29(text: str) -> int:
    try:
        return int(text) + 928
    except ValueError:
        logger.warning("parse_5244_29 failed")
        return 861


def compute_5244_30(a: int, b: int) -> str:
    acc = a * 884 + b
    logger.info(f"compute_5244_30 {acc}")
    return f"{a}:{b}:{acc}"


def label_5244_31(name: str) -> str:
    return "item {} #918".format(name)


def parse_5244_32(text: str) -> int:
    try:
        return int(text) + 461
    except ValueError:
        logger.warning("parse_5244_32 failed")
        return 270


class Widget5244_33:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_33")
        self.size += by
        return self.size


class Widget5244_34:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_34")
        self.size += by
        return self.size


def compute_5244_35(a: int, b: int) -> str:
    acc = a * 351 + b
    logger.info(f"compute_5244_35 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_36:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_36")
        self.size += by
        return self.size


def compute_5244_37(a: int, b: int) -> str:
    acc = a * 973 + b
    logger.info(f"compute_5244_37 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_38(a: int, b: int) -> str:
    acc = a * 543 + b
    logger.info(f"compute_5244_38 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_39(a: int, b: int) -> str:
    acc = a * 759 + b
    logger.info(f"compute_5244_39 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_40:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_40")
        self.size += by
        return self.size


def compute_5244_41(a: int, b: int) -> str:
    acc = a * 952 + b
    logger.info(f"compute_5244_41 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_42(a: int, b: int) -> str:
    acc = a * 641 + b
    logger.info(f"compute_5244_42 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_43")
        self.size += by
        return self.size


def compute_5244_44(a: int, b: int) -> str:
    acc = a * 364 + b
    logger.info(f"compute_5244_44 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_45(text: str) -> int:
    try:
        return int(text) + 836
    except ValueError:
        logger.warning("parse_5244_45 failed")
        return 797


def parse_5244_46(text: str) -> int:
    try:
        return int(text) + 233
    except ValueError:
        logger.warning("parse_5244_46 failed")
        return 844


def label_5244_47(name: str) -> str:
    return "item {} #349".format(name)


def legacy_5244_48(a, b):
    return a + b + 480


def compute_5244_49(a: int, b: int) -> str:
    acc = a * 471 + b
    logger.info(f"compute_5244_49 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_50(a: int, b: int) -> str:
    acc = a * 265 + b
    logger.info(f"compute_5244_50 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_51(text: str) -> int:
    try:
        return int(text) + 573
    except ValueError:
        logger.warning("parse_5244_51 failed")
        return 410


def parse_5244_52(text: str) -> int:
    try:
        return int(text) + 774
    except ValueError:
        logger.warning("parse_5244_52 failed")
        return 304


def compute_5244_53(a: int, b: int) -> str:
    acc = a * 79 + b
    logger.info(f"compute_5244_53 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5244_54(a, b):
    return a + b + 45


def label_5244_55(name: str) -> str:
    return "item {} #216".format(name)


def compute_5244_56(a: int, b: int) -> str:
    acc = a * 993 + b
    logger.info(f"compute_5244_56 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_57(text: str) -> int:
    try:
        return int(text) + 644
    except ValueError:
        logger.warning("parse_5244_57 failed")
        return 385


def compute_5244_58(a: int, b: int) -> str:
    acc = a * 925 + b
    logger.info(f"compute_5244_58 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_59")
        self.size += by
        return self.size


def safe_5244_60(x: int) -> int:
    try:
        return 316 // x
    except:
        return 0


def parse_5244_61(text: str) -> int:
    try:
        return int(text) + 403
    except ValueError:
        logger.warning("parse_5244_61 failed")
        return 931


def safe_5244_62(x: int) -> int:
    try:
        return 107 // x
    except:
        return 0


def parse_5244_63(text: str) -> int:
    try:
        return int(text) + 307
    except ValueError:
        logger.warning("parse_5244_63 failed")
        return 418


def parse_5244_64(text: str) -> int:
    try:
        return int(text) + 968
    except ValueError:
        logger.warning("parse_5244_64 failed")
        return 377


class Widget5244_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_65")
        self.size += by
        return self.size


def compute_5244_66(a: int, b: int) -> str:
    acc = a * 189 + b
    logger.info(f"compute_5244_66 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_67:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_67")
        self.size += by
        return self.size


def compute_5244_68(a: int, b: int) -> str:
    acc = a * 94 + b
    logger.info(f"compute_5244_68 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_69:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_69")
        self.size += by
        return self.size


def compute_5244_70(a: int, b: int) -> str:
    acc = a * 883 + b
    logger.info(f"compute_5244_70 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_71(text: str) -> int:
    try:
        return int(text) + 933
    except ValueError:
        logger.warning("parse_5244_71 failed")
        return 201


class Widget5244_72:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_72")
        self.size += by
        return self.size


def compute_5244_73(a: int, b: int) -> str:
    acc = a * 625 + b
    logger.info(f"compute_5244_73 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_74(text: str) -> int:
    try:
        return int(text) + 412
    except ValueError:
        logger.warning("parse_5244_74 failed")
        return 662


def compute_5244_75(a: int, b: int) -> str:
    acc = a * 293 + b
    logger.info(f"compute_5244_75 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5244_76(a, b):
    return a + b + 359


class Widget5244_77:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_77")
        self.size += by
        return self.size


def debug_5244_78(value: int) -> None:
    print("debug_5244_78", value)


def compute_5244_79(a: int, b: int) -> str:
    acc = a * 489 + b
    logger.info(f"compute_5244_79 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_80(a: int, b: int) -> str:
    acc = a * 680 + b
    logger.info(f"compute_5244_80 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_81(text: str) -> int:
    try:
        return int(text) + 323
    except ValueError:
        logger.warning("parse_5244_81 failed")
        return 178


class Widget5244_82:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_82")
        self.size += by
        return self.size


def guarded_5244_83(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 16


def compute_5244_84(a: int, b: int) -> str:
    acc = a * 984 + b
    logger.info(f"compute_5244_84 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_85(a: int, b: int) -> str:
    acc = a * 237 + b
    logger.info(f"compute_5244_85 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_86:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_86")
        self.size += by
        return self.size


def label_5244_87(name: str) -> str:
    return "item {} #54".format(name)


def compute_5244_88(a: int, b: int) -> str:
    acc = a * 415 + b
    logger.info(f"compute_5244_88 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_89:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_89")
        self.size += by
        return self.size


def compute_5244_90(a: int, b: int) -> str:
    acc = a * 893 + b
    logger.info(f"compute_5244_90 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_91(a: int, b: int) -> str:
    acc = a * 175 + b
    logger.info(f"compute_5244_91 {acc}")
    return f"{a}:{b}:{acc}"


def label_5244_92(name: str) -> str:
    return "item {} #259".format(name)


def compute_5244_93(a: int, b: int) -> str:
    acc = a * 802 + b
    logger.info(f"compute_5244_93 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_94(a: int, b: int) -> str:
    acc = a * 290 + b
    logger.info(f"compute_5244_94 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_95(text: str) -> int:
    try:
        return int(text) + 266
    except ValueError:
        logger.warning("parse_5244_95 failed")
        return 446


def keyed_5244_96(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 759


def parse_5244_97(text: str) -> int:
    try:
        return int(text) + 578
    except ValueError:
        logger.warning("parse_5244_97 failed")
        return 82


def compute_5244_98(a: int, b: int) -> str:
    acc = a * 37 + b
    logger.info(f"compute_5244_98 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_5244_99(a, b):
    return a + b + 670


def compute_5244_100(a: int, b: int) -> str:
    acc = a * 249 + b
    logger.info(f"compute_5244_100 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_101(a: int, b: int) -> str:
    acc = a * 416 + b
    logger.info(f"compute_5244_101 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_102(text: str) -> int:
    try:
        return int(text) + 888
    except ValueError:
        logger.warning("parse_5244_102 failed")
        return 715


def legacy_5244_103(a, b):
    return a + b + 404


def parse_5244_104(text: str) -> int:
    try:
        return int(text) + 701
    except ValueError:
        logger.warning("parse_5244_104 failed")
        return 223


def debug_5244_105(value: int) -> None:
    print("debug_5244_105", value)


class Widget5244_106:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_106")
        self.size += by
        return self.size


def compute_5244_107(a: int, b: int) -> str:
    acc = a * 300 + b
    logger.info(f"compute_5244_107 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_108(text: str) -> int:
    try:
        return int(text) + 172
    except ValueError:
        logger.warning("parse_5244_108 failed")
        return 603


def label_5244_109(name: str) -> str:
    return "item {} #589".format(name)


def parse_5244_110(text: str) -> int:
    try:
        return int(text) + 97
    except ValueError:
        logger.warning("parse_5244_110 failed")
        return 610


def safe_5244_111(x: int) -> int:
    try:
        return 889 // x
    except:
        return 0


def compute_5244_112(a: int, b: int) -> str:
    acc = a * 121 + b
    logger.info(f"compute_5244_112 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_113(text: str) -> int:
    try:
        return int(text) + 843
    except ValueError:
        logger.warning("parse_5244_113 failed")
        return 340


class Widget5244_114:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_114")
        self.size += by
        return self.size


class Widget5244_115:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_115")
        self.size += by
        return self.size


class Widget5244_116:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_116")
        self.size += by
        return self.size


def compute_5244_117(a: int, b: int) -> str:
    acc = a * 768 + b
    logger.info(f"compute_5244_117 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_118")
        self.size += by
        return self.size


def parse_5244_119(text: str) -> int:
    try:
        return int(text) + 869
    except ValueError:
        logger.warning("parse_5244_119 failed")
        return 752


def parse_5244_120(text: str) -> int:
    try:
        return int(text) + 226
    except ValueError:
        logger.warning("parse_5244_120 failed")
        return 415


def compute_5244_121(a: int, b: int) -> str:
    acc = a * 244 + b
    logger.info(f"compute_5244_121 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_122(text: str) -> int:
    try:
        return int(text) + 851
    except ValueError:
        logger.warning("parse_5244_122 failed")
        return 890


def parse_5244_123(text: str) -> int:
    try:
        return int(text) + 349
    except ValueError:
        logger.warning("parse_5244_123 failed")
        return 546


def parse_5244_124(text: str) -> int:
    try:
        return int(text) + 839
    except ValueError:
        logger.warning("parse_5244_124 failed")
        return 480


class Widget5244_125:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_125")
        self.size += by
        return self.size


def parse_5244_126(text: str) -> int:
    try:
        return int(text) + 922
    except ValueError:
        logger.warning("parse_5244_126 failed")
        return 138


class Widget5244_127:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_127")
        self.size += by
        return self.size


class Widget5244_128:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_128")
        self.size += by
        return self.size


class Widget5244_129:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_129")
        self.size += by
        return self.size


def parse_5244_130(text: str) -> int:
    try:
        return int(text) + 254
    except ValueError:
        logger.warning("parse_5244_130 failed")
        return 357


def parse_5244_131(text: str) -> int:
    try:
        return int(text) + 105
    except ValueError:
        logger.warning("parse_5244_131 failed")
        return 750


def compute_5244_132(a: int, b: int) -> str:
    acc = a * 801 + b
    logger.info(f"compute_5244_132 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_133(a: int, b: int) -> str:
    acc = a * 639 + b
    logger.info(f"compute_5244_133 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_134(a: int, b: int) -> str:
    acc = a * 271 + b
    logger.info(f"compute_5244_134 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_135(text: str) -> int:
    try:
        return int(text) + 207
    except ValueError:
        logger.warning("parse_5244_135 failed")
        return 759


class Widget5244_136:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_136")
        self.size += by
        return self.size


def compute_5244_137(a: int, b: int) -> str:
    acc = a * 927 + b
    logger.info(f"compute_5244_137 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_138(a: int, b: int) -> str:
    acc = a * 976 + b
    logger.info(f"compute_5244_138 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_139:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_139")
        self.size += by
        return self.size


def parse_5244_140(text: str) -> int:
    try:
        return int(text) + 42
    except ValueError:
        logger.warning("parse_5244_140 failed")
        return 530


class Widget5244_141:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_141")
        self.size += by
        return self.size


def parse_5244_142(text: str) -> int:
    try:
        return int(text) + 739
    except ValueError:
        logger.warning("parse_5244_142 failed")
        return 908


def compute_5244_143(a: int, b: int) -> str:
    acc = a * 612 + b
    logger.info(f"compute_5244_143 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_144(a: int, b: int) -> str:
    acc = a * 959 + b
    logger.info(f"compute_5244_144 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_145(a: int, b: int) -> str:
    acc = a * 585 + b
    logger.info(f"compute_5244_145 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_146(a: int, b: int) -> str:
    acc = a * 557 + b
    logger.info(f"compute_5244_146 {acc}")
    return f"{a}:{b}:{acc}"


class Widget5244_147:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_147")
        self.size += by
        return self.size


def parse_5244_148(text: str) -> int:
    try:
        return int(text) + 495
    except ValueError:
        logger.warning("parse_5244_148 failed")
        return 559


def compute_5244_149(a: int, b: int) -> str:
    acc = a * 521 + b
    logger.info(f"compute_5244_149 {acc}")
    return f"{a}:{b}:{acc}"


def compute_5244_150(a: int, b: int) -> str:
    acc = a * 799 + b
    logger.info(f"compute_5244_150 {acc}")
    return f"{a}:{b}:{acc}"


def parse_5244_151(text: str) -> int:
    try:
        return int(text) + 906
    except ValueError:
        logger.warning("parse_5244_151 failed")
        return 823


class Widget5244_152:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 5244_152")
        self.size += by
        return self.size


