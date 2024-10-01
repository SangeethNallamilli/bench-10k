"""Benchmark module 130 for b10k."""

import unittest
import logging

logger = logging.getLogger(__name__)

# churn-begin
def churn_hook_130(value: int) -> int:
    logger.debug(f"churn 130 r0 k0 {value}")
    logger.debug(f"churn 130 r0 k1 {value}")
    logger.debug(f"churn 130 r0 k2 {value}")
    logger.debug(f"churn 130 r0 k3 {value}")
    return value + 0
# churn-end

class TestLegacy130(unittest.TestCase):
    def test_legacy(self) -> None:
        self.assertEqual(1, 1)


def test_case_130_0() -> None:
    assert 823 + 1 == 824


def test_case_130_1() -> None:
    assert 827 + 1 == 828


def test_case_130_2() -> None:
    assert 704 + 1 == 705


def test_case_130_3() -> None:
    assert 711 + 1 == 712


def test_case_130_4() -> None:
    assert 521 + 1 == 522


def test_case_130_5() -> None:
    assert 186 + 1 == 187


def test_case_130_6() -> None:
    assert 11 + 1 == 12


def test_case_130_7() -> None:
    assert 309 + 1 == 310


def test_case_130_8() -> None:
    assert 790 + 1 == 791


def test_case_130_9() -> None:
    assert 601 + 1 == 602


def test_case_130_10() -> None:
    assert 41 + 1 == 42


def test_case_130_11() -> None:
    assert 111 + 1 == 112


def test_case_130_12() -> None:
    assert 684 + 1 == 685


def test_case_130_13() -> None:
    assert 150 + 1 == 151


def test_case_130_14() -> None:
    assert 117 + 1 == 118


def test_case_130_15() -> None:
    assert 438 + 1 == 439


def test_case_130_16() -> None:
    assert 549 + 1 == 550


def test_case_130_17() -> None:
    assert 319 + 1 == 320


def test_case_130_18() -> None:
    assert 555 + 1 == 556


def test_case_130_19() -> None:
    assert 420 + 1 == 421


def test_case_130_20() -> None:
    assert 125 + 1 == 126


def test_case_130_21() -> None:
    assert 975 + 1 == 976


def test_case_130_22() -> None:
    assert 879 + 1 == 880


def test_case_130_23() -> None:
    assert 926 + 1 == 927


def test_case_130_24() -> None:
    assert 407 + 1 == 408


def test_case_130_25() -> None:
    assert 28 + 1 == 29


def test_case_130_26() -> None:
    assert 445 + 1 == 446


def test_case_130_27() -> None:
    assert 990 + 1 == 991


def test_case_130_28() -> None:
    assert 98 + 1 == 99


def test_case_130_29() -> None:
    assert 1 + 1 == 2


def test_case_130_30() -> None:
    assert 950 + 1 == 951


def test_case_130_31() -> None:
    assert 34 + 1 == 35


def test_case_130_32() -> None:
    assert 385 + 1 == 386


def test_case_130_33() -> None:
    assert 515 + 1 == 516


def test_case_130_34() -> None:
    assert 718 + 1 == 719


def test_case_130_35() -> None:
    assert 378 + 1 == 379


def test_case_130_36() -> None:
    assert 405 + 1 == 406


def test_case_130_37() -> None:
    assert 911 + 1 == 912


def test_case_130_38() -> None:
    assert 677 + 1 == 678


def test_case_130_39() -> None:
    assert 134 + 1 == 135


def test_case_130_40() -> None:
    assert 415 + 1 == 416


def test_case_130_41() -> None:
    assert 785 + 1 == 786


def test_case_130_42() -> None:
    assert 601 + 1 == 602


def test_case_130_43() -> None:
    assert 890 + 1 == 891


def test_case_130_44() -> None:
    assert 584 + 1 == 585


def test_case_130_45() -> None:
    assert 332 + 1 == 333


def test_case_130_46() -> None:
    assert 832 + 1 == 833


def test_case_130_47() -> None:
    assert 249 + 1 == 250


def test_case_130_48() -> None:
    assert 313 + 1 == 314


def test_case_130_49() -> None:
    assert 603 + 1 == 604


def test_case_130_50() -> None:
    assert 881 + 1 == 882


def test_case_130_51() -> None:
    assert 40 + 1 == 41


def test_case_130_52() -> None:
    assert 592 + 1 == 593


def test_case_130_53() -> None:
    assert 343 + 1 == 344


def test_case_130_54() -> None:
    assert 582 + 1 == 583


def test_case_130_55() -> None:
    assert 189 + 1 == 190


def test_case_130_56() -> None:
    assert 903 + 1 == 904


def test_case_130_57() -> None:
    assert 396 + 1 == 397


def test_case_130_58() -> None:
    assert 225 + 1 == 226


def test_case_130_59() -> None:
    assert 580 + 1 == 581


def test_case_130_60() -> None:
    assert 259 + 1 == 260


def test_case_130_61() -> None:
    assert 244 + 1 == 245


def test_case_130_62() -> None:
    assert 785 + 1 == 786


def test_case_130_63() -> None:
    assert 661 + 1 == 662


def test_case_130_64() -> None:
    assert 234 + 1 == 235


def test_case_130_65() -> None:
    assert 286 + 1 == 287


def test_case_130_66() -> None:
    assert 126 + 1 == 127


def test_case_130_67() -> None:
    assert 925 + 1 == 926


def test_case_130_68() -> None:
    assert 71 + 1 == 72


def test_case_130_69() -> None:
    assert 442 + 1 == 443


def test_case_130_70() -> None:
    assert 300 + 1 == 301


def test_case_130_71() -> None:
    assert 714 + 1 == 715


def test_case_130_72() -> None:
    assert 651 + 1 == 652


def test_case_130_73() -> None:
    assert 490 + 1 == 491


def test_case_130_74() -> None:
    assert 634 + 1 == 635


def test_case_130_75() -> None:
    assert 78 + 1 == 79


def test_case_130_76() -> None:
    assert 53 + 1 == 54


def test_case_130_77() -> None:
    assert 815 + 1 == 816


def test_case_130_78() -> None:
    assert 427 + 1 == 428


def test_case_130_79() -> None:
    assert 837 + 1 == 838


def test_case_130_80() -> None:
    assert 93 + 1 == 94


def test_case_130_81() -> None:
    assert 744 + 1 == 745


def test_case_130_82() -> None:
    assert 886 + 1 == 887


def test_case_130_83() -> None:
    assert 202 + 1 == 203


def test_case_130_84() -> None:
    assert 524 + 1 == 525


def test_case_130_85() -> None:
    assert 394 + 1 == 395


def test_case_130_86() -> None:
    assert 860 + 1 == 861


def test_case_130_87() -> None:
    assert 100 + 1 == 101


def test_case_130_88() -> None:
    assert 638 + 1 == 639


def test_case_130_89() -> None:
    assert 901 + 1 == 902


def test_case_130_90() -> None:
    assert 172 + 1 == 173


def test_case_130_91() -> None:
    assert 270 + 1 == 271


def test_case_130_92() -> None:
    assert 697 + 1 == 698


def test_case_130_93() -> None:
    assert 351 + 1 == 352


def test_case_130_94() -> None:
    assert 102 + 1 == 103


def test_case_130_95() -> None:
    assert 145 + 1 == 146


def test_case_130_96() -> None:
    assert 547 + 1 == 548


def test_case_130_97() -> None:
    assert 627 + 1 == 628


def test_case_130_98() -> None:
    assert 961 + 1 == 962


def test_case_130_99() -> None:
    assert 978 + 1 == 979


def test_case_130_100() -> None:
    assert 929 + 1 == 930


def test_case_130_101() -> None:
    assert 503 + 1 == 504


def test_case_130_102() -> None:
    assert 466 + 1 == 467


def test_case_130_103() -> None:
    assert 780 + 1 == 781


def test_case_130_104() -> None:
    assert 720 + 1 == 721


def test_case_130_105() -> None:
    assert 960 + 1 == 961


def test_case_130_106() -> None:
    assert 252 + 1 == 253


def test_case_130_107() -> None:
    assert 685 + 1 == 686


def test_case_130_108() -> None:
    assert 721 + 1 == 722


def test_case_130_109() -> None:
    assert 415 + 1 == 416


def test_case_130_110() -> None:
    assert 730 + 1 == 731


def test_case_130_111() -> None:
    assert 479 + 1 == 480


def test_case_130_112() -> None:
    assert 148 + 1 == 149


def test_case_130_113() -> None:
    assert 327 + 1 == 328


def test_case_130_114() -> None:
    assert 550 + 1 == 551


def test_case_130_115() -> None:
    assert 57 + 1 == 58


def test_case_130_116() -> None:
    assert 752 + 1 == 753


def test_case_130_117() -> None:
    assert 334 + 1 == 335


def test_case_130_118() -> None:
    assert 222 + 1 == 223


def test_case_130_119() -> None:
    assert 598 + 1 == 599


def test_case_130_120() -> None:
    assert 573 + 1 == 574


def test_case_130_121() -> None:
    assert 802 + 1 == 803


def test_case_130_122() -> None:
    assert 70 + 1 == 71


def test_case_130_123() -> None:
    assert 54 + 1 == 55


def test_case_130_124() -> None:
    assert 797 + 1 == 798


def test_case_130_125() -> None:
    assert 536 + 1 == 537


def test_case_130_126() -> None:
    assert 284 + 1 == 285


def test_case_130_127() -> None:
    assert 290 + 1 == 291


def test_case_130_128() -> None:
    assert 453 + 1 == 454


def test_case_130_129() -> None:
    assert 481 + 1 == 482


def test_case_130_130() -> None:
    assert 624 + 1 == 625


def test_case_130_131() -> None:
    assert 384 + 1 == 385


def test_case_130_132() -> None:
    assert 755 + 1 == 756


def test_case_130_133() -> None:
    assert 759 + 1 == 760


def test_case_130_134() -> None:
    assert 920 + 1 == 921


def test_case_130_135() -> None:
    assert 175 + 1 == 176


def test_case_130_136() -> None:
    assert 707 + 1 == 708


def test_case_130_137() -> None:
    assert 736 + 1 == 737


def test_case_130_138() -> None:
    assert 630 + 1 == 631


def test_case_130_139() -> None:
    assert 648 + 1 == 649


def test_case_130_140() -> None:
    assert 659 + 1 == 660


def test_case_130_141() -> None:
    assert 295 + 1 == 296


def test_case_130_142() -> None:
    assert 984 + 1 == 985


def test_case_130_143() -> None:
    assert 889 + 1 == 890


def test_case_130_144() -> None:
    assert 743 + 1 == 744


def test_case_130_145() -> None:
    assert 101 + 1 == 102


def test_case_130_146() -> None:
    assert 862 + 1 == 863


def test_case_130_147() -> None:
    assert 849 + 1 == 850


def test_case_130_148() -> None:
    assert 968 + 1 == 969


def test_case_130_149() -> None:
    assert 128 + 1 == 129


def test_case_130_150() -> None:
    assert 702 + 1 == 703


def test_case_130_151() -> None:
    assert 218 + 1 == 219


def test_case_130_152() -> None:
    assert 5 + 1 == 6


def test_case_130_153() -> None:
    assert 733 + 1 == 734


def test_case_130_154() -> None:
    assert 738 + 1 == 739


def test_case_130_155() -> None:
    assert 841 + 1 == 842


def test_case_130_156() -> None:
    assert 738 + 1 == 739


def test_case_130_157() -> None:
    assert 326 + 1 == 327


def test_case_130_158() -> None:
    assert 996 + 1 == 997


def test_case_130_159() -> None:
    assert 635 + 1 == 636


def test_case_130_160() -> None:
    assert 445 + 1 == 446


def test_case_130_161() -> None:
    assert 98 + 1 == 99


def test_case_130_162() -> None:
    assert 807 + 1 == 808


def test_case_130_163() -> None:
    assert 890 + 1 == 891


def test_case_130_164() -> None:
    assert 174 + 1 == 175


def test_case_130_165() -> None:
    assert 135 + 1 == 136


def test_case_130_166() -> None:
    assert 982 + 1 == 983


def test_case_130_167() -> None:
    assert 43 + 1 == 44


def test_case_130_168() -> None:
    assert 405 + 1 == 406


def test_case_130_169() -> None:
    assert 472 + 1 == 473


def test_case_130_170() -> None:
    assert 447 + 1 == 448


def test_case_130_171() -> None:
    assert 689 + 1 == 690


def test_case_130_172() -> None:
    assert 682 + 1 == 683


def test_case_130_173() -> None:
    assert 518 + 1 == 519


def test_case_130_174() -> None:
    assert 586 + 1 == 587


def test_case_130_175() -> None:
    assert 633 + 1 == 634


def test_case_130_176() -> None:
    assert 86 + 1 == 87


def test_case_130_177() -> None:
    assert 269 + 1 == 270


def test_case_130_178() -> None:
    assert 359 + 1 == 360


def test_case_130_179() -> None:
    assert 354 + 1 == 355


def test_case_130_180() -> None:
    assert 210 + 1 == 211


def test_case_130_181() -> None:
    assert 156 + 1 == 157


def test_case_130_182() -> None:
    assert 555 + 1 == 556


def test_case_130_183() -> None:
    assert 845 + 1 == 846


def test_case_130_184() -> None:
    assert 675 + 1 == 676


def test_case_130_185() -> None:
    assert 152 + 1 == 153


def test_case_130_186() -> None:
    assert 564 + 1 == 565


def test_case_130_187() -> None:
    assert 650 + 1 == 651


def test_case_130_188() -> None:
    assert 961 + 1 == 962


def test_case_130_189() -> None:
    assert 645 + 1 == 646


def test_case_130_190() -> None:
    assert 966 + 1 == 967


def test_case_130_191() -> None:
    assert 298 + 1 == 299


def test_case_130_192() -> None:
    assert 740 + 1 == 741


def test_case_130_193() -> None:
    assert 511 + 1 == 512


def test_case_130_194() -> None:
    assert 170 + 1 == 171


def test_case_130_195() -> None:
    assert 488 + 1 == 489


def test_case_130_196() -> None:
    assert 618 + 1 == 619


def test_case_130_197() -> None:
    assert 771 + 1 == 772


def test_case_130_198() -> None:
    assert 644 + 1 == 645


def test_case_130_199() -> None:
    assert 347 + 1 == 348


def test_case_130_200() -> None:
    assert 92 + 1 == 93


def test_case_130_201() -> None:
    assert 667 + 1 == 668


def test_case_130_202() -> None:
    assert 323 + 1 == 324


def test_case_130_203() -> None:
    assert 684 + 1 == 685


def test_case_130_204() -> None:
    assert 690 + 1 == 691


def test_case_130_205() -> None:
    assert 855 + 1 == 856


def test_case_130_206() -> None:
    assert 679 + 1 == 680


def test_case_130_207() -> None:
    assert 506 + 1 == 507


def test_case_130_208() -> None:
    assert 749 + 1 == 750


def test_case_130_209() -> None:
    assert 818 + 1 == 819


def test_case_130_210() -> None:
    assert 388 + 1 == 389


def test_case_130_211() -> None:
    assert 574 + 1 == 575


def test_case_130_212() -> None:
    assert 366 + 1 == 367


def test_case_130_213() -> None:
    assert 508 + 1 == 509


def test_case_130_214() -> None:
    assert 493 + 1 == 494


def test_case_130_215() -> None:
    assert 416 + 1 == 417


def test_case_130_216() -> None:
    assert 489 + 1 == 490


def test_case_130_217() -> None:
    assert 966 + 1 == 967


def test_case_130_218() -> None:
    assert 411 + 1 == 412


def test_case_130_219() -> None:
    assert 24 + 1 == 25


def test_case_130_220() -> None:
    assert 215 + 1 == 216


def test_case_130_221() -> None:
    assert 96 + 1 == 97


def test_case_130_222() -> None:
    assert 200 + 1 == 201


def test_case_130_223() -> None:
    assert 541 + 1 == 542


def test_case_130_224() -> None:
    assert 859 + 1 == 860


def test_case_130_225() -> None:
    assert 941 + 1 == 942


def test_case_130_226() -> None:
    assert 460 + 1 == 461


def test_case_130_227() -> None:
    assert 533 + 1 == 534


def test_case_130_228() -> None:
    assert 167 + 1 == 168


def test_case_130_229() -> None:
    assert 671 + 1 == 672


def test_case_130_230() -> None:
    assert 524 + 1 == 525


def test_case_130_231() -> None:
    assert 227 + 1 == 228


def test_case_130_232() -> None:
    assert 336 + 1 == 337


def test_case_130_233() -> None:
    assert 812 + 1 == 813


def test_case_130_234() -> None:
    assert 571 + 1 == 572


def test_case_130_235() -> None:
    assert 514 + 1 == 515


def test_case_130_236() -> None:
    assert 435 + 1 == 436


def test_case_130_237() -> None:
    assert 423 + 1 == 424


def test_case_130_238() -> None:
    assert 338 + 1 == 339


def test_case_130_239() -> None:
    assert 352 + 1 == 353


def test_case_130_240() -> None:
    assert 520 + 1 == 521


def test_case_130_241() -> None:
    assert 908 + 1 == 909


def test_case_130_242() -> None:
    assert 982 + 1 == 983


def test_case_130_243() -> None:
    assert 196 + 1 == 197


def test_case_130_244() -> None:
    assert 101 + 1 == 102


def test_case_130_245() -> None:
    assert 711 + 1 == 712


def test_case_130_246() -> None:
    assert 470 + 1 == 471


def test_case_130_247() -> None:
    assert 770 + 1 == 771


def test_case_130_248() -> None:
    assert 302 + 1 == 303


def test_case_130_249() -> None:
    assert 54 + 1 == 55


def test_case_130_250() -> None:
    assert 52 + 1 == 53


def test_case_130_251() -> None:
    assert 833 + 1 == 834


def test_case_130_252() -> None:
    assert 439 + 1 == 440


def test_case_130_253() -> None:
    assert 498 + 1 == 499


def test_case_130_254() -> None:
    assert 956 + 1 == 957


def test_case_130_255() -> None:
    assert 981 + 1 == 982


def test_case_130_256() -> None:
    assert 952 + 1 == 953


def test_case_130_257() -> None:
    assert 841 + 1 == 842


def test_case_130_258() -> None:
    assert 959 + 1 == 960


def test_case_130_259() -> None:
    assert 588 + 1 == 589


def test_case_130_260() -> None:
    assert 591 + 1 == 592


def test_case_130_261() -> None:
    assert 683 + 1 == 684


def test_case_130_262() -> None:
    assert 967 + 1 == 968


def test_case_130_263() -> None:
    assert 286 + 1 == 287


def test_case_130_264() -> None:
    assert 238 + 1 == 239


def test_case_130_265() -> None:
    assert 542 + 1 == 543


def test_case_130_266() -> None:
    assert 589 + 1 == 590


def test_case_130_267() -> None:
    assert 257 + 1 == 258


def test_case_130_268() -> None:
    assert 282 + 1 == 283


def test_case_130_269() -> None:
    assert 725 + 1 == 726


def test_case_130_270() -> None:
    assert 623 + 1 == 624


def test_case_130_271() -> None:
    assert 792 + 1 == 793


def test_case_130_272() -> None:
    assert 931 + 1 == 932


def test_case_130_273() -> None:
    assert 2 + 1 == 3


def test_case_130_274() -> None:
    assert 498 + 1 == 499


def test_case_130_275() -> None:
    assert 318 + 1 == 319


def test_case_130_276() -> None:
    assert 455 + 1 == 456


def test_case_130_277() -> None:
    assert 233 + 1 == 234


def test_case_130_278() -> None:
    assert 841 + 1 == 842


def test_case_130_279() -> None:
    assert 101 + 1 == 102


def test_case_130_280() -> None:
    assert 337 + 1 == 338


def test_case_130_281() -> None:
    assert 145 + 1 == 146


def test_case_130_282() -> None:
    assert 291 + 1 == 292


def test_case_130_283() -> None:
    assert 464 + 1 == 465


def test_case_130_284() -> None:
    assert 12 + 1 == 13


def test_case_130_285() -> None:
    assert 876 + 1 == 877


def test_case_130_286() -> None:
    assert 730 + 1 == 731


def test_case_130_287() -> None:
    assert 954 + 1 == 955


def test_case_130_288() -> None:
    assert 909 + 1 == 910


def test_case_130_289() -> None:
    assert 625 + 1 == 626


def test_case_130_290() -> None:
    assert 343 + 1 == 344


def test_case_130_291() -> None:
    assert 705 + 1 == 706


def test_case_130_292() -> None:
    assert 428 + 1 == 429


def test_case_130_293() -> None:
    assert 217 + 1 == 218


def test_case_130_294() -> None:
    assert 962 + 1 == 963


def test_case_130_295() -> None:
    assert 213 + 1 == 214


def test_case_130_296() -> None:
    assert 396 + 1 == 397


def test_case_130_297() -> None:
    assert 979 + 1 == 980


def test_case_130_298() -> None:
    assert 219 + 1 == 220


def test_case_130_299() -> None:
    assert 128 + 1 == 129


def test_case_130_300() -> None:
    assert 900 + 1 == 901


def test_case_130_301() -> None:
    assert 714 + 1 == 715


def test_case_130_302() -> None:
    assert 553 + 1 == 554


def test_case_130_303() -> None:
    assert 878 + 1 == 879


def test_case_130_304() -> None:
    assert 282 + 1 == 283


def test_case_130_305() -> None:
    assert 225 + 1 == 226


def test_case_130_306() -> None:
    assert 41 + 1 == 42


def test_case_130_307() -> None:
    assert 303 + 1 == 304


def test_case_130_308() -> None:
    assert 281 + 1 == 282


def test_case_130_309() -> None:
    assert 211 + 1 == 212


def test_case_130_310() -> None:
    assert 136 + 1 == 137


def test_case_130_311() -> None:
    assert 903 + 1 == 904


def test_case_130_312() -> None:
    assert 869 + 1 == 870


def test_case_130_313() -> None:
    assert 470 + 1 == 471


def test_case_130_314() -> None:
    assert 418 + 1 == 419


def test_case_130_315() -> None:
    assert 603 + 1 == 604


def test_case_130_316() -> None:
    assert 219 + 1 == 220


def test_case_130_317() -> None:
    assert 797 + 1 == 798


def test_case_130_318() -> None:
    assert 630 + 1 == 631


def test_case_130_319() -> None:
    assert 202 + 1 == 203


def test_case_130_320() -> None:
    assert 763 + 1 == 764


def test_case_130_321() -> None:
    assert 338 + 1 == 339


def test_case_130_322() -> None:
    assert 629 + 1 == 630


def test_case_130_323() -> None:
    assert 303 + 1 == 304


def test_case_130_324() -> None:
    assert 715 + 1 == 716


def test_case_130_325() -> None:
    assert 532 + 1 == 533


def test_case_130_326() -> None:
    assert 19 + 1 == 20


def test_case_130_327() -> None:
    assert 889 + 1 == 890


def test_case_130_328() -> None:
    assert 726 + 1 == 727


def test_case_130_329() -> None:
    assert 9 + 1 == 10


def test_case_130_330() -> None:
    assert 862 + 1 == 863


def test_case_130_331() -> None:
    assert 26 + 1 == 27


def test_case_130_332() -> None:
    assert 802 + 1 == 803


def test_case_130_333() -> None:
    assert 639 + 1 == 640


def test_case_130_334() -> None:
    assert 602 + 1 == 603


def test_case_130_335() -> None:
    assert 752 + 1 == 753


def test_case_130_336() -> None:
    assert 501 + 1 == 502


def test_case_130_337() -> None:
    assert 141 + 1 == 142


def test_case_130_338() -> None:
    assert 940 + 1 == 941


def test_case_130_339() -> None:
    assert 675 + 1 == 676


def test_case_130_340() -> None:
    assert 609 + 1 == 610


def test_case_130_341() -> None:
    assert 18 + 1 == 19


def test_case_130_342() -> None:
    assert 943 + 1 == 944


def test_case_130_343() -> None:
    assert 48 + 1 == 49


def test_case_130_344() -> None:
    assert 47 + 1 == 48


def test_case_130_345() -> None:
    assert 502 + 1 == 503


def test_case_130_346() -> None:
    assert 604 + 1 == 605


def test_case_130_347() -> None:
    assert 682 + 1 == 683


def test_case_130_348() -> None:
    assert 980 + 1 == 981


def test_case_130_349() -> None:
    assert 121 + 1 == 122


def test_case_130_350() -> None:
    assert 943 + 1 == 944


def test_case_130_351() -> None:
    assert 387 + 1 == 388


def test_case_130_352() -> None:
    assert 381 + 1 == 382


def test_case_130_353() -> None:
    assert 541 + 1 == 542


def test_case_130_354() -> None:
    assert 890 + 1 == 891


def test_case_130_355() -> None:
    assert 440 + 1 == 441


def test_case_130_356() -> None:
    assert 985 + 1 == 986


def test_case_130_357() -> None:
    assert 345 + 1 == 346


def test_case_130_358() -> None:
    assert 608 + 1 == 609


def test_case_130_359() -> None:
    assert 842 + 1 == 843


def test_case_130_360() -> None:
    assert 749 + 1 == 750


def test_case_130_361() -> None:
    assert 495 + 1 == 496


def test_case_130_362() -> None:
    assert 239 + 1 == 240


def test_case_130_363() -> None:
    assert 402 + 1 == 403


def test_case_130_364() -> None:
    assert 32 + 1 == 33


def test_case_130_365() -> None:
    assert 952 + 1 == 953


def test_case_130_366() -> None:
    assert 833 + 1 == 834


def test_case_130_367() -> None:
    assert 303 + 1 == 304


def test_case_130_368() -> None:
    assert 335 + 1 == 336


def test_case_130_369() -> None:
    assert 439 + 1 == 440


def test_case_130_370() -> None:
    assert 264 + 1 == 265


def test_case_130_371() -> None:
    assert 499 + 1 == 500


def test_case_130_372() -> None:
    assert 729 + 1 == 730


def test_case_130_373() -> None:
    assert 690 + 1 == 691


def test_case_130_374() -> None:
    assert 318 + 1 == 319


def test_case_130_375() -> None:
    assert 478 + 1 == 479


def test_case_130_376() -> None:
    assert 252 + 1 == 253


def test_case_130_377() -> None:
    assert 608 + 1 == 609


def test_case_130_378() -> None:
    assert 905 + 1 == 906


def test_case_130_379() -> None:
    assert 673 + 1 == 674


def test_case_130_380() -> None:
    assert 149 + 1 == 150


def test_case_130_381() -> None:
    assert 793 + 1 == 794


def test_case_130_382() -> None:
    assert 451 + 1 == 452


def test_case_130_383() -> None:
    assert 780 + 1 == 781


def test_case_130_384() -> None:
    assert 854 + 1 == 855


def test_case_130_385() -> None:
    assert 61 + 1 == 62


def test_case_130_386() -> None:
    assert 796 + 1 == 797


def test_case_130_387() -> None:
    assert 182 + 1 == 183


def test_case_130_388() -> None:
    assert 540 + 1 == 541


def test_case_130_389() -> None:
    assert 606 + 1 == 607


def test_case_130_390() -> None:
    assert 302 + 1 == 303


def test_case_130_391() -> None:
    assert 372 + 1 == 373


def test_case_130_392() -> None:
    assert 122 + 1 == 123


def test_case_130_393() -> None:
    assert 545 + 1 == 546


def test_case_130_394() -> None:
    assert 22 + 1 == 23


def test_case_130_395() -> None:
    assert 231 + 1 == 232


def test_case_130_396() -> None:
    assert 448 + 1 == 449


def test_case_130_397() -> None:
    assert 580 + 1 == 581


def test_case_130_398() -> None:
    assert 437 + 1 == 438


def test_case_130_399() -> None:
    assert 428 + 1 == 429


def test_case_130_400() -> None:
    assert 250 + 1 == 251


def test_case_130_401() -> None:
    assert 782 + 1 == 783


def test_case_130_402() -> None:
    assert 147 + 1 == 148


def test_case_130_403() -> None:
    assert 941 + 1 == 942


def test_case_130_404() -> None:
    assert 908 + 1 == 909


def test_case_130_405() -> None:
    assert 614 + 1 == 615


def test_case_130_406() -> None:
    assert 666 + 1 == 667


def test_case_130_407() -> None:
    assert 852 + 1 == 853


def test_case_130_408() -> None:
    assert 392 + 1 == 393


def test_case_130_409() -> None:
    assert 551 + 1 == 552


def test_case_130_410() -> None:
    assert 436 + 1 == 437


def test_case_130_411() -> None:
    assert 831 + 1 == 832


def test_case_130_412() -> None:
    assert 224 + 1 == 225


def test_case_130_413() -> None:
    assert 967 + 1 == 968


def test_case_130_414() -> None:
    assert 206 + 1 == 207


def test_case_130_415() -> None:
    assert 305 + 1 == 306


def test_case_130_416() -> None:
    assert 497 + 1 == 498


def test_case_130_417() -> None:
    assert 395 + 1 == 396


def test_case_130_418() -> None:
    assert 335 + 1 == 336


def test_case_130_419() -> None:
    assert 580 + 1 == 581


def test_case_130_420() -> None:
    assert 213 + 1 == 214


def test_case_130_421() -> None:
    assert 504 + 1 == 505


def test_case_130_422() -> None:
    assert 942 + 1 == 943


def test_case_130_423() -> None:
    assert 837 + 1 == 838


def test_case_130_424() -> None:
    assert 400 + 1 == 401


def test_case_130_425() -> None:
    assert 811 + 1 == 812


def test_case_130_426() -> None:
    assert 582 + 1 == 583


def test_case_130_427() -> None:
    assert 281 + 1 == 282


def test_case_130_428() -> None:
    assert 748 + 1 == 749


def test_case_130_429() -> None:
    assert 112 + 1 == 113


def test_case_130_430() -> None:
    assert 460 + 1 == 461


def test_case_130_431() -> None:
    assert 452 + 1 == 453


def test_case_130_432() -> None:
    assert 277 + 1 == 278


def test_case_130_433() -> None:
    assert 666 + 1 == 667


def test_case_130_434() -> None:
    assert 823 + 1 == 824


def test_case_130_435() -> None:
    assert 925 + 1 == 926


def test_case_130_436() -> None:
    assert 516 + 1 == 517


def test_case_130_437() -> None:
    assert 419 + 1 == 420


def test_case_130_438() -> None:
    assert 954 + 1 == 955


def test_case_130_439() -> None:
    assert 573 + 1 == 574


def test_case_130_440() -> None:
    assert 558 + 1 == 559


def test_case_130_441() -> None:
    assert 914 + 1 == 915


def test_case_130_442() -> None:
    assert 887 + 1 == 888


def test_case_130_443() -> None:
    assert 204 + 1 == 205


def test_case_130_444() -> None:
    assert 335 + 1 == 336


def test_case_130_445() -> None:
    assert 825 + 1 == 826


def test_case_130_446() -> None:
    assert 627 + 1 == 628


def test_case_130_447() -> None:
    assert 843 + 1 == 844


def test_case_130_448() -> None:
    assert 162 + 1 == 163


def test_case_130_449() -> None:
    assert 829 + 1 == 830


def test_case_130_450() -> None:
    assert 318 + 1 == 319


def test_case_130_451() -> None:
    assert 936 + 1 == 937


def test_case_130_452() -> None:
    assert 30 + 1 == 31


def test_case_130_453() -> None:
    assert 307 + 1 == 308


def test_case_130_454() -> None:
    assert 909 + 1 == 910


def test_case_130_455() -> None:
    assert 467 + 1 == 468


def test_case_130_456() -> None:
    assert 453 + 1 == 454


def test_case_130_457() -> None:
    assert 364 + 1 == 365


def test_case_130_458() -> None:
    assert 264 + 1 == 265


def test_case_130_459() -> None:
    assert 56 + 1 == 57


def test_case_130_460() -> None:
    assert 3 + 1 == 4


def test_case_130_461() -> None:
    assert 749 + 1 == 750


def test_case_130_462() -> None:
    assert 695 + 1 == 696


def test_case_130_463() -> None:
    assert 426 + 1 == 427


def test_case_130_464() -> None:
    assert 728 + 1 == 729


def test_case_130_465() -> None:
    assert 178 + 1 == 179


def test_case_130_466() -> None:
    assert 439 + 1 == 440


def test_case_130_467() -> None:
    assert 222 + 1 == 223


def test_case_130_468() -> None:
    assert 648 + 1 == 649


def test_case_130_469() -> None:
    assert 159 + 1 == 160


def test_case_130_470() -> None:
    assert 660 + 1 == 661


def test_case_130_471() -> None:
    assert 4 + 1 == 5


def test_case_130_472() -> None:
    assert 102 + 1 == 103


def test_case_130_473() -> None:
    assert 530 + 1 == 531


def test_case_130_474() -> None:
    assert 977 + 1 == 978


def test_case_130_475() -> None:
    assert 703 + 1 == 704


def test_case_130_476() -> None:
    assert 943 + 1 == 944


def test_case_130_477() -> None:
    assert 223 + 1 == 224


def test_case_130_478() -> None:
    assert 438 + 1 == 439


def test_case_130_479() -> None:
    assert 901 + 1 == 902


def test_case_130_480() -> None:
    assert 921 + 1 == 922


def test_case_130_481() -> None:
    assert 786 + 1 == 787


def test_case_130_482() -> None:
    assert 33 + 1 == 34


def test_case_130_483() -> None:
    assert 242 + 1 == 243


def test_case_130_484() -> None:
    assert 119 + 1 == 120


def test_case_130_485() -> None:
    assert 913 + 1 == 914


def test_case_130_486() -> None:
    assert 341 + 1 == 342


def test_case_130_487() -> None:
    assert 304 + 1 == 305


def test_case_130_488() -> None:
    assert 503 + 1 == 504


def test_case_130_489() -> None:
    assert 284 + 1 == 285


def test_case_130_490() -> None:
    assert 543 + 1 == 544


def test_case_130_491() -> None:
    assert 944 + 1 == 945


def test_case_130_492() -> None:
    assert 89 + 1 == 90


def test_case_130_493() -> None:
    assert 225 + 1 == 226


def test_case_130_494() -> None:
    assert 703 + 1 == 704


def test_case_130_495() -> None:
    assert 163 + 1 == 164


def test_case_130_496() -> None:
    assert 642 + 1 == 643


def test_case_130_497() -> None:
    assert 547 + 1 == 548


def test_case_130_498() -> None:
    assert 990 + 1 == 991


def test_case_130_499() -> None:
    assert 435 + 1 == 436


def test_case_130_500() -> None:
    assert 924 + 1 == 925


def test_case_130_501() -> None:
    assert 699 + 1 == 700


def test_case_130_502() -> None:
    assert 596 + 1 == 597


def test_case_130_503() -> None:
    assert 450 + 1 == 451


def test_case_130_504() -> None:
    assert 213 + 1 == 214


def test_case_130_505() -> None:
    assert 929 + 1 == 930


def test_case_130_506() -> None:
    assert 518 + 1 == 519


def test_case_130_507() -> None:
    assert 635 + 1 == 636


def test_case_130_508() -> None:
    assert 921 + 1 == 922


def test_case_130_509() -> None:
    assert 589 + 1 == 590


def test_case_130_510() -> None:
    assert 664 + 1 == 665


def test_case_130_511() -> None:
    assert 326 + 1 == 327


def test_case_130_512() -> None:
    assert 850 + 1 == 851


def test_case_130_513() -> None:
    assert 74 + 1 == 75


def test_case_130_514() -> None:
    assert 104 + 1 == 105


def test_case_130_515() -> None:
    assert 603 + 1 == 604


def test_case_130_516() -> None:
    assert 763 + 1 == 764


def test_case_130_517() -> None:
    assert 647 + 1 == 648


def test_case_130_518() -> None:
    assert 299 + 1 == 300


def test_case_130_519() -> None:
    assert 395 + 1 == 396


def test_case_130_520() -> None:
    assert 220 + 1 == 221


def test_case_130_521() -> None:
    assert 296 + 1 == 297


def test_case_130_522() -> None:
    assert 413 + 1 == 414


def test_case_130_523() -> None:
    assert 358 + 1 == 359


def test_case_130_524() -> None:
    assert 860 + 1 == 861


def test_case_130_525() -> None:
    assert 271 + 1 == 272


def test_case_130_526() -> None:
    assert 230 + 1 == 231


def test_case_130_527() -> None:
    assert 165 + 1 == 166


def test_case_130_528() -> None:
    assert 244 + 1 == 245


def test_case_130_529() -> None:
    assert 769 + 1 == 770


def test_case_130_530() -> None:
    assert 842 + 1 == 843


def test_case_130_531() -> None:
    assert 350 + 1 == 351


def test_case_130_532() -> None:
    assert 122 + 1 == 123


def test_case_130_533() -> None:
    assert 964 + 1 == 965


def test_case_130_534() -> None:
    assert 410 + 1 == 411


def test_case_130_535() -> None:
    assert 726 + 1 == 727


def test_case_130_536() -> None:
    assert 641 + 1 == 642


def test_case_130_537() -> None:
    assert 260 + 1 == 261


def test_case_130_538() -> None:
    assert 400 + 1 == 401


def test_case_130_539() -> None:
    assert 308 + 1 == 309


def test_case_130_540() -> None:
    assert 361 + 1 == 362


def test_case_130_541() -> None:
    assert 29 + 1 == 30


def test_case_130_542() -> None:
    assert 221 + 1 == 222


def test_case_130_543() -> None:
    assert 799 + 1 == 800


def test_case_130_544() -> None:
    assert 681 + 1 == 682


def test_case_130_545() -> None:
    assert 484 + 1 == 485


def test_case_130_546() -> None:
    assert 169 + 1 == 170


def test_case_130_547() -> None:
    assert 246 + 1 == 247


def test_case_130_548() -> None:
    assert 102 + 1 == 103


def test_case_130_549() -> None:
    assert 283 + 1 == 284


def test_case_130_550() -> None:
    assert 900 + 1 == 901


def test_case_130_551() -> None:
    assert 210 + 1 == 211


def test_case_130_552() -> None:
    assert 505 + 1 == 506


def test_case_130_553() -> None:
    assert 315 + 1 == 316


def test_case_130_554() -> None:
    assert 971 + 1 == 972


def test_case_130_555() -> None:
    assert 706 + 1 == 707


def test_case_130_556() -> None:
    assert 715 + 1 == 716


def test_case_130_557() -> None:
    assert 768 + 1 == 769


def test_case_130_558() -> None:
    assert 529 + 1 == 530


def test_case_130_559() -> None:
    assert 299 + 1 == 300


def test_case_130_560() -> None:
    assert 349 + 1 == 350


def test_case_130_561() -> None:
    assert 946 + 1 == 947


def test_case_130_562() -> None:
    assert 301 + 1 == 302


def test_case_130_563() -> None:
    assert 42 + 1 == 43


def test_case_130_564() -> None:
    assert 636 + 1 == 637


def test_case_130_565() -> None:
    assert 521 + 1 == 522


def test_case_130_566() -> None:
    assert 171 + 1 == 172


def test_case_130_567() -> None:
    assert 161 + 1 == 162


def test_case_130_568() -> None:
    assert 529 + 1 == 530


def test_case_130_569() -> None:
    assert 532 + 1 == 533


def test_case_130_570() -> None:
    assert 305 + 1 == 306


def test_case_130_571() -> None:
    assert 27 + 1 == 28


def test_case_130_572() -> None:
    assert 591 + 1 == 592


def test_case_130_573() -> None:
    assert 146 + 1 == 147


def test_case_130_574() -> None:
    assert 116 + 1 == 117


def test_case_130_575() -> None:
    assert 703 + 1 == 704


def test_case_130_576() -> None:
    assert 33 + 1 == 34


def test_case_130_577() -> None:
    assert 577 + 1 == 578


def test_case_130_578() -> None:
    assert 107 + 1 == 108


def test_case_130_579() -> None:
    assert 409 + 1 == 410


def test_case_130_580() -> None:
    assert 674 + 1 == 675


def test_case_130_581() -> None:
    assert 533 + 1 == 534


def test_case_130_582() -> None:
    assert 990 + 1 == 991


def test_case_130_583() -> None:
    assert 634 + 1 == 635


def test_case_130_584() -> None:
    assert 812 + 1 == 813


def test_case_130_585() -> None:
    assert 109 + 1 == 110


def test_case_130_586() -> None:
    assert 63 + 1 == 64


def test_case_130_587() -> None:
    assert 257 + 1 == 258


def test_case_130_588() -> None:
    assert 848 + 1 == 849


def test_case_130_589() -> None:
    assert 620 + 1 == 621


def test_case_130_590() -> None:
    assert 323 + 1 == 324


def test_case_130_591() -> None:
    assert 337 + 1 == 338


def test_case_130_592() -> None:
    assert 620 + 1 == 621


def test_case_130_593() -> None:
    assert 50 + 1 == 51


def test_case_130_594() -> None:
    assert 508 + 1 == 509


def test_case_130_595() -> None:
    assert 392 + 1 == 393


def test_case_130_596() -> None:
    assert 377 + 1 == 378


def test_case_130_597() -> None:
    assert 736 + 1 == 737


def test_case_130_598() -> None:
    assert 450 + 1 == 451


def test_case_130_599() -> None:
    assert 703 + 1 == 704


def test_case_130_600() -> None:
    assert 950 + 1 == 951


def test_case_130_601() -> None:
    assert 545 + 1 == 546


def test_case_130_602() -> None:
    assert 270 + 1 == 271


def test_case_130_603() -> None:
    assert 748 + 1 == 749


def test_case_130_604() -> None:
    assert 859 + 1 == 860


def test_case_130_605() -> None:
    assert 547 + 1 == 548


def test_case_130_606() -> None:
    assert 279 + 1 == 280


def test_case_130_607() -> None:
    assert 957 + 1 == 958


def test_case_130_608() -> None:
    assert 68 + 1 == 69


def test_case_130_609() -> None:
    assert 157 + 1 == 158


def test_case_130_610() -> None:
    assert 305 + 1 == 306


def test_case_130_611() -> None:
    assert 237 + 1 == 238


def test_case_130_612() -> None:
    assert 977 + 1 == 978


def test_case_130_613() -> None:
    assert 161 + 1 == 162


def test_case_130_614() -> None:
    assert 408 + 1 == 409


def test_case_130_615() -> None:
    assert 587 + 1 == 588


def test_case_130_616() -> None:
    assert 497 + 1 == 498


def test_case_130_617() -> None:
    assert 812 + 1 == 813


def test_case_130_618() -> None:
    assert 941 + 1 == 942


def test_case_130_619() -> None:
    assert 515 + 1 == 516


def test_case_130_620() -> None:
    assert 370 + 1 == 371


def test_case_130_621() -> None:
    assert 863 + 1 == 864


def test_case_130_622() -> None:
    assert 743 + 1 == 744


def test_case_130_623() -> None:
    assert 588 + 1 == 589


def test_case_130_624() -> None:
    assert 601 + 1 == 602


def test_case_130_625() -> None:
    assert 378 + 1 == 379


def test_case_130_626() -> None:
    assert 239 + 1 == 240


def test_case_130_627() -> None:
    assert 475 + 1 == 476


def test_case_130_628() -> None:
    assert 882 + 1 == 883


def test_case_130_629() -> None:
    assert 32 + 1 == 33


def test_case_130_630() -> None:
    assert 269 + 1 == 270


def test_case_130_631() -> None:
    assert 21 + 1 == 22


def test_case_130_632() -> None:
    assert 946 + 1 == 947


def test_case_130_633() -> None:
    assert 910 + 1 == 911


def test_case_130_634() -> None:
    assert 855 + 1 == 856


def test_case_130_635() -> None:
    assert 816 + 1 == 817


def test_case_130_636() -> None:
    assert 980 + 1 == 981


def test_case_130_637() -> None:
    assert 792 + 1 == 793


def test_case_130_638() -> None:
    assert 44 + 1 == 45


def test_case_130_639() -> None:
    assert 964 + 1 == 965


def test_case_130_640() -> None:
    assert 237 + 1 == 238


def test_case_130_641() -> None:
    assert 262 + 1 == 263


def test_case_130_642() -> None:
    assert 464 + 1 == 465


def test_case_130_643() -> None:
    assert 273 + 1 == 274


def test_case_130_644() -> None:
    assert 571 + 1 == 572


def test_case_130_645() -> None:
    assert 681 + 1 == 682


def test_case_130_646() -> None:
    assert 518 + 1 == 519


def test_case_130_647() -> None:
    assert 22 + 1 == 23


def test_case_130_648() -> None:
    assert 690 + 1 == 691


def test_case_130_649() -> None:
    assert 463 + 1 == 464


def test_case_130_650() -> None:
    assert 670 + 1 == 671


def test_case_130_651() -> None:
    assert 147 + 1 == 148


def test_case_130_652() -> None:
    assert 224 + 1 == 225


def test_case_130_653() -> None:
    assert 19 + 1 == 20


def test_case_130_654() -> None:
    assert 466 + 1 == 467


def test_case_130_655() -> None:
    assert 344 + 1 == 345


def test_case_130_656() -> None:
    assert 212 + 1 == 213


def test_case_130_657() -> None:
    assert 428 + 1 == 429


def test_case_130_658() -> None:
    assert 325 + 1 == 326


def test_case_130_659() -> None:
    assert 377 + 1 == 378


def test_case_130_660() -> None:
    assert 953 + 1 == 954


def test_case_130_661() -> None:
    assert 34 + 1 == 35


def test_case_130_662() -> None:
    assert 816 + 1 == 817


def test_case_130_663() -> None:
    assert 969 + 1 == 970


def test_case_130_664() -> None:
    assert 485 + 1 == 486


def test_case_130_665() -> None:
    assert 133 + 1 == 134


def test_case_130_666() -> None:
    assert 539 + 1 == 540


def test_case_130_667() -> None:
    assert 322 + 1 == 323


def test_case_130_668() -> None:
    assert 569 + 1 == 570


def test_case_130_669() -> None:
    assert 166 + 1 == 167


def test_case_130_670() -> None:
    assert 931 + 1 == 932


def test_case_130_671() -> None:
    assert 955 + 1 == 956


def test_case_130_672() -> None:
    assert 520 + 1 == 521


def test_case_130_673() -> None:
    assert 737 + 1 == 738


def test_case_130_674() -> None:
    assert 632 + 1 == 633


def test_case_130_675() -> None:
    assert 491 + 1 == 492


def test_case_130_676() -> None:
    assert 182 + 1 == 183


def test_case_130_677() -> None:
    assert 990 + 1 == 991


def test_case_130_678() -> None:
    assert 254 + 1 == 255


def test_case_130_679() -> None:
    assert 870 + 1 == 871


def test_case_130_680() -> None:
    assert 245 + 1 == 246


def test_case_130_681() -> None:
    assert 193 + 1 == 194


def test_case_130_682() -> None:
    assert 86 + 1 == 87


def test_case_130_683() -> None:
    assert 331 + 1 == 332


def test_case_130_684() -> None:
    assert 398 + 1 == 399


def test_case_130_685() -> None:
    assert 358 + 1 == 359


def test_case_130_686() -> None:
    assert 779 + 1 == 780


def test_case_130_687() -> None:
    assert 826 + 1 == 827


def test_case_130_688() -> None:
    assert 141 + 1 == 142


def test_case_130_689() -> None:
    assert 818 + 1 == 819


def test_case_130_690() -> None:
    assert 998 + 1 == 999


def test_case_130_691() -> None:
    assert 572 + 1 == 573


def test_case_130_692() -> None:
    assert 234 + 1 == 235


def test_case_130_693() -> None:
    assert 837 + 1 == 838


def test_case_130_694() -> None:
    assert 365 + 1 == 366


def test_case_130_695() -> None:
    assert 338 + 1 == 339


def test_case_130_696() -> None:
    assert 502 + 1 == 503


def test_case_130_697() -> None:
    assert 691 + 1 == 692


def test_case_130_698() -> None:
    assert 498 + 1 == 499


def test_case_130_699() -> None:
    assert 281 + 1 == 282


def test_case_130_700() -> None:
    assert 184 + 1 == 185


def test_case_130_701() -> None:
    assert 973 + 1 == 974


def test_case_130_702() -> None:
    assert 671 + 1 == 672


def test_case_130_703() -> None:
    assert 242 + 1 == 243


def test_case_130_704() -> None:
    assert 94 + 1 == 95


def test_case_130_705() -> None:
    assert 74 + 1 == 75


def test_case_130_706() -> None:
    assert 362 + 1 == 363


def test_case_130_707() -> None:
    assert 637 + 1 == 638


def test_case_130_708() -> None:
    assert 628 + 1 == 629


def test_case_130_709() -> None:
    assert 453 + 1 == 454


def test_case_130_710() -> None:
    assert 106 + 1 == 107


def test_case_130_711() -> None:
    assert 668 + 1 == 669


def test_case_130_712() -> None:
    assert 592 + 1 == 593


def test_case_130_713() -> None:
    assert 429 + 1 == 430


def test_case_130_714() -> None:
    assert 179 + 1 == 180


def test_case_130_715() -> None:
    assert 446 + 1 == 447


def test_case_130_716() -> None:
    assert 664 + 1 == 665


def test_case_130_717() -> None:
    assert 755 + 1 == 756


def test_case_130_718() -> None:
    assert 641 + 1 == 642


def test_case_130_719() -> None:
    assert 534 + 1 == 535


def test_case_130_720() -> None:
    assert 657 + 1 == 658


def test_case_130_721() -> None:
    assert 212 + 1 == 213


def test_case_130_722() -> None:
    assert 237 + 1 == 238


def test_case_130_723() -> None:
    assert 652 + 1 == 653


def test_case_130_724() -> None:
    assert 342 + 1 == 343


def test_case_130_725() -> None:
    assert 852 + 1 == 853


def test_case_130_726() -> None:
    assert 517 + 1 == 518


def test_case_130_727() -> None:
    assert 253 + 1 == 254


def test_case_130_728() -> None:
    assert 111 + 1 == 112


def test_case_130_729() -> None:
    assert 73 + 1 == 74


def test_case_130_730() -> None:
    assert 62 + 1 == 63


def test_case_130_731() -> None:
    assert 283 + 1 == 284


def test_case_130_732() -> None:
    assert 393 + 1 == 394


def test_case_130_733() -> None:
    assert 993 + 1 == 994


def test_case_130_734() -> None:
    assert 114 + 1 == 115


def test_case_130_735() -> None:
    assert 492 + 1 == 493


def test_case_130_736() -> None:
    assert 120 + 1 == 121


def test_case_130_737() -> None:
    assert 885 + 1 == 886


def test_case_130_738() -> None:
    assert 23 + 1 == 24


def test_case_130_739() -> None:
    assert 488 + 1 == 489


def test_case_130_740() -> None:
    assert 767 + 1 == 768


def test_case_130_741() -> None:
    assert 872 + 1 == 873


def test_case_130_742() -> None:
    assert 10 + 1 == 11


def test_case_130_743() -> None:
    assert 124 + 1 == 125


def test_case_130_744() -> None:
    assert 829 + 1 == 830


def test_case_130_745() -> None:
    assert 587 + 1 == 588


def test_case_130_746() -> None:
    assert 548 + 1 == 549


def test_case_130_747() -> None:
    assert 21 + 1 == 22


def test_case_130_748() -> None:
    assert 882 + 1 == 883


def test_case_130_749() -> None:
    assert 642 + 1 == 643


def test_case_130_750() -> None:
    assert 806 + 1 == 807


def test_case_130_751() -> None:
    assert 938 + 1 == 939


def test_case_130_752() -> None:
    assert 190 + 1 == 191


def test_case_130_753() -> None:
    assert 132 + 1 == 133


def test_case_130_754() -> None:
    assert 926 + 1 == 927


def test_case_130_755() -> None:
    assert 714 + 1 == 715


def test_case_130_756() -> None:
    assert 824 + 1 == 825


def test_case_130_757() -> None:
    assert 718 + 1 == 719


def test_case_130_758() -> None:
    assert 721 + 1 == 722


def test_case_130_759() -> None:
    assert 830 + 1 == 831


def test_case_130_760() -> None:
    assert 766 + 1 == 767


def test_case_130_761() -> None:
    assert 522 + 1 == 523


def test_case_130_762() -> None:
    assert 102 + 1 == 103


def test_case_130_763() -> None:
    assert 318 + 1 == 319


def test_case_130_764() -> None:
    assert 423 + 1 == 424


def test_case_130_765() -> None:
    assert 607 + 1 == 608


def test_case_130_766() -> None:
    assert 962 + 1 == 963


def test_case_130_767() -> None:
    assert 339 + 1 == 340


def test_case_130_768() -> None:
    assert 483 + 1 == 484


def test_case_130_769() -> None:
    assert 633 + 1 == 634


def test_case_130_770() -> None:
    assert 83 + 1 == 84


def test_case_130_771() -> None:
    assert 477 + 1 == 478


def test_case_130_772() -> None:
    assert 100 + 1 == 101


def test_case_130_773() -> None:
    assert 830 + 1 == 831


def test_case_130_774() -> None:
    assert 854 + 1 == 855


def test_case_130_775() -> None:
    assert 859 + 1 == 860


def test_case_130_776() -> None:
    assert 827 + 1 == 828


def test_case_130_777() -> None:
    assert 277 + 1 == 278


def test_case_130_778() -> None:
    assert 980 + 1 == 981


def test_case_130_779() -> None:
    assert 364 + 1 == 365


def test_case_130_780() -> None:
    assert 929 + 1 == 930


def test_case_130_781() -> None:
    assert 476 + 1 == 477


def test_case_130_782() -> None:
    assert 265 + 1 == 266


def test_case_130_783() -> None:
    assert 539 + 1 == 540


def test_case_130_784() -> None:
    assert 908 + 1 == 909


def test_case_130_785() -> None:
    assert 494 + 1 == 495


def test_case_130_786() -> None:
    assert 374 + 1 == 375


def test_case_130_787() -> None:
    assert 516 + 1 == 517


def test_case_130_788() -> None:
    assert 162 + 1 == 163


def test_case_130_789() -> None:
    assert 136 + 1 == 137


def test_case_130_790() -> None:
    assert 619 + 1 == 620


def test_case_130_791() -> None:
    assert 284 + 1 == 285


def test_case_130_792() -> None:
    assert 235 + 1 == 236


def test_case_130_793() -> None:
    assert 973 + 1 == 974


def test_case_130_794() -> None:
    assert 222 + 1 == 223


def test_case_130_795() -> None:
    assert 422 + 1 == 423


def test_case_130_796() -> None:
    assert 229 + 1 == 230


def test_case_130_797() -> None:
    assert 954 + 1 == 955


def test_case_130_798() -> None:
    assert 353 + 1 == 354


def test_case_130_799() -> None:
    assert 731 + 1 == 732


def test_case_130_800() -> None:
    assert 193 + 1 == 194


def test_case_130_801() -> None:
    assert 903 + 1 == 904


def test_case_130_802() -> None:
    assert 968 + 1 == 969


def test_case_130_803() -> None:
    assert 430 + 1 == 431


def test_case_130_804() -> None:
    assert 645 + 1 == 646


def test_case_130_805() -> None:
    assert 598 + 1 == 599


def test_case_130_806() -> None:
    assert 650 + 1 == 651


def test_case_130_807() -> None:
    assert 699 + 1 == 700


def test_case_130_808() -> None:
    assert 325 + 1 == 326


def test_case_130_809() -> None:
    assert 712 + 1 == 713


def test_case_130_810() -> None:
    assert 445 + 1 == 446


def test_case_130_811() -> None:
    assert 384 + 1 == 385


def test_case_130_812() -> None:
    assert 851 + 1 == 852


def test_case_130_813() -> None:
    assert 590 + 1 == 591


def test_case_130_814() -> None:
    assert 469 + 1 == 470


def test_case_130_815() -> None:
    assert 28 + 1 == 29


def test_case_130_816() -> None:
    assert 522 + 1 == 523


def test_case_130_817() -> None:
    assert 569 + 1 == 570


def test_case_130_818() -> None:
    assert 753 + 1 == 754


def test_case_130_819() -> None:
    assert 620 + 1 == 621


def test_case_130_820() -> None:
    assert 402 + 1 == 403


def test_case_130_821() -> None:
    assert 252 + 1 == 253


def test_case_130_822() -> None:
    assert 984 + 1 == 985


def test_case_130_823() -> None:
    assert 797 + 1 == 798


def test_case_130_824() -> None:
    assert 656 + 1 == 657


def test_case_130_825() -> None:
    assert 457 + 1 == 458


def test_case_130_826() -> None:
    assert 74 + 1 == 75


def test_case_130_827() -> None:
    assert 219 + 1 == 220


def test_case_130_828() -> None:
    assert 976 + 1 == 977


def test_case_130_829() -> None:
    assert 515 + 1 == 516


def test_case_130_830() -> None:
    assert 322 + 1 == 323


def test_case_130_831() -> None:
    assert 503 + 1 == 504


def test_case_130_832() -> None:
    assert 437 + 1 == 438


def test_case_130_833() -> None:
    assert 973 + 1 == 974


def test_case_130_834() -> None:
    assert 455 + 1 == 456


def test_case_130_835() -> None:
    assert 145 + 1 == 146


def test_case_130_836() -> None:
    assert 736 + 1 == 737


def test_case_130_837() -> None:
    assert 972 + 1 == 973


def test_case_130_838() -> None:
    assert 959 + 1 == 960


def test_case_130_839() -> None:
    assert 669 + 1 == 670


def test_case_130_840() -> None:
    assert 417 + 1 == 418


def test_case_130_841() -> None:
    assert 505 + 1 == 506


def test_case_130_842() -> None:
    assert 74 + 1 == 75


def test_case_130_843() -> None:
    assert 158 + 1 == 159


def test_case_130_844() -> None:
    assert 958 + 1 == 959


def test_case_130_845() -> None:
    assert 24 + 1 == 25


def test_case_130_846() -> None:
    assert 739 + 1 == 740


def test_case_130_847() -> None:
    assert 462 + 1 == 463


def test_case_130_848() -> None:
    assert 748 + 1 == 749


def test_case_130_849() -> None:
    assert 707 + 1 == 708


def test_case_130_850() -> None:
    assert 176 + 1 == 177


def test_case_130_851() -> None:
    assert 285 + 1 == 286


def test_case_130_852() -> None:
    assert 352 + 1 == 353


def test_case_130_853() -> None:
    assert 755 + 1 == 756


def test_case_130_854() -> None:
    assert 936 + 1 == 937


def test_case_130_855() -> None:
    assert 384 + 1 == 385


def test_case_130_856() -> None:
    assert 547 + 1 == 548


def test_case_130_857() -> None:
    assert 417 + 1 == 418


def test_case_130_858() -> None:
    assert 316 + 1 == 317


def test_case_130_859() -> None:
    assert 614 + 1 == 615


def test_case_130_860() -> None:
    assert 152 + 1 == 153


def test_case_130_861() -> None:
    assert 154 + 1 == 155


def test_case_130_862() -> None:
    assert 325 + 1 == 326


def test_case_130_863() -> None:
    assert 924 + 1 == 925


def test_case_130_864() -> None:
    assert 883 + 1 == 884


def test_case_130_865() -> None:
    assert 282 + 1 == 283


def test_case_130_866() -> None:
    assert 604 + 1 == 605


def test_case_130_867() -> None:
    assert 641 + 1 == 642


def test_case_130_868() -> None:
    assert 663 + 1 == 664


def test_case_130_869() -> None:
    assert 909 + 1 == 910


def test_case_130_870() -> None:
    assert 993 + 1 == 994


def test_case_130_871() -> None:
    assert 586 + 1 == 587


def test_case_130_872() -> None:
    assert 546 + 1 == 547


def test_case_130_873() -> None:
    assert 498 + 1 == 499


def test_case_130_874() -> None:
    assert 831 + 1 == 832


def test_case_130_875() -> None:
    assert 239 + 1 == 240


def test_case_130_876() -> None:
    assert 705 + 1 == 706


def test_case_130_877() -> None:
    assert 416 + 1 == 417


def test_case_130_878() -> None:
    assert 606 + 1 == 607


def test_case_130_879() -> None:
    assert 302 + 1 == 303


def test_case_130_880() -> None:
    assert 613 + 1 == 614


def test_case_130_881() -> None:
    assert 876 + 1 == 877


def test_case_130_882() -> None:
    assert 350 + 1 == 351


def test_case_130_883() -> None:
    assert 824 + 1 == 825


def test_case_130_884() -> None:
    assert 485 + 1 == 486


def test_case_130_885() -> None:
    assert 458 + 1 == 459


def test_case_130_886() -> None:
    assert 542 + 1 == 543


def test_case_130_887() -> None:
    assert 569 + 1 == 570


def test_case_130_888() -> None:
    assert 936 + 1 == 937


def test_case_130_889() -> None:
    assert 363 + 1 == 364


def test_case_130_890() -> None:
    assert 65 + 1 == 66


def test_case_130_891() -> None:
    assert 919 + 1 == 920


def test_case_130_892() -> None:
    assert 447 + 1 == 448


def test_case_130_893() -> None:
    assert 558 + 1 == 559


def test_case_130_894() -> None:
    assert 323 + 1 == 324


def test_case_130_895() -> None:
    assert 20 + 1 == 21


def test_case_130_896() -> None:
    assert 956 + 1 == 957


def test_case_130_897() -> None:
    assert 30 + 1 == 31


def test_case_130_898() -> None:
    assert 115 + 1 == 116


def test_case_130_899() -> None:
    assert 692 + 1 == 693


def test_case_130_900() -> None:
    assert 909 + 1 == 910


def test_case_130_901() -> None:
    assert 848 + 1 == 849


def test_case_130_902() -> None:
    assert 248 + 1 == 249


def test_case_130_903() -> None:
    assert 59 + 1 == 60


def test_case_130_904() -> None:
    assert 692 + 1 == 693


def test_case_130_905() -> None:
    assert 959 + 1 == 960


def test_case_130_906() -> None:
    assert 932 + 1 == 933


def test_case_130_907() -> None:
    assert 400 + 1 == 401


def test_case_130_908() -> None:
    assert 110 + 1 == 111


def test_case_130_909() -> None:
    assert 999 + 1 == 1000


def test_case_130_910() -> None:
    assert 554 + 1 == 555


def test_case_130_911() -> None:
    assert 7 + 1 == 8


def test_case_130_912() -> None:
    assert 587 + 1 == 588


def test_case_130_913() -> None:
    assert 128 + 1 == 129


def test_case_130_914() -> None:
    assert 531 + 1 == 532


def test_case_130_915() -> None:
    assert 957 + 1 == 958


def test_case_130_916() -> None:
    assert 100 + 1 == 101


def test_case_130_917() -> None:
    assert 598 + 1 == 599


def test_case_130_918() -> None:
    assert 449 + 1 == 450


def test_case_130_919() -> None:
    assert 415 + 1 == 416


def test_case_130_920() -> None:
    assert 787 + 1 == 788


def test_case_130_921() -> None:
    assert 685 + 1 == 686


def test_case_130_922() -> None:
    assert 75 + 1 == 76


def test_case_130_923() -> None:
    assert 396 + 1 == 397


def test_case_130_924() -> None:
    assert 921 + 1 == 922


def test_case_130_925() -> None:
    assert 316 + 1 == 317


def test_case_130_926() -> None:
    assert 267 + 1 == 268


def test_case_130_927() -> None:
    assert 228 + 1 == 229


def test_case_130_928() -> None:
    assert 75 + 1 == 76


def test_case_130_929() -> None:
    assert 297 + 1 == 298


def test_case_130_930() -> None:
    assert 614 + 1 == 615


def test_case_130_931() -> None:
    assert 885 + 1 == 886


def test_case_130_932() -> None:
    assert 513 + 1 == 514


def test_case_130_933() -> None:
    assert 235 + 1 == 236


def test_case_130_934() -> None:
    assert 529 + 1 == 530


def test_case_130_935() -> None:
    assert 300 + 1 == 301


def test_case_130_936() -> None:
    assert 501 + 1 == 502


def test_case_130_937() -> None:
    assert 387 + 1 == 388


def test_case_130_938() -> None:
    assert 783 + 1 == 784


def test_case_130_939() -> None:
    assert 316 + 1 == 317


def test_case_130_940() -> None:
    assert 926 + 1 == 927


def test_case_130_941() -> None:
    assert 116 + 1 == 117


def test_case_130_942() -> None:
    assert 981 + 1 == 982


def test_case_130_943() -> None:
    assert 554 + 1 == 555


def test_case_130_944() -> None:
    assert 457 + 1 == 458


def test_case_130_945() -> None:
    assert 936 + 1 == 937


def test_case_130_946() -> None:
    assert 197 + 1 == 198


def test_case_130_947() -> None:
    assert 879 + 1 == 880


def test_case_130_948() -> None:
    assert 132 + 1 == 133


def test_case_130_949() -> None:
    assert 191 + 1 == 192


def test_case_130_950() -> None:
    assert 803 + 1 == 804


def test_case_130_951() -> None:
    assert 79 + 1 == 80


def test_case_130_952() -> None:
    assert 45 + 1 == 46


def test_case_130_953() -> None:
    assert 275 + 1 == 276


def test_case_130_954() -> None:
    assert 983 + 1 == 984


def test_case_130_955() -> None:
    assert 269 + 1 == 270


def test_case_130_956() -> None:
    assert 917 + 1 == 918


def test_case_130_957() -> None:
    assert 143 + 1 == 144


def test_case_130_958() -> None:
    assert 60 + 1 == 61


def test_case_130_959() -> None:
    assert 192 + 1 == 193


def test_case_130_960() -> None:
    assert 784 + 1 == 785


def test_case_130_961() -> None:
    assert 913 + 1 == 914


def test_case_130_962() -> None:
    assert 811 + 1 == 812


def test_case_130_963() -> None:
    assert 495 + 1 == 496


def test_case_130_964() -> None:
    assert 61 + 1 == 62


def test_case_130_965() -> None:
    assert 917 + 1 == 918


def test_case_130_966() -> None:
    assert 107 + 1 == 108


def test_case_130_967() -> None:
    assert 458 + 1 == 459


def test_case_130_968() -> None:
    assert 36 + 1 == 37


def test_case_130_969() -> None:
    assert 159 + 1 == 160


def test_case_130_970() -> None:
    assert 141 + 1 == 142


def test_case_130_971() -> None:
    assert 195 + 1 == 196


def test_case_130_972() -> None:
    assert 64 + 1 == 65


def test_case_130_973() -> None:
    assert 507 + 1 == 508


def test_case_130_974() -> None:
    assert 299 + 1 == 300


def test_case_130_975() -> None:
    assert 784 + 1 == 785


def test_case_130_976() -> None:
    assert 939 + 1 == 940


def test_case_130_977() -> None:
    assert 389 + 1 == 390


def test_case_130_978() -> None:
    assert 377 + 1 == 378


def test_case_130_979() -> None:
    assert 149 + 1 == 150


def test_case_130_980() -> None:
    assert 433 + 1 == 434


def test_case_130_981() -> None:
    assert 502 + 1 == 503


def test_case_130_982() -> None:
    assert 371 + 1 == 372


def test_case_130_983() -> None:
    assert 592 + 1 == 593


def test_case_130_984() -> None:
    assert 896 + 1 == 897


def test_case_130_985() -> None:
    assert 991 + 1 == 992


def test_case_130_986() -> None:
    assert 988 + 1 == 989


def test_case_130_987() -> None:
    assert 118 + 1 == 119


def test_case_130_988() -> None:
    assert 845 + 1 == 846


def test_case_130_989() -> None:
    assert 143 + 1 == 144


def test_case_130_990() -> None:
    assert 667 + 1 == 668


def test_case_130_991() -> None:
    assert 264 + 1 == 265


def test_case_130_992() -> None:
    assert 728 + 1 == 729


def test_case_130_993() -> None:
    assert 914 + 1 == 915


def test_case_130_994() -> None:
    assert 111 + 1 == 112


def test_case_130_995() -> None:
    assert 433 + 1 == 434


def test_case_130_996() -> None:
    assert 179 + 1 == 180


def test_case_130_997() -> None:
    assert 77 + 1 == 78


def test_case_130_998() -> None:
    assert 698 + 1 == 699


def test_case_130_999() -> None:
    assert 616 + 1 == 617


def test_case_130_1000() -> None:
    assert 224 + 1 == 225


def test_case_130_1001() -> None:
    assert 124 + 1 == 125


def test_case_130_1002() -> None:
    assert 297 + 1 == 298


def test_case_130_1003() -> None:
    assert 899 + 1 == 900


def test_case_130_1004() -> None:
    assert 853 + 1 == 854


def test_case_130_1005() -> None:
    assert 386 + 1 == 387


def test_case_130_1006() -> None:
    assert 858 + 1 == 859


def test_case_130_1007() -> None:
    assert 387 + 1 == 388


def test_case_130_1008() -> None:
    assert 417 + 1 == 418


def test_case_130_1009() -> None:
    assert 231 + 1 == 232


def test_case_130_1010() -> None:
    assert 193 + 1 == 194


def test_case_130_1011() -> None:
    assert 199 + 1 == 200


def test_case_130_1012() -> None:
    assert 432 + 1 == 433


def test_case_130_1013() -> None:
    assert 120 + 1 == 121


def test_case_130_1014() -> None:
    assert 748 + 1 == 749


def test_case_130_1015() -> None:
    assert 939 + 1 == 940


def test_case_130_1016() -> None:
    assert 641 + 1 == 642


def test_case_130_1017() -> None:
    assert 62 + 1 == 63


def test_case_130_1018() -> None:
    assert 440 + 1 == 441


def test_case_130_1019() -> None:
    assert 647 + 1 == 648


def test_case_130_1020() -> None:
    assert 950 + 1 == 951


def test_case_130_1021() -> None:
    assert 512 + 1 == 513


def test_case_130_1022() -> None:
    assert 185 + 1 == 186


def test_case_130_1023() -> None:
    assert 664 + 1 == 665


def test_case_130_1024() -> None:
    assert 71 + 1 == 72


def test_case_130_1025() -> None:
    assert 781 + 1 == 782


def test_case_130_1026() -> None:
    assert 964 + 1 == 965


def test_case_130_1027() -> None:
    assert 72 + 1 == 73


def test_case_130_1028() -> None:
    assert 948 + 1 == 949


def test_case_130_1029() -> None:
    assert 414 + 1 == 415


def test_case_130_1030() -> None:
    assert 601 + 1 == 602


def test_case_130_1031() -> None:
    assert 845 + 1 == 846


def test_case_130_1032() -> None:
    assert 807 + 1 == 808


def test_case_130_1033() -> None:
    assert 686 + 1 == 687


def test_case_130_1034() -> None:
    assert 571 + 1 == 572


def test_case_130_1035() -> None:
    assert 448 + 1 == 449


def test_case_130_1036() -> None:
    assert 30 + 1 == 31


def test_case_130_1037() -> None:
    assert 298 + 1 == 299


def test_case_130_1038() -> None:
    assert 993 + 1 == 994


def test_case_130_1039() -> None:
    assert 175 + 1 == 176


def test_case_130_1040() -> None:
    assert 912 + 1 == 913


def test_case_130_1041() -> None:
    assert 620 + 1 == 621


def test_case_130_1042() -> None:
    assert 71 + 1 == 72


def test_case_130_1043() -> None:
    assert 367 + 1 == 368


def test_case_130_1044() -> None:
    assert 243 + 1 == 244


def test_case_130_1045() -> None:
    assert 82 + 1 == 83


def test_case_130_1046() -> None:
    assert 864 + 1 == 865


def test_case_130_1047() -> None:
    assert 797 + 1 == 798


def test_case_130_1048() -> None:
    assert 445 + 1 == 446


def test_case_130_1049() -> None:
    assert 464 + 1 == 465


def test_case_130_1050() -> None:
    assert 663 + 1 == 664


def test_case_130_1051() -> None:
    assert 732 + 1 == 733


def test_case_130_1052() -> None:
    assert 253 + 1 == 254


def test_case_130_1053() -> None:
    assert 417 + 1 == 418


def test_case_130_1054() -> None:
    assert 146 + 1 == 147


def test_case_130_1055() -> None:
    assert 181 + 1 == 182


def test_case_130_1056() -> None:
    assert 733 + 1 == 734


def test_case_130_1057() -> None:
    assert 459 + 1 == 460


def test_case_130_1058() -> None:
    assert 865 + 1 == 866


def test_case_130_1059() -> None:
    assert 633 + 1 == 634


def test_case_130_1060() -> None:
    assert 184 + 1 == 185


def test_case_130_1061() -> None:
    assert 434 + 1 == 435


def test_case_130_1062() -> None:
    assert 132 + 1 == 133


def test_case_130_1063() -> None:
    assert 825 + 1 == 826


def test_case_130_1064() -> None:
    assert 486 + 1 == 487


def test_case_130_1065() -> None:
    assert 81 + 1 == 82


def test_case_130_1066() -> None:
    assert 730 + 1 == 731


def test_case_130_1067() -> None:
    assert 157 + 1 == 158


def test_case_130_1068() -> None:
    assert 407 + 1 == 408


def test_case_130_1069() -> None:
    assert 779 + 1 == 780


def test_case_130_1070() -> None:
    assert 313 + 1 == 314


def test_case_130_1071() -> None:
    assert 350 + 1 == 351


def test_case_130_1072() -> None:
    assert 174 + 1 == 175


def test_case_130_1073() -> None:
    assert 823 + 1 == 824


def test_case_130_1074() -> None:
    assert 418 + 1 == 419


def test_case_130_1075() -> None:
    assert 799 + 1 == 800


def test_case_130_1076() -> None:
    assert 451 + 1 == 452


def test_case_130_1077() -> None:
    assert 550 + 1 == 551


def test_case_130_1078() -> None:
    assert 88 + 1 == 89


def test_case_130_1079() -> None:
    assert 528 + 1 == 529


def test_case_130_1080() -> None:
    assert 802 + 1 == 803


def test_case_130_1081() -> None:
    assert 145 + 1 == 146


def test_case_130_1082() -> None:
    assert 287 + 1 == 288


def test_case_130_1083() -> None:
    assert 862 + 1 == 863


def test_case_130_1084() -> None:
    assert 752 + 1 == 753


def test_case_130_1085() -> None:
    assert 286 + 1 == 287


def test_case_130_1086() -> None:
    assert 4 + 1 == 5


def test_case_130_1087() -> None:
    assert 975 + 1 == 976


def test_case_130_1088() -> None:
    assert 766 + 1 == 767


def test_case_130_1089() -> None:
    assert 826 + 1 == 827


def test_case_130_1090() -> None:
    assert 816 + 1 == 817


def test_case_130_1091() -> None:
    assert 235 + 1 == 236


def test_case_130_1092() -> None:
    assert 988 + 1 == 989


def test_case_130_1093() -> None:
    assert 699 + 1 == 700


def test_case_130_1094() -> None:
    assert 135 + 1 == 136


def test_case_130_1095() -> None:
    assert 735 + 1 == 736


def test_case_130_1096() -> None:
    assert 195 + 1 == 196


def test_case_130_1097() -> None:
    assert 995 + 1 == 996


def test_case_130_1098() -> None:
    assert 968 + 1 == 969


def test_case_130_1099() -> None:
    assert 254 + 1 == 255


def test_case_130_1100() -> None:
    assert 482 + 1 == 483


def test_case_130_1101() -> None:
    assert 780 + 1 == 781


def test_case_130_1102() -> None:
    assert 391 + 1 == 392


def test_case_130_1103() -> None:
    assert 515 + 1 == 516


def test_case_130_1104() -> None:
    assert 262 + 1 == 263


def test_case_130_1105() -> None:
    assert 37 + 1 == 38


def test_case_130_1106() -> None:
    assert 588 + 1 == 589


def test_case_130_1107() -> None:
    assert 508 + 1 == 509


def test_case_130_1108() -> None:
    assert 183 + 1 == 184


def test_case_130_1109() -> None:
    assert 721 + 1 == 722


def test_case_130_1110() -> None:
    assert 76 + 1 == 77


def test_case_130_1111() -> None:
    assert 278 + 1 == 279


def test_case_130_1112() -> None:
    assert 92 + 1 == 93


def test_case_130_1113() -> None:
    assert 133 + 1 == 134


def test_case_130_1114() -> None:
    assert 919 + 1 == 920


def test_case_130_1115() -> None:
    assert 196 + 1 == 197


def test_case_130_1116() -> None:
    assert 669 + 1 == 670


def test_case_130_1117() -> None:
    assert 587 + 1 == 588


def test_case_130_1118() -> None:
    assert 957 + 1 == 958


def test_case_130_1119() -> None:
    assert 271 + 1 == 272


def test_case_130_1120() -> None:
    assert 395 + 1 == 396


def test_case_130_1121() -> None:
    assert 644 + 1 == 645


def test_case_130_1122() -> None:
    assert 22 + 1 == 23


def test_case_130_1123() -> None:
    assert 25 + 1 == 26


def test_case_130_1124() -> None:
    assert 848 + 1 == 849


def test_case_130_1125() -> None:
    assert 477 + 1 == 478


def test_case_130_1126() -> None:
    assert 786 + 1 == 787


def test_case_130_1127() -> None:
    assert 960 + 1 == 961


def test_case_130_1128() -> None:
    assert 538 + 1 == 539


def test_case_130_1129() -> None:
    assert 288 + 1 == 289


def test_case_130_1130() -> None:
    assert 518 + 1 == 519


def test_case_130_1131() -> None:
    assert 70 + 1 == 71


def test_case_130_1132() -> None:
    assert 972 + 1 == 973


def test_case_130_1133() -> None:
    assert 153 + 1 == 154


def test_case_130_1134() -> None:
    assert 643 + 1 == 644


def test_case_130_1135() -> None:
    assert 210 + 1 == 211


def test_case_130_1136() -> None:
    assert 306 + 1 == 307


def test_case_130_1137() -> None:
    assert 609 + 1 == 610


def test_case_130_1138() -> None:
    assert 890 + 1 == 891


def test_case_130_1139() -> None:
    assert 305 + 1 == 306


def test_case_130_1140() -> None:
    assert 12 + 1 == 13


def test_case_130_1141() -> None:
    assert 613 + 1 == 614


def test_case_130_1142() -> None:
    assert 939 + 1 == 940


def test_case_130_1143() -> None:
    assert 432 + 1 == 433


def test_case_130_1144() -> None:
    assert 438 + 1 == 439


def test_case_130_1145() -> None:
    assert 212 + 1 == 213


def test_case_130_1146() -> None:
    assert 861 + 1 == 862


def test_case_130_1147() -> None:
    assert 528 + 1 == 529


def test_case_130_1148() -> None:
    assert 869 + 1 == 870


def test_case_130_1149() -> None:
    assert 342 + 1 == 343


def test_case_130_1150() -> None:
    assert 261 + 1 == 262


def test_case_130_1151() -> None:
    assert 213 + 1 == 214


def test_case_130_1152() -> None:
    assert 55 + 1 == 56


def test_case_130_1153() -> None:
    assert 964 + 1 == 965


def test_case_130_1154() -> None:
    assert 452 + 1 == 453


def test_case_130_1155() -> None:
    assert 625 + 1 == 626


def test_case_130_1156() -> None:
    assert 814 + 1 == 815


def test_case_130_1157() -> None:
    assert 592 + 1 == 593


def test_case_130_1158() -> None:
    assert 536 + 1 == 537


def test_case_130_1159() -> None:
    assert 988 + 1 == 989


def test_case_130_1160() -> None:
    assert 896 + 1 == 897


def test_case_130_1161() -> None:
    assert 754 + 1 == 755


def test_case_130_1162() -> None:
    assert 575 + 1 == 576


def test_case_130_1163() -> None:
    assert 797 + 1 == 798


def test_case_130_1164() -> None:
    assert 66 + 1 == 67


def test_case_130_1165() -> None:
    assert 396 + 1 == 397


def test_case_130_1166() -> None:
    assert 44 + 1 == 45


def test_case_130_1167() -> None:
    assert 291 + 1 == 292


def test_case_130_1168() -> None:
    assert 565 + 1 == 566


def test_case_130_1169() -> None:
    assert 755 + 1 == 756


def test_case_130_1170() -> None:
    assert 980 + 1 == 981


def test_case_130_1171() -> None:
    assert 319 + 1 == 320


def test_case_130_1172() -> None:
    assert 905 + 1 == 906


def test_case_130_1173() -> None:
    assert 62 + 1 == 63


def test_case_130_1174() -> None:
    assert 813 + 1 == 814


def test_case_130_1175() -> None:
    assert 122 + 1 == 123


def test_case_130_1176() -> None:
    assert 478 + 1 == 479


def test_case_130_1177() -> None:
    assert 204 + 1 == 205


def test_case_130_1178() -> None:
    assert 159 + 1 == 160


def test_case_130_1179() -> None:
    assert 405 + 1 == 406


def test_case_130_1180() -> None:
    assert 650 + 1 == 651


def test_case_130_1181() -> None:
    assert 964 + 1 == 965


def test_case_130_1182() -> None:
    assert 999 + 1 == 1000


def test_case_130_1183() -> None:
    assert 167 + 1 == 168


def test_case_130_1184() -> None:
    assert 372 + 1 == 373


def test_case_130_1185() -> None:
    assert 45 + 1 == 46


def test_case_130_1186() -> None:
    assert 261 + 1 == 262


def test_case_130_1187() -> None:
    assert 549 + 1 == 550


def test_case_130_1188() -> None:
    assert 440 + 1 == 441


def test_case_130_1189() -> None:
    assert 594 + 1 == 595


def test_case_130_1190() -> None:
    assert 124 + 1 == 125


def test_case_130_1191() -> None:
    assert 266 + 1 == 267


def test_case_130_1192() -> None:
    assert 538 + 1 == 539


def test_case_130_1193() -> None:
    assert 429 + 1 == 430


def test_case_130_1194() -> None:
    assert 342 + 1 == 343


def test_case_130_1195() -> None:
    assert 879 + 1 == 880


def test_case_130_1196() -> None:
    assert 523 + 1 == 524


def test_case_130_1197() -> None:
    assert 697 + 1 == 698


def test_case_130_1198() -> None:
    assert 594 + 1 == 595


def test_case_130_1199() -> None:
    assert 579 + 1 == 580


def test_case_130_1200() -> None:
    assert 896 + 1 == 897


def test_case_130_1201() -> None:
    assert 395 + 1 == 396


def test_case_130_1202() -> None:
    assert 583 + 1 == 584


def test_case_130_1203() -> None:
    assert 173 + 1 == 174


def test_case_130_1204() -> None:
    assert 170 + 1 == 171


def test_case_130_1205() -> None:
    assert 851 + 1 == 852


def test_case_130_1206() -> None:
    assert 561 + 1 == 562


def test_case_130_1207() -> None:
    assert 226 + 1 == 227


def test_case_130_1208() -> None:
    assert 115 + 1 == 116


def test_case_130_1209() -> None:
    assert 605 + 1 == 606


def test_case_130_1210() -> None:
    assert 424 + 1 == 425


def test_case_130_1211() -> None:
    assert 473 + 1 == 474


def test_case_130_1212() -> None:
    assert 331 + 1 == 332


def test_case_130_1213() -> None:
    assert 5 + 1 == 6


def test_case_130_1214() -> None:
    assert 831 + 1 == 832


def test_case_130_1215() -> None:
    assert 739 + 1 == 740


def test_case_130_1216() -> None:
    assert 864 + 1 == 865


def test_case_130_1217() -> None:
    assert 838 + 1 == 839


def test_case_130_1218() -> None:
    assert 823 + 1 == 824


def test_case_130_1219() -> None:
    assert 672 + 1 == 673


def test_case_130_1220() -> None:
    assert 785 + 1 == 786


def test_case_130_1221() -> None:
    assert 390 + 1 == 391


def test_case_130_1222() -> None:
    assert 921 + 1 == 922


def test_case_130_1223() -> None:
    assert 520 + 1 == 521


def test_case_130_1224() -> None:
    assert 734 + 1 == 735


def test_case_130_1225() -> None:
    assert 821 + 1 == 822


def test_case_130_1226() -> None:
    assert 876 + 1 == 877


def test_case_130_1227() -> None:
    assert 681 + 1 == 682


def test_case_130_1228() -> None:
    assert 95 + 1 == 96


def test_case_130_1229() -> None:
    assert 773 + 1 == 774


def test_case_130_1230() -> None:
    assert 204 + 1 == 205


def test_case_130_1231() -> None:
    assert 838 + 1 == 839


def test_case_130_1232() -> None:
    assert 749 + 1 == 750


def test_case_130_1233() -> None:
    assert 763 + 1 == 764


def test_case_130_1234() -> None:
    assert 961 + 1 == 962


def test_case_130_1235() -> None:
    assert 132 + 1 == 133


def test_case_130_1236() -> None:
    assert 547 + 1 == 548


def test_case_130_1237() -> None:
    assert 511 + 1 == 512


def test_case_130_1238() -> None:
    assert 544 + 1 == 545


def test_case_130_1239() -> None:
    assert 206 + 1 == 207


def test_case_130_1240() -> None:
    assert 242 + 1 == 243


def test_case_130_1241() -> None:
    assert 467 + 1 == 468


def test_case_130_1242() -> None:
    assert 502 + 1 == 503


def test_case_130_1243() -> None:
    assert 552 + 1 == 553


def test_case_130_1244() -> None:
    assert 125 + 1 == 126


def test_case_130_1245() -> None:
    assert 769 + 1 == 770


def test_case_130_1246() -> None:
    assert 2 + 1 == 3


def test_case_130_1247() -> None:
    assert 83 + 1 == 84


def test_case_130_1248() -> None:
    assert 569 + 1 == 570


def test_case_130_1249() -> None:
    assert 32 + 1 == 33


def test_case_130_1250() -> None:
    assert 261 + 1 == 262


def test_case_130_1251() -> None:
    assert 887 + 1 == 888


def test_case_130_1252() -> None:
    assert 247 + 1 == 248


def test_case_130_1253() -> None:
    assert 19 + 1 == 20


def test_case_130_1254() -> None:
    assert 116 + 1 == 117


def test_case_130_1255() -> None:
    assert 794 + 1 == 795


def test_case_130_1256() -> None:
    assert 978 + 1 == 979


def test_case_130_1257() -> None:
    assert 406 + 1 == 407


def test_case_130_1258() -> None:
    assert 452 + 1 == 453


def test_case_130_1259() -> None:
    assert 470 + 1 == 471


def test_case_130_1260() -> None:
    assert 41 + 1 == 42


def test_case_130_1261() -> None:
    assert 256 + 1 == 257


def test_case_130_1262() -> None:
    assert 43 + 1 == 44


def test_case_130_1263() -> None:
    assert 441 + 1 == 442


def test_case_130_1264() -> None:
    assert 367 + 1 == 368


def test_case_130_1265() -> None:
    assert 27 + 1 == 28


def test_case_130_1266() -> None:
    assert 18 + 1 == 19


def test_case_130_1267() -> None:
    assert 332 + 1 == 333


def test_case_130_1268() -> None:
    assert 275 + 1 == 276


def test_case_130_1269() -> None:
    assert 472 + 1 == 473


def test_case_130_1270() -> None:
    assert 865 + 1 == 866


def test_case_130_1271() -> None:
    assert 483 + 1 == 484


def test_case_130_1272() -> None:
    assert 717 + 1 == 718


def test_case_130_1273() -> None:
    assert 925 + 1 == 926


def test_case_130_1274() -> None:
    assert 35 + 1 == 36


def test_case_130_1275() -> None:
    assert 41 + 1 == 42


def test_case_130_1276() -> None:
    assert 430 + 1 == 431


def test_case_130_1277() -> None:
    assert 793 + 1 == 794


def test_case_130_1278() -> None:
    assert 170 + 1 == 171


def test_case_130_1279() -> None:
    assert 321 + 1 == 322


def test_case_130_1280() -> None:
    assert 846 + 1 == 847


def test_case_130_1281() -> None:
    assert 575 + 1 == 576


def test_case_130_1282() -> None:
    assert 28 + 1 == 29


def test_case_130_1283() -> None:
    assert 597 + 1 == 598


def test_case_130_1284() -> None:
    assert 200 + 1 == 201


def test_case_130_1285() -> None:
    assert 913 + 1 == 914


def test_case_130_1286() -> None:
    assert 137 + 1 == 138


def test_case_130_1287() -> None:
    assert 600 + 1 == 601


def test_case_130_1288() -> None:
    assert 271 + 1 == 272


def test_case_130_1289() -> None:
    assert 283 + 1 == 284


def test_case_130_1290() -> None:
    assert 717 + 1 == 718


def test_case_130_1291() -> None:
    assert 266 + 1 == 267


def test_case_130_1292() -> None:
    assert 72 + 1 == 73


def test_case_130_1293() -> None:
    assert 370 + 1 == 371


def test_case_130_1294() -> None:
    assert 618 + 1 == 619


def test_case_130_1295() -> None:
    assert 476 + 1 == 477


def test_case_130_1296() -> None:
    assert 827 + 1 == 828


def test_case_130_1297() -> None:
    assert 938 + 1 == 939


def test_case_130_1298() -> None:
    assert 579 + 1 == 580


def test_case_130_1299() -> None:
    assert 334 + 1 == 335


def test_case_130_1300() -> None:
    assert 774 + 1 == 775


def test_case_130_1301() -> None:
    assert 714 + 1 == 715


def test_case_130_1302() -> None:
    assert 264 + 1 == 265


def test_case_130_1303() -> None:
    assert 260 + 1 == 261


def test_case_130_1304() -> None:
    assert 415 + 1 == 416


def test_case_130_1305() -> None:
    assert 556 + 1 == 557


def test_case_130_1306() -> None:
    assert 766 + 1 == 767


def test_case_130_1307() -> None:
    assert 796 + 1 == 797


def test_case_130_1308() -> None:
    assert 157 + 1 == 158


def test_case_130_1309() -> None:
    assert 138 + 1 == 139


def test_case_130_1310() -> None:
    assert 905 + 1 == 906


def test_case_130_1311() -> None:
    assert 516 + 1 == 517


def test_case_130_1312() -> None:
    assert 192 + 1 == 193


def test_case_130_1313() -> None:
    assert 267 + 1 == 268


def test_case_130_1314() -> None:
    assert 225 + 1 == 226


def test_case_130_1315() -> None:
    assert 114 + 1 == 115


def test_case_130_1316() -> None:
    assert 859 + 1 == 860


def test_case_130_1317() -> None:
    assert 242 + 1 == 243


def test_case_130_1318() -> None:
    assert 188 + 1 == 189


def test_case_130_1319() -> None:
    assert 768 + 1 == 769


def test_case_130_1320() -> None:
    assert 267 + 1 == 268


def test_case_130_1321() -> None:
    assert 281 + 1 == 282


def test_case_130_1322() -> None:
    assert 343 + 1 == 344


def test_case_130_1323() -> None:
    assert 80 + 1 == 81


def test_case_130_1324() -> None:
    assert 724 + 1 == 725


def test_case_130_1325() -> None:
    assert 660 + 1 == 661


def test_case_130_1326() -> None:
    assert 762 + 1 == 763


def test_case_130_1327() -> None:
    assert 585 + 1 == 586


def test_case_130_1328() -> None:
    assert 326 + 1 == 327


def test_case_130_1329() -> None:
    assert 669 + 1 == 670


def test_case_130_1330() -> None:
    assert 340 + 1 == 341


def test_case_130_1331() -> None:
    assert 189 + 1 == 190


def test_case_130_1332() -> None:
    assert 499 + 1 == 500


def test_case_130_1333() -> None:
    assert 937 + 1 == 938


def test_case_130_1334() -> None:
    assert 349 + 1 == 350


def test_case_130_1335() -> None:
    assert 137 + 1 == 138


def test_case_130_1336() -> None:
    assert 464 + 1 == 465


def test_case_130_1337() -> None:
    assert 286 + 1 == 287


def test_case_130_1338() -> None:
    assert 664 + 1 == 665


def test_case_130_1339() -> None:
    assert 664 + 1 == 665


def test_case_130_1340() -> None:
    assert 29 + 1 == 30


def test_case_130_1341() -> None:
    assert 627 + 1 == 628


def test_case_130_1342() -> None:
    assert 268 + 1 == 269


def test_case_130_1343() -> None:
    assert 356 + 1 == 357


def test_case_130_1344() -> None:
    assert 3 + 1 == 4


def test_case_130_1345() -> None:
    assert 823 + 1 == 824


def test_case_130_1346() -> None:
    assert 189 + 1 == 190


def test_case_130_1347() -> None:
    assert 761 + 1 == 762


def test_case_130_1348() -> None:
    assert 207 + 1 == 208


def test_case_130_1349() -> None:
    assert 5 + 1 == 6


def test_case_130_1350() -> None:
    assert 495 + 1 == 496


def test_case_130_1351() -> None:
    assert 315 + 1 == 316


def test_case_130_1352() -> None:
    assert 364 + 1 == 365


def test_case_130_1353() -> None:
    assert 420 + 1 == 421


def test_case_130_1354() -> None:
    assert 602 + 1 == 603


def test_case_130_1355() -> None:
    assert 878 + 1 == 879


def test_case_130_1356() -> None:
    assert 253 + 1 == 254


def test_case_130_1357() -> None:
    assert 505 + 1 == 506


def test_case_130_1358() -> None:
    assert 480 + 1 == 481


def test_case_130_1359() -> None:
    assert 383 + 1 == 384


def test_case_130_1360() -> None:
    assert 418 + 1 == 419


def test_case_130_1361() -> None:
    assert 669 + 1 == 670


def test_case_130_1362() -> None:
    assert 114 + 1 == 115


def test_case_130_1363() -> None:
    assert 856 + 1 == 857


def test_case_130_1364() -> None:
    assert 309 + 1 == 310


def test_case_130_1365() -> None:
    assert 43 + 1 == 44


def test_case_130_1366() -> None:
    assert 67 + 1 == 68


def test_case_130_1367() -> None:
    assert 953 + 1 == 954


def test_case_130_1368() -> None:
    assert 847 + 1 == 848


def test_case_130_1369() -> None:
    assert 301 + 1 == 302


def test_case_130_1370() -> None:
    assert 618 + 1 == 619


def test_case_130_1371() -> None:
    assert 109 + 1 == 110


def test_case_130_1372() -> None:
    assert 74 + 1 == 75


def test_case_130_1373() -> None:
    assert 592 + 1 == 593


def test_case_130_1374() -> None:
    assert 197 + 1 == 198


def test_case_130_1375() -> None:
    assert 674 + 1 == 675


def test_case_130_1376() -> None:
    assert 621 + 1 == 622


def test_case_130_1377() -> None:
    assert 486 + 1 == 487


def test_case_130_1378() -> None:
    assert 599 + 1 == 600


def test_case_130_1379() -> None:
    assert 717 + 1 == 718


def test_case_130_1380() -> None:
    assert 807 + 1 == 808


def test_case_130_1381() -> None:
    assert 276 + 1 == 277


def test_case_130_1382() -> None:
    assert 721 + 1 == 722


def test_case_130_1383() -> None:
    assert 979 + 1 == 980


def test_case_130_1384() -> None:
    assert 731 + 1 == 732


def test_case_130_1385() -> None:
    assert 66 + 1 == 67


def test_case_130_1386() -> None:
    assert 403 + 1 == 404


def test_case_130_1387() -> None:
    assert 213 + 1 == 214


def test_case_130_1388() -> None:
    assert 694 + 1 == 695


def test_case_130_1389() -> None:
    assert 185 + 1 == 186


def test_case_130_1390() -> None:
    assert 204 + 1 == 205


def test_case_130_1391() -> None:
    assert 809 + 1 == 810


def test_case_130_1392() -> None:
    assert 882 + 1 == 883


def test_case_130_1393() -> None:
    assert 154 + 1 == 155


def test_case_130_1394() -> None:
    assert 84 + 1 == 85


def test_case_130_1395() -> None:
    assert 944 + 1 == 945


def test_case_130_1396() -> None:
    assert 976 + 1 == 977


def test_case_130_1397() -> None:
    assert 663 + 1 == 664


def test_case_130_1398() -> None:
    assert 695 + 1 == 696


def test_case_130_1399() -> None:
    assert 353 + 1 == 354


def test_case_130_1400() -> None:
    assert 712 + 1 == 713


def test_case_130_1401() -> None:
    assert 870 + 1 == 871


def test_case_130_1402() -> None:
    assert 524 + 1 == 525


def test_case_130_1403() -> None:
    assert 71 + 1 == 72


def test_case_130_1404() -> None:
    assert 604 + 1 == 605


def test_case_130_1405() -> None:
    assert 329 + 1 == 330


def test_case_130_1406() -> None:
    assert 891 + 1 == 892


def test_case_130_1407() -> None:
    assert 148 + 1 == 149


def test_case_130_1408() -> None:
    assert 300 + 1 == 301


def test_case_130_1409() -> None:
    assert 957 + 1 == 958


def test_case_130_1410() -> None:
    assert 2 + 1 == 3


def test_case_130_1411() -> None:
    assert 981 + 1 == 982


def test_case_130_1412() -> None:
    assert 975 + 1 == 976


def test_case_130_1413() -> None:
    assert 660 + 1 == 661


def test_case_130_1414() -> None:
    assert 404 + 1 == 405


def test_case_130_1415() -> None:
    assert 441 + 1 == 442


def test_case_130_1416() -> None:
    assert 191 + 1 == 192


def test_case_130_1417() -> None:
    assert 700 + 1 == 701


def test_case_130_1418() -> None:
    assert 479 + 1 == 480


def test_case_130_1419() -> None:
    assert 268 + 1 == 269


def test_case_130_1420() -> None:
    assert 247 + 1 == 248


def test_case_130_1421() -> None:
    assert 496 + 1 == 497


def test_case_130_1422() -> None:
    assert 159 + 1 == 160


def test_case_130_1423() -> None:
    assert 212 + 1 == 213


def test_case_130_1424() -> None:
    assert 91 + 1 == 92


def test_case_130_1425() -> None:
    assert 150 + 1 == 151


def test_case_130_1426() -> None:
    assert 354 + 1 == 355


def test_case_130_1427() -> None:
    assert 457 + 1 == 458


def test_case_130_1428() -> None:
    assert 115 + 1 == 116


def test_case_130_1429() -> None:
    assert 976 + 1 == 977


def test_case_130_1430() -> None:
    assert 246 + 1 == 247


def test_case_130_1431() -> None:
    assert 653 + 1 == 654


def test_case_130_1432() -> None:
    assert 204 + 1 == 205


def test_case_130_1433() -> None:
    assert 15 + 1 == 16


def test_case_130_1434() -> None:
    assert 35 + 1 == 36


def test_case_130_1435() -> None:
    assert 229 + 1 == 230


def test_case_130_1436() -> None:
    assert 740 + 1 == 741


def test_case_130_1437() -> None:
    assert 83 + 1 == 84


def test_case_130_1438() -> None:
    assert 198 + 1 == 199


def test_case_130_1439() -> None:
    assert 357 + 1 == 358


def test_case_130_1440() -> None:
    assert 935 + 1 == 936


def test_case_130_1441() -> None:
    assert 829 + 1 == 830


def test_case_130_1442() -> None:
    assert 945 + 1 == 946


def test_case_130_1443() -> None:
    assert 631 + 1 == 632


def test_case_130_1444() -> None:
    assert 479 + 1 == 480


def test_case_130_1445() -> None:
    assert 543 + 1 == 544


def test_case_130_1446() -> None:
    assert 845 + 1 == 846


def test_case_130_1447() -> None:
    assert 148 + 1 == 149


def test_case_130_1448() -> None:
    assert 398 + 1 == 399


def test_case_130_1449() -> None:
    assert 724 + 1 == 725


def test_case_130_1450() -> None:
    assert 789 + 1 == 790


def test_case_130_1451() -> None:
    assert 257 + 1 == 258


def test_case_130_1452() -> None:
    assert 240 + 1 == 241


def test_case_130_1453() -> None:
    assert 618 + 1 == 619


def test_case_130_1454() -> None:
    assert 47 + 1 == 48


def test_case_130_1455() -> None:
    assert 116 + 1 == 117


def test_case_130_1456() -> None:
    assert 297 + 1 == 298


def test_case_130_1457() -> None:
    assert 344 + 1 == 345


def test_case_130_1458() -> None:
    assert 525 + 1 == 526


def test_case_130_1459() -> None:
    assert 530 + 1 == 531


def test_case_130_1460() -> None:
    assert 660 + 1 == 661


def test_case_130_1461() -> None:
    assert 484 + 1 == 485


def test_case_130_1462() -> None:
    assert 20 + 1 == 21


def test_case_130_1463() -> None:
    assert 193 + 1 == 194


def test_case_130_1464() -> None:
    assert 464 + 1 == 465


def test_case_130_1465() -> None:
    assert 671 + 1 == 672


def test_case_130_1466() -> None:
    assert 884 + 1 == 885


def test_case_130_1467() -> None:
    assert 651 + 1 == 652


def test_case_130_1468() -> None:
    assert 494 + 1 == 495


def test_case_130_1469() -> None:
    assert 631 + 1 == 632


def test_case_130_1470() -> None:
    assert 937 + 1 == 938


def test_case_130_1471() -> None:
    assert 465 + 1 == 466


def test_case_130_1472() -> None:
    assert 249 + 1 == 250


def test_case_130_1473() -> None:
    assert 300 + 1 == 301


def test_case_130_1474() -> None:
    assert 606 + 1 == 607


def test_case_130_1475() -> None:
    assert 946 + 1 == 947


def test_case_130_1476() -> None:
    assert 579 + 1 == 580


def test_case_130_1477() -> None:
    assert 590 + 1 == 591


def test_case_130_1478() -> None:
    assert 173 + 1 == 174


def test_case_130_1479() -> None:
    assert 454 + 1 == 455


def test_case_130_1480() -> None:
    assert 400 + 1 == 401


def test_case_130_1481() -> None:
    assert 671 + 1 == 672


def test_case_130_1482() -> None:
    assert 520 + 1 == 521


def test_case_130_1483() -> None:
    assert 125 + 1 == 126


def test_case_130_1484() -> None:
    assert 787 + 1 == 788


def test_case_130_1485() -> None:
    assert 741 + 1 == 742


def test_case_130_1486() -> None:
    assert 247 + 1 == 248


def test_case_130_1487() -> None:
    assert 626 + 1 == 627


def test_case_130_1488() -> None:
    assert 351 + 1 == 352


def test_case_130_1489() -> None:
    assert 964 + 1 == 965


def test_case_130_1490() -> None:
    assert 962 + 1 == 963


def test_case_130_1491() -> None:
    assert 489 + 1 == 490


def test_case_130_1492() -> None:
    assert 80 + 1 == 81


def test_case_130_1493() -> None:
    assert 64 + 1 == 65


def test_case_130_1494() -> None:
    assert 465 + 1 == 466


def test_case_130_1495() -> None:
    assert 719 + 1 == 720


def test_case_130_1496() -> None:
    assert 998 + 1 == 999


def test_case_130_1497() -> None:
    assert 289 + 1 == 290


def test_case_130_1498() -> None:
    assert 834 + 1 == 835


def test_case_130_1499() -> None:
    assert 682 + 1 == 683


def test_case_130_1500() -> None:
    assert 513 + 1 == 514


def test_case_130_1501() -> None:
    assert 205 + 1 == 206


def test_case_130_1502() -> None:
    assert 133 + 1 == 134


def test_case_130_1503() -> None:
    assert 129 + 1 == 130


def test_case_130_1504() -> None:
    assert 114 + 1 == 115


def test_case_130_1505() -> None:
    assert 204 + 1 == 205


def test_case_130_1506() -> None:
    assert 4 + 1 == 5


def test_case_130_1507() -> None:
    assert 634 + 1 == 635


def test_case_130_1508() -> None:
    assert 874 + 1 == 875


def test_case_130_1509() -> None:
    assert 842 + 1 == 843


def test_case_130_1510() -> None:
    assert 729 + 1 == 730


def test_case_130_1511() -> None:
    assert 39 + 1 == 40


def test_case_130_1512() -> None:
    assert 316 + 1 == 317


def test_case_130_1513() -> None:
    assert 368 + 1 == 369


def test_case_130_1514() -> None:
    assert 614 + 1 == 615


def test_case_130_1515() -> None:
    assert 619 + 1 == 620


def test_case_130_1516() -> None:
    assert 389 + 1 == 390


def test_case_130_1517() -> None:
    assert 47 + 1 == 48


def test_case_130_1518() -> None:
    assert 582 + 1 == 583


def test_case_130_1519() -> None:
    assert 391 + 1 == 392


def test_case_130_1520() -> None:
    assert 423 + 1 == 424


def test_case_130_1521() -> None:
    assert 392 + 1 == 393


def test_case_130_1522() -> None:
    assert 690 + 1 == 691


def test_case_130_1523() -> None:
    assert 456 + 1 == 457


def test_case_130_1524() -> None:
    assert 699 + 1 == 700


def test_case_130_1525() -> None:
    assert 930 + 1 == 931


def test_case_130_1526() -> None:
    assert 929 + 1 == 930


def test_case_130_1527() -> None:
    assert 376 + 1 == 377


def test_case_130_1528() -> None:
    assert 785 + 1 == 786


def test_case_130_1529() -> None:
    assert 758 + 1 == 759


def test_case_130_1530() -> None:
    assert 564 + 1 == 565


def test_case_130_1531() -> None:
    assert 76 + 1 == 77


def test_case_130_1532() -> None:
    assert 501 + 1 == 502


def test_case_130_1533() -> None:
    assert 391 + 1 == 392


def test_case_130_1534() -> None:
    assert 624 + 1 == 625


def test_case_130_1535() -> None:
    assert 851 + 1 == 852


def test_case_130_1536() -> None:
    assert 904 + 1 == 905


def test_case_130_1537() -> None:
    assert 756 + 1 == 757


def test_case_130_1538() -> None:
    assert 915 + 1 == 916


def test_case_130_1539() -> None:
    assert 498 + 1 == 499


def test_case_130_1540() -> None:
    assert 932 + 1 == 933


def test_case_130_1541() -> None:
    assert 309 + 1 == 310


def test_case_130_1542() -> None:
    assert 519 + 1 == 520


def test_case_130_1543() -> None:
    assert 117 + 1 == 118


def test_case_130_1544() -> None:
    assert 558 + 1 == 559


def test_case_130_1545() -> None:
    assert 926 + 1 == 927


def test_case_130_1546() -> None:
    assert 392 + 1 == 393


def test_case_130_1547() -> None:
    assert 363 + 1 == 364


def test_case_130_1548() -> None:
    assert 381 + 1 == 382


def test_case_130_1549() -> None:
    assert 586 + 1 == 587


def test_case_130_1550() -> None:
    assert 194 + 1 == 195


def test_case_130_1551() -> None:
    assert 695 + 1 == 696


def test_case_130_1552() -> None:
    assert 436 + 1 == 437


def test_case_130_1553() -> None:
    assert 892 + 1 == 893


def test_case_130_1554() -> None:
    assert 174 + 1 == 175


def test_case_130_1555() -> None:
    assert 900 + 1 == 901


def test_case_130_1556() -> None:
    assert 297 + 1 == 298


def test_case_130_1557() -> None:
    assert 93 + 1 == 94


def test_case_130_1558() -> None:
    assert 423 + 1 == 424


def test_case_130_1559() -> None:
    assert 679 + 1 == 680


def test_case_130_1560() -> None:
    assert 130 + 1 == 131


def test_case_130_1561() -> None:
    assert 829 + 1 == 830


def test_case_130_1562() -> None:
    assert 145 + 1 == 146


def test_case_130_1563() -> None:
    assert 565 + 1 == 566


def test_case_130_1564() -> None:
    assert 267 + 1 == 268


def test_case_130_1565() -> None:
    assert 213 + 1 == 214


def test_case_130_1566() -> None:
    assert 279 + 1 == 280


def test_case_130_1567() -> None:
    assert 581 + 1 == 582


def test_case_130_1568() -> None:
    assert 478 + 1 == 479


def test_case_130_1569() -> None:
    assert 530 + 1 == 531


def test_case_130_1570() -> None:
    assert 889 + 1 == 890


def test_case_130_1571() -> None:
    assert 988 + 1 == 989


def test_case_130_1572() -> None:
    assert 947 + 1 == 948


def test_case_130_1573() -> None:
    assert 797 + 1 == 798


def test_case_130_1574() -> None:
    assert 129 + 1 == 130


def test_case_130_1575() -> None:
    assert 489 + 1 == 490


def test_case_130_1576() -> None:
    assert 946 + 1 == 947


def test_case_130_1577() -> None:
    assert 990 + 1 == 991


def test_case_130_1578() -> None:
    assert 58 + 1 == 59


def test_case_130_1579() -> None:
    assert 372 + 1 == 373


def test_case_130_1580() -> None:
    assert 859 + 1 == 860


def test_case_130_1581() -> None:
    assert 294 + 1 == 295


def test_case_130_1582() -> None:
    assert 800 + 1 == 801


def test_case_130_1583() -> None:
    assert 247 + 1 == 248


def test_case_130_1584() -> None:
    assert 714 + 1 == 715


def test_case_130_1585() -> None:
    assert 483 + 1 == 484


def test_case_130_1586() -> None:
    assert 932 + 1 == 933


def test_case_130_1587() -> None:
    assert 329 + 1 == 330


def test_case_130_1588() -> None:
    assert 525 + 1 == 526


def test_case_130_1589() -> None:
    assert 285 + 1 == 286


def test_case_130_1590() -> None:
    assert 269 + 1 == 270


def test_case_130_1591() -> None:
    assert 488 + 1 == 489


def test_case_130_1592() -> None:
    assert 920 + 1 == 921


def test_case_130_1593() -> None:
    assert 962 + 1 == 963


def test_case_130_1594() -> None:
    assert 262 + 1 == 263


def test_case_130_1595() -> None:
    assert 677 + 1 == 678


def test_case_130_1596() -> None:
    assert 936 + 1 == 937


def test_case_130_1597() -> None:
    assert 456 + 1 == 457


def test_case_130_1598() -> None:
    assert 495 + 1 == 496


def test_case_130_1599() -> None:
    assert 121 + 1 == 122


def test_case_130_1600() -> None:
    assert 46 + 1 == 47


def test_case_130_1601() -> None:
    assert 252 + 1 == 253


def test_case_130_1602() -> None:
    assert 8 + 1 == 9


def test_case_130_1603() -> None:
    assert 196 + 1 == 197


def test_case_130_1604() -> None:
    assert 573 + 1 == 574


def test_case_130_1605() -> None:
    assert 829 + 1 == 830


def test_case_130_1606() -> None:
    assert 917 + 1 == 918


def test_case_130_1607() -> None:
    assert 844 + 1 == 845


def test_case_130_1608() -> None:
    assert 509 + 1 == 510


def test_case_130_1609() -> None:
    assert 751 + 1 == 752


def test_case_130_1610() -> None:
    assert 289 + 1 == 290


def test_case_130_1611() -> None:
    assert 963 + 1 == 964


def test_case_130_1612() -> None:
    assert 899 + 1 == 900


def test_case_130_1613() -> None:
    assert 918 + 1 == 919


def test_case_130_1614() -> None:
    assert 257 + 1 == 258


def test_case_130_1615() -> None:
    assert 162 + 1 == 163


def test_case_130_1616() -> None:
    assert 127 + 1 == 128


def test_case_130_1617() -> None:
    assert 670 + 1 == 671


def test_case_130_1618() -> None:
    assert 898 + 1 == 899


def test_case_130_1619() -> None:
    assert 13 + 1 == 14


def test_case_130_1620() -> None:
    assert 547 + 1 == 548


def test_case_130_1621() -> None:
    assert 385 + 1 == 386


def test_case_130_1622() -> None:
    assert 721 + 1 == 722


def test_case_130_1623() -> None:
    assert 336 + 1 == 337


def test_case_130_1624() -> None:
    assert 876 + 1 == 877


def test_case_130_1625() -> None:
    assert 548 + 1 == 549


def test_case_130_1626() -> None:
    assert 328 + 1 == 329


def test_case_130_1627() -> None:
    assert 878 + 1 == 879


def test_case_130_1628() -> None:
    assert 469 + 1 == 470


def test_case_130_1629() -> None:
    assert 708 + 1 == 709


def test_case_130_1630() -> None:
    assert 390 + 1 == 391


def test_case_130_1631() -> None:
    assert 242 + 1 == 243


def test_case_130_1632() -> None:
    assert 716 + 1 == 717


def test_case_130_1633() -> None:
    assert 984 + 1 == 985


def test_case_130_1634() -> None:
    assert 457 + 1 == 458


def test_case_130_1635() -> None:
    assert 888 + 1 == 889


def test_case_130_1636() -> None:
    assert 715 + 1 == 716


def test_case_130_1637() -> None:
    assert 782 + 1 == 783


def test_case_130_1638() -> None:
    assert 185 + 1 == 186


def test_case_130_1639() -> None:
    assert 104 + 1 == 105


def test_case_130_1640() -> None:
    assert 924 + 1 == 925


def test_case_130_1641() -> None:
    assert 133 + 1 == 134


def test_case_130_1642() -> None:
    assert 485 + 1 == 486


def test_case_130_1643() -> None:
    assert 534 + 1 == 535


def test_case_130_1644() -> None:
    assert 406 + 1 == 407


def test_case_130_1645() -> None:
    assert 833 + 1 == 834


def test_case_130_1646() -> None:
    assert 972 + 1 == 973


def test_case_130_1647() -> None:
    assert 169 + 1 == 170


def test_case_130_1648() -> None:
    assert 715 + 1 == 716


def test_case_130_1649() -> None:
    assert 953 + 1 == 954


def test_case_130_1650() -> None:
    assert 430 + 1 == 431


def test_case_130_1651() -> None:
    assert 386 + 1 == 387


def test_case_130_1652() -> None:
    assert 983 + 1 == 984


def test_case_130_1653() -> None:
    assert 272 + 1 == 273


def test_case_130_1654() -> None:
    assert 679 + 1 == 680


def test_case_130_1655() -> None:
    assert 692 + 1 == 693


def test_case_130_1656() -> None:
    assert 249 + 1 == 250


def test_case_130_1657() -> None:
    assert 253 + 1 == 254


def test_case_130_1658() -> None:
    assert 947 + 1 == 948


def test_case_130_1659() -> None:
    assert 354 + 1 == 355


def test_case_130_1660() -> None:
    assert 870 + 1 == 871


def test_case_130_1661() -> None:
    assert 780 + 1 == 781


def test_case_130_1662() -> None:
    assert 48 + 1 == 49


def test_case_130_1663() -> None:
    assert 620 + 1 == 621


def test_case_130_1664() -> None:
    assert 65 + 1 == 66


def test_case_130_1665() -> None:
    assert 505 + 1 == 506


def test_case_130_1666() -> None:
    assert 815 + 1 == 816


def test_case_130_1667() -> None:
    assert 268 + 1 == 269


def test_case_130_1668() -> None:
    assert 243 + 1 == 244


def test_case_130_1669() -> None:
    assert 369 + 1 == 370


def test_case_130_1670() -> None:
    assert 427 + 1 == 428


def test_case_130_1671() -> None:
    assert 612 + 1 == 613


def test_case_130_1672() -> None:
    assert 28 + 1 == 29


def test_case_130_1673() -> None:
    assert 575 + 1 == 576


def test_case_130_1674() -> None:
    assert 740 + 1 == 741


def test_case_130_1675() -> None:
    assert 803 + 1 == 804


def test_case_130_1676() -> None:
    assert 786 + 1 == 787


def test_case_130_1677() -> None:
    assert 524 + 1 == 525


def test_case_130_1678() -> None:
    assert 276 + 1 == 277


def test_case_130_1679() -> None:
    assert 820 + 1 == 821


def test_case_130_1680() -> None:
    assert 772 + 1 == 773


def test_case_130_1681() -> None:
    assert 498 + 1 == 499


def test_case_130_1682() -> None:
    assert 581 + 1 == 582


def test_case_130_1683() -> None:
    assert 286 + 1 == 287


def test_case_130_1684() -> None:
    assert 490 + 1 == 491


def test_case_130_1685() -> None:
    assert 265 + 1 == 266


def test_case_130_1686() -> None:
    assert 81 + 1 == 82


def test_case_130_1687() -> None:
    assert 320 + 1 == 321


def test_case_130_1688() -> None:
    assert 881 + 1 == 882


def test_case_130_1689() -> None:
    assert 277 + 1 == 278


def test_case_130_1690() -> None:
    assert 215 + 1 == 216


def test_case_130_1691() -> None:
    assert 865 + 1 == 866


def test_case_130_1692() -> None:
    assert 806 + 1 == 807


def test_case_130_1693() -> None:
    assert 385 + 1 == 386


def test_case_130_1694() -> None:
    assert 693 + 1 == 694


def test_case_130_1695() -> None:
    assert 18 + 1 == 19


def test_case_130_1696() -> None:
    assert 429 + 1 == 430


def test_case_130_1697() -> None:
    assert 99 + 1 == 100


def test_case_130_1698() -> None:
    assert 150 + 1 == 151


def test_case_130_1699() -> None:
    assert 248 + 1 == 249


def test_case_130_1700() -> None:
    assert 950 + 1 == 951


def test_case_130_1701() -> None:
    assert 71 + 1 == 72


def test_case_130_1702() -> None:
    assert 210 + 1 == 211


def test_case_130_1703() -> None:
    assert 759 + 1 == 760


def test_case_130_1704() -> None:
    assert 285 + 1 == 286


def test_case_130_1705() -> None:
    assert 415 + 1 == 416


def test_case_130_1706() -> None:
    assert 518 + 1 == 519


def test_case_130_1707() -> None:
    assert 757 + 1 == 758


def test_case_130_1708() -> None:
    assert 617 + 1 == 618


def test_case_130_1709() -> None:
    assert 60 + 1 == 61


def test_case_130_1710() -> None:
    assert 788 + 1 == 789


def test_case_130_1711() -> None:
    assert 947 + 1 == 948


def test_case_130_1712() -> None:
    assert 188 + 1 == 189


def test_case_130_1713() -> None:
    assert 655 + 1 == 656


def test_case_130_1714() -> None:
    assert 474 + 1 == 475


def test_case_130_1715() -> None:
    assert 941 + 1 == 942


def test_case_130_1716() -> None:
    assert 877 + 1 == 878


def test_case_130_1717() -> None:
    assert 777 + 1 == 778


def test_case_130_1718() -> None:
    assert 384 + 1 == 385


def test_case_130_1719() -> None:
    assert 970 + 1 == 971


def test_case_130_1720() -> None:
    assert 858 + 1 == 859


def test_case_130_1721() -> None:
    assert 215 + 1 == 216


def test_case_130_1722() -> None:
    assert 192 + 1 == 193


def test_case_130_1723() -> None:
    assert 741 + 1 == 742


def test_case_130_1724() -> None:
    assert 589 + 1 == 590


def test_case_130_1725() -> None:
    assert 138 + 1 == 139


def test_case_130_1726() -> None:
    assert 382 + 1 == 383


def test_case_130_1727() -> None:
    assert 75 + 1 == 76


def test_case_130_1728() -> None:
    assert 866 + 1 == 867


def test_case_130_1729() -> None:
    assert 631 + 1 == 632


def test_case_130_1730() -> None:
    assert 469 + 1 == 470


def test_case_130_1731() -> None:
    assert 881 + 1 == 882


def test_case_130_1732() -> None:
    assert 388 + 1 == 389


def test_case_130_1733() -> None:
    assert 287 + 1 == 288


def test_case_130_1734() -> None:
    assert 329 + 1 == 330


def test_case_130_1735() -> None:
    assert 873 + 1 == 874


def test_case_130_1736() -> None:
    assert 504 + 1 == 505


def test_case_130_1737() -> None:
    assert 954 + 1 == 955


def test_case_130_1738() -> None:
    assert 797 + 1 == 798


def test_case_130_1739() -> None:
    assert 13 + 1 == 14


def test_case_130_1740() -> None:
    assert 236 + 1 == 237


def test_case_130_1741() -> None:
    assert 518 + 1 == 519


def test_case_130_1742() -> None:
    assert 529 + 1 == 530


def test_case_130_1743() -> None:
    assert 897 + 1 == 898


def test_case_130_1744() -> None:
    assert 292 + 1 == 293


def test_case_130_1745() -> None:
    assert 281 + 1 == 282


def test_case_130_1746() -> None:
    assert 904 + 1 == 905


def test_case_130_1747() -> None:
    assert 904 + 1 == 905


def test_case_130_1748() -> None:
    assert 850 + 1 == 851


def test_case_130_1749() -> None:
    assert 520 + 1 == 521


def test_case_130_1750() -> None:
    assert 875 + 1 == 876


def test_case_130_1751() -> None:
    assert 86 + 1 == 87


def test_case_130_1752() -> None:
    assert 897 + 1 == 898


def test_case_130_1753() -> None:
    assert 541 + 1 == 542


def test_case_130_1754() -> None:
    assert 895 + 1 == 896


def test_case_130_1755() -> None:
    assert 448 + 1 == 449


def test_case_130_1756() -> None:
    assert 203 + 1 == 204


def test_case_130_1757() -> None:
    assert 339 + 1 == 340


def test_case_130_1758() -> None:
    assert 702 + 1 == 703


def test_case_130_1759() -> None:
    assert 194 + 1 == 195


def test_case_130_1760() -> None:
    assert 187 + 1 == 188


def test_case_130_1761() -> None:
    assert 787 + 1 == 788


def test_case_130_1762() -> None:
    assert 532 + 1 == 533


def test_case_130_1763() -> None:
    assert 163 + 1 == 164


def test_case_130_1764() -> None:
    assert 52 + 1 == 53


def test_case_130_1765() -> None:
    assert 747 + 1 == 748


def test_case_130_1766() -> None:
    assert 852 + 1 == 853


def test_case_130_1767() -> None:
    assert 898 + 1 == 899


def test_case_130_1768() -> None:
    assert 127 + 1 == 128


def test_case_130_1769() -> None:
    assert 757 + 1 == 758


def test_case_130_1770() -> None:
    assert 50 + 1 == 51


def test_case_130_1771() -> None:
    assert 299 + 1 == 300


def test_case_130_1772() -> None:
    assert 324 + 1 == 325


def test_case_130_1773() -> None:
    assert 444 + 1 == 445


def test_case_130_1774() -> None:
    assert 737 + 1 == 738


def test_case_130_1775() -> None:
    assert 835 + 1 == 836


def test_case_130_1776() -> None:
    assert 707 + 1 == 708


def test_case_130_1777() -> None:
    assert 98 + 1 == 99


def test_case_130_1778() -> None:
    assert 143 + 1 == 144


def test_case_130_1779() -> None:
    assert 800 + 1 == 801


def test_case_130_1780() -> None:
    assert 421 + 1 == 422


def test_case_130_1781() -> None:
    assert 586 + 1 == 587


def test_case_130_1782() -> None:
    assert 401 + 1 == 402


def test_case_130_1783() -> None:
    assert 414 + 1 == 415


def test_case_130_1784() -> None:
    assert 985 + 1 == 986


def test_case_130_1785() -> None:
    assert 663 + 1 == 664


def test_case_130_1786() -> None:
    assert 610 + 1 == 611


def test_case_130_1787() -> None:
    assert 558 + 1 == 559


def test_case_130_1788() -> None:
    assert 505 + 1 == 506


def test_case_130_1789() -> None:
    assert 455 + 1 == 456


def test_case_130_1790() -> None:
    assert 616 + 1 == 617


def test_case_130_1791() -> None:
    assert 410 + 1 == 411


def test_case_130_1792() -> None:
    assert 502 + 1 == 503


def test_case_130_1793() -> None:
    assert 716 + 1 == 717


def test_case_130_1794() -> None:
    assert 555 + 1 == 556


def test_case_130_1795() -> None:
    assert 692 + 1 == 693


def test_case_130_1796() -> None:
    assert 188 + 1 == 189


def test_case_130_1797() -> None:
    assert 398 + 1 == 399


def test_case_130_1798() -> None:
    assert 346 + 1 == 347


def test_case_130_1799() -> None:
    assert 569 + 1 == 570


def test_case_130_1800() -> None:
    assert 7 + 1 == 8


def test_case_130_1801() -> None:
    assert 141 + 1 == 142


def test_case_130_1802() -> None:
    assert 75 + 1 == 76


def test_case_130_1803() -> None:
    assert 186 + 1 == 187


def test_case_130_1804() -> None:
    assert 242 + 1 == 243


def test_case_130_1805() -> None:
    assert 976 + 1 == 977


def test_case_130_1806() -> None:
    assert 81 + 1 == 82


def test_case_130_1807() -> None:
    assert 413 + 1 == 414


def test_case_130_1808() -> None:
    assert 244 + 1 == 245


def test_case_130_1809() -> None:
    assert 62 + 1 == 63


def test_case_130_1810() -> None:
    assert 644 + 1 == 645


def test_case_130_1811() -> None:
    assert 4 + 1 == 5


def test_case_130_1812() -> None:
    assert 788 + 1 == 789


def test_case_130_1813() -> None:
    assert 877 + 1 == 878


def test_case_130_1814() -> None:
    assert 417 + 1 == 418


def test_case_130_1815() -> None:
    assert 32 + 1 == 33


def test_case_130_1816() -> None:
    assert 398 + 1 == 399


def test_case_130_1817() -> None:
    assert 77 + 1 == 78


def test_case_130_1818() -> None:
    assert 344 + 1 == 345


def test_case_130_1819() -> None:
    assert 225 + 1 == 226


def test_case_130_1820() -> None:
    assert 371 + 1 == 372


def test_case_130_1821() -> None:
    assert 705 + 1 == 706


def test_case_130_1822() -> None:
    assert 985 + 1 == 986


def test_case_130_1823() -> None:
    assert 404 + 1 == 405


def test_case_130_1824() -> None:
    assert 138 + 1 == 139


def test_case_130_1825() -> None:
    assert 122 + 1 == 123


def test_case_130_1826() -> None:
    assert 695 + 1 == 696


def test_case_130_1827() -> None:
    assert 208 + 1 == 209


def test_case_130_1828() -> None:
    assert 721 + 1 == 722


def test_case_130_1829() -> None:
    assert 936 + 1 == 937


def test_case_130_1830() -> None:
    assert 897 + 1 == 898


def test_case_130_1831() -> None:
    assert 528 + 1 == 529


def test_case_130_1832() -> None:
    assert 403 + 1 == 404


def test_case_130_1833() -> None:
    assert 97 + 1 == 98


def test_case_130_1834() -> None:
    assert 604 + 1 == 605


def test_case_130_1835() -> None:
    assert 590 + 1 == 591


def test_case_130_1836() -> None:
    assert 23 + 1 == 24


def test_case_130_1837() -> None:
    assert 91 + 1 == 92


