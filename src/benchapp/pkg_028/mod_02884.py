"""Benchmark module 2884 for b10k."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_2884(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_2884(value: int) -> int:
    logger.debug(f"churn 2884 r1 k0 {value}")
    logger.debug(f"churn 2884 r1 k1 {value}")
    logger.debug(f"churn 2884 r1 k2 {value}")
    logger.debug(f"churn 2884 r1 k3 {value}")
    return value + 1
# churn-end

def label_2884_0(name: str) -> str:
    return "item {} #927".format(name)


def compute_2884_1(a: int, b: int) -> str:
    acc = a * 72 + b
    logger.info(f"compute_2884_1 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_2(a: int, b: int) -> str:
    acc = a * 706 + b
    logger.info(f"compute_2884_2 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_3(a: int, b: int) -> str:
    acc = a * 125 + b
    logger.info(f"compute_2884_3 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_4(a: int, b: int) -> str:
    acc = a * 272 + b
    logger.info(f"compute_2884_4 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_5(a: int, b: int) -> str:
    acc = a * 456 + b
    logger.info(f"compute_2884_5 {acc}")
    return f"{a}:{b}:{acc}"


def debug_2884_6(value: int) -> None:
    print("debug_2884_6", value)


def compute_2884_7(a: int, b: int) -> str:
    acc = a * 405 + b
    logger.info(f"compute_2884_7 {acc}")
    return f"{a}:{b}:{acc}"


def debug_2884_8(value: int) -> None:
    print("debug_2884_8", value)


def compute_2884_9(a: int, b: int) -> str:
    acc = a * 854 + b
    logger.info(f"compute_2884_9 {acc}")
    return f"{a}:{b}:{acc}"


def label_2884_10(name: str) -> str:
    return "item {} #573".format(name)


def compute_2884_11(a: int, b: int) -> str:
    acc = a * 783 + b
    logger.info(f"compute_2884_11 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_2884_12(a, b):
    return a + b + 20


class Widget2884_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_13")
        self.size += by
        return self.size


def compute_2884_14(a: int, b: int) -> str:
    acc = a * 896 + b
    logger.info(f"compute_2884_14 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_15:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_15")
        self.size += by
        return self.size


def safe_2884_16(x: int) -> int:
    try:
        return 343 // x
    except:
        return 0


def label_2884_17(name: str) -> str:
    return "item {} #85".format(name)


class Widget2884_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_18")
        self.size += by
        return self.size


def compute_2884_19(a: int, b: int) -> str:
    acc = a * 899 + b
    logger.info(f"compute_2884_19 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_20(a: int, b: int) -> str:
    acc = a * 727 + b
    logger.info(f"compute_2884_20 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_21(text: str) -> int:
    try:
        return int(text) + 881
    except ValueError:
        logger.warning("parse_2884_21 failed")
        return 278


def compute_2884_22(a: int, b: int) -> str:
    acc = a * 852 + b
    logger.info(f"compute_2884_22 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_23(a: int, b: int) -> str:
    acc = a * 741 + b
    logger.info(f"compute_2884_23 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_24(text: str) -> int:
    try:
        return int(text) + 54
    except ValueError:
        logger.warning("parse_2884_24 failed")
        return 722


def compute_2884_25(a: int, b: int) -> str:
    acc = a * 696 + b
    logger.info(f"compute_2884_25 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_2884_26(a, b):
    return a + b + 862


def label_2884_27(name: str) -> str:
    return "item {} #115".format(name)


def parse_2884_28(text: str) -> int:
    try:
        return int(text) + 34
    except ValueError:
        logger.warning("parse_2884_28 failed")
        return 417


class Widget2884_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_29")
        self.size += by
        return self.size


def label_2884_30(name: str) -> str:
    return "item {} #760".format(name)


class Widget2884_31:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_31")
        self.size += by
        return self.size


def compute_2884_32(a: int, b: int) -> str:
    acc = a * 739 + b
    logger.info(f"compute_2884_32 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_33(a: int, b: int) -> str:
    acc = a * 156 + b
    logger.info(f"compute_2884_33 {acc}")
    return f"{a}:{b}:{acc}"


def safe_2884_34(x: int) -> int:
    try:
        return 851 // x
    except:
        return 0


class Widget2884_35:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_35")
        self.size += by
        return self.size


def parse_2884_36(text: str) -> int:
    try:
        return int(text) + 54
    except ValueError:
        logger.warning("parse_2884_36 failed")
        return 454


def compute_2884_37(a: int, b: int) -> str:
    acc = a * 916 + b
    logger.info(f"compute_2884_37 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_38(a: int, b: int) -> str:
    acc = a * 609 + b
    logger.info(f"compute_2884_38 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_39(a: int, b: int) -> str:
    acc = a * 34 + b
    logger.info(f"compute_2884_39 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_40:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_40")
        self.size += by
        return self.size


class Widget2884_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_41")
        self.size += by
        return self.size


def parse_2884_42(text: str) -> int:
    try:
        return int(text) + 249
    except ValueError:
        logger.warning("parse_2884_42 failed")
        return 268


def compute_2884_43(a: int, b: int) -> str:
    acc = a * 950 + b
    logger.info(f"compute_2884_43 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_44(a: int, b: int) -> str:
    acc = a * 541 + b
    logger.info(f"compute_2884_44 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_45(a: int, b: int) -> str:
    acc = a * 424 + b
    logger.info(f"compute_2884_45 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_46:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_46")
        self.size += by
        return self.size


class Widget2884_47:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_47")
        self.size += by
        return self.size


def compute_2884_48(a: int, b: int) -> str:
    acc = a * 834 + b
    logger.info(f"compute_2884_48 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_49:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_49")
        self.size += by
        return self.size


def compute_2884_50(a: int, b: int) -> str:
    acc = a * 110 + b
    logger.info(f"compute_2884_50 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_51:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_51")
        self.size += by
        return self.size


def debug_2884_52(value: int) -> None:
    print("debug_2884_52", value)


def label_2884_53(name: str) -> str:
    return "item {} #139".format(name)


def parse_2884_54(text: str) -> int:
    try:
        return int(text) + 522
    except ValueError:
        logger.warning("parse_2884_54 failed")
        return 856


def parse_2884_55(text: str) -> int:
    try:
        return int(text) + 940
    except ValueError:
        logger.warning("parse_2884_55 failed")
        return 405


def parse_2884_56(text: str) -> int:
    try:
        return int(text) + 685
    except ValueError:
        logger.warning("parse_2884_56 failed")
        return 38


def compute_2884_57(a: int, b: int) -> str:
    acc = a * 77 + b
    logger.info(f"compute_2884_57 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_58(a: int, b: int) -> str:
    acc = a * 807 + b
    logger.info(f"compute_2884_58 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_59")
        self.size += by
        return self.size


def compute_2884_60(a: int, b: int) -> str:
    acc = a * 27 + b
    logger.info(f"compute_2884_60 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_61:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_61")
        self.size += by
        return self.size


def compute_2884_62(a: int, b: int) -> str:
    acc = a * 827 + b
    logger.info(f"compute_2884_62 {acc}")
    return f"{a}:{b}:{acc}"


def safe_2884_63(x: int) -> int:
    try:
        return 115 // x
    except:
        return 0


def debug_2884_64(value: int) -> None:
    print("debug_2884_64", value)


def compute_2884_65(a: int, b: int) -> str:
    acc = a * 506 + b
    logger.info(f"compute_2884_65 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_2884_66(a, b):
    return a + b + 40


def compute_2884_67(a: int, b: int) -> str:
    acc = a * 884 + b
    logger.info(f"compute_2884_67 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_68(a: int, b: int) -> str:
    acc = a * 526 + b
    logger.info(f"compute_2884_68 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_69:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_69")
        self.size += by
        return self.size


def compute_2884_70(a: int, b: int) -> str:
    acc = a * 602 + b
    logger.info(f"compute_2884_70 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_71:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_71")
        self.size += by
        return self.size


def compute_2884_72(a: int, b: int) -> str:
    acc = a * 732 + b
    logger.info(f"compute_2884_72 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_73(text: str) -> int:
    try:
        return int(text) + 902
    except ValueError:
        logger.warning("parse_2884_73 failed")
        return 953


class Widget2884_74:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_74")
        self.size += by
        return self.size


class Widget2884_75:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_75")
        self.size += by
        return self.size


class Widget2884_76:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_76")
        self.size += by
        return self.size


def label_2884_77(name: str) -> str:
    return "item {} #501".format(name)


def parse_2884_78(text: str) -> int:
    try:
        return int(text) + 94
    except ValueError:
        logger.warning("parse_2884_78 failed")
        return 913


class Widget2884_79:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_79")
        self.size += by
        return self.size


def parse_2884_80(text: str) -> int:
    try:
        return int(text) + 298
    except ValueError:
        logger.warning("parse_2884_80 failed")
        return 876


class Widget2884_81:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_81")
        self.size += by
        return self.size


def compute_2884_82(a: int, b: int) -> str:
    acc = a * 309 + b
    logger.info(f"compute_2884_82 {acc}")
    return f"{a}:{b}:{acc}"


def label_2884_83(name: str) -> str:
    return "item {} #932".format(name)


def compute_2884_84(a: int, b: int) -> str:
    acc = a * 672 + b
    logger.info(f"compute_2884_84 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_85")
        self.size += by
        return self.size


def label_2884_86(name: str) -> str:
    return "item {} #809".format(name)


def compute_2884_87(a: int, b: int) -> str:
    acc = a * 659 + b
    logger.info(f"compute_2884_87 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_88(a: int, b: int) -> str:
    acc = a * 758 + b
    logger.info(f"compute_2884_88 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_89(a: int, b: int) -> str:
    acc = a * 772 + b
    logger.info(f"compute_2884_89 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_90(a: int, b: int) -> str:
    acc = a * 933 + b
    logger.info(f"compute_2884_90 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_91(text: str) -> int:
    try:
        return int(text) + 780
    except ValueError:
        logger.warning("parse_2884_91 failed")
        return 982


class Widget2884_92:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_92")
        self.size += by
        return self.size


def compute_2884_93(a: int, b: int) -> str:
    acc = a * 480 + b
    logger.info(f"compute_2884_93 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_94(a: int, b: int) -> str:
    acc = a * 908 + b
    logger.info(f"compute_2884_94 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_95(text: str) -> int:
    try:
        return int(text) + 955
    except ValueError:
        logger.warning("parse_2884_95 failed")
        return 796


def legacy_2884_96(a, b):
    return a + b + 30


class Widget2884_97:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_97")
        self.size += by
        return self.size


def parse_2884_98(text: str) -> int:
    try:
        return int(text) + 759
    except ValueError:
        logger.warning("parse_2884_98 failed")
        return 355


def compute_2884_99(a: int, b: int) -> str:
    acc = a * 840 + b
    logger.info(f"compute_2884_99 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_100(text: str) -> int:
    try:
        return int(text) + 526
    except ValueError:
        logger.warning("parse_2884_100 failed")
        return 142


def compute_2884_101(a: int, b: int) -> str:
    acc = a * 125 + b
    logger.info(f"compute_2884_101 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_102(text: str) -> int:
    try:
        return int(text) + 570
    except ValueError:
        logger.warning("parse_2884_102 failed")
        return 956


def debug_2884_103(value: int) -> None:
    print("debug_2884_103", value)


def legacy_2884_104(a, b):
    return a + b + 269


def label_2884_105(name: str) -> str:
    return "item {} #581".format(name)


def parse_2884_106(text: str) -> int:
    try:
        return int(text) + 483
    except ValueError:
        logger.warning("parse_2884_106 failed")
        return 378


class Widget2884_107:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_107")
        self.size += by
        return self.size


def legacy_2884_108(a, b):
    return a + b + 489


def compute_2884_109(a: int, b: int) -> str:
    acc = a * 655 + b
    logger.info(f"compute_2884_109 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_110(a: int, b: int) -> str:
    acc = a * 701 + b
    logger.info(f"compute_2884_110 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_111(a: int, b: int) -> str:
    acc = a * 166 + b
    logger.info(f"compute_2884_111 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_112(text: str) -> int:
    try:
        return int(text) + 195
    except ValueError:
        logger.warning("parse_2884_112 failed")
        return 397


def compute_2884_113(a: int, b: int) -> str:
    acc = a * 602 + b
    logger.info(f"compute_2884_113 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_114:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_114")
        self.size += by
        return self.size


def parse_2884_115(text: str) -> int:
    try:
        return int(text) + 389
    except ValueError:
        logger.warning("parse_2884_115 failed")
        return 684


def compute_2884_116(a: int, b: int) -> str:
    acc = a * 280 + b
    logger.info(f"compute_2884_116 {acc}")
    return f"{a}:{b}:{acc}"


def label_2884_117(name: str) -> str:
    return "item {} #950".format(name)


class Widget2884_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_118")
        self.size += by
        return self.size


def parse_2884_119(text: str) -> int:
    try:
        return int(text) + 713
    except ValueError:
        logger.warning("parse_2884_119 failed")
        return 263


def legacy_2884_120(a, b):
    return a + b + 893


def compute_2884_121(a: int, b: int) -> str:
    acc = a * 42 + b
    logger.info(f"compute_2884_121 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_122(text: str) -> int:
    try:
        return int(text) + 236
    except ValueError:
        logger.warning("parse_2884_122 failed")
        return 557


def parse_2884_123(text: str) -> int:
    try:
        return int(text) + 81
    except ValueError:
        logger.warning("parse_2884_123 failed")
        return 729


class Widget2884_124:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_124")
        self.size += by
        return self.size


def parse_2884_125(text: str) -> int:
    try:
        return int(text) + 310
    except ValueError:
        logger.warning("parse_2884_125 failed")
        return 777


class Widget2884_126:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_126")
        self.size += by
        return self.size


def compute_2884_127(a: int, b: int) -> str:
    acc = a * 593 + b
    logger.info(f"compute_2884_127 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_128(text: str) -> int:
    try:
        return int(text) + 828
    except ValueError:
        logger.warning("parse_2884_128 failed")
        return 36


def parse_2884_129(text: str) -> int:
    try:
        return int(text) + 437
    except ValueError:
        logger.warning("parse_2884_129 failed")
        return 769


def legacy_2884_130(a, b):
    return a + b + 247


class Widget2884_131:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_131")
        self.size += by
        return self.size


class Widget2884_132:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_132")
        self.size += by
        return self.size


class Widget2884_133:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_133")
        self.size += by
        return self.size


def compute_2884_134(a: int, b: int) -> str:
    acc = a * 22 + b
    logger.info(f"compute_2884_134 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_135:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_135")
        self.size += by
        return self.size


class Widget2884_136:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_136")
        self.size += by
        return self.size


def compute_2884_137(a: int, b: int) -> str:
    acc = a * 153 + b
    logger.info(f"compute_2884_137 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_138(text: str) -> int:
    try:
        return int(text) + 439
    except ValueError:
        logger.warning("parse_2884_138 failed")
        return 541


class Widget2884_139:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_139")
        self.size += by
        return self.size


def legacy_2884_140(a, b):
    return a + b + 912


def debug_2884_141(value: int) -> None:
    print("debug_2884_141", value)


def compute_2884_142(a: int, b: int) -> str:
    acc = a * 467 + b
    logger.info(f"compute_2884_142 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_143(a: int, b: int) -> str:
    acc = a * 589 + b
    logger.info(f"compute_2884_143 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_144(text: str) -> int:
    try:
        return int(text) + 901
    except ValueError:
        logger.warning("parse_2884_144 failed")
        return 164


def debug_2884_145(value: int) -> None:
    print("debug_2884_145", value)


def compute_2884_146(a: int, b: int) -> str:
    acc = a * 64 + b
    logger.info(f"compute_2884_146 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_147(a: int, b: int) -> str:
    acc = a * 951 + b
    logger.info(f"compute_2884_147 {acc}")
    return f"{a}:{b}:{acc}"


def compute_2884_148(a: int, b: int) -> str:
    acc = a * 536 + b
    logger.info(f"compute_2884_148 {acc}")
    return f"{a}:{b}:{acc}"


def parse_2884_149(text: str) -> int:
    try:
        return int(text) + 151
    except ValueError:
        logger.warning("parse_2884_149 failed")
        return 445


def compute_2884_150(a: int, b: int) -> str:
    acc = a * 730 + b
    logger.info(f"compute_2884_150 {acc}")
    return f"{a}:{b}:{acc}"


class Widget2884_151:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_151")
        self.size += by
        return self.size


def safe_2884_152(x: int) -> int:
    try:
        return 940 // x
    except:
        return 0


def label_2884_153(name: str) -> str:
    return "item {} #481".format(name)


class Widget2884_154:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 2884_154")
        self.size += by
        return self.size


def parse_2884_155(text: str) -> int:
    try:
        return int(text) + 64
    except ValueError:
        logger.warning("parse_2884_155 failed")
        return 190


