# cec2017.basic
# Author: Duncan Tilley
# Basic function definitions

from typing import Optional
import numpy as np


def bent_cigar(x: np.ndarray) -> np.ndarray:
    pass


def sum_diff_pow(x: np.ndarray) -> np.ndarray:
    pass


def zakharov(x: np.ndarray) -> np.ndarray:
    # NOTE: the i+1 term is not in the CEC function definitions, but is in the
    # code and in any definition you find online
    pass


def rosenbrock(x: np.ndarray) -> np.ndarray:
    pass


def rastrigin(x: np.ndarray) -> np.ndarray:
    # NOTE: the 0.0512 shrinking is omitted in the problem definitions but is
    # present in the provided code
    pass


def expanded_schaffers_f6(x: np.ndarray) -> np.ndarray:
    pass


def lunacek_bi_rastrigin(
    x: np.ndarray,
    shift: Optional[np.ndarray] = None,
    rotation: Optional[np.ndarray] = None,
) -> np.ndarray:
    # a special case; we need the shift vector and rotation matrix
    pass


def non_cont_rastrigin(
    x: np.ndarray,
    shift: Optional[np.ndarray] = None,
    rotation: Optional[np.ndarray] = None,
) -> np.ndarray:
    # a special case; we need the shift vector and rotation matrix
    pass


def levy(x: np.ndarray) -> np.ndarray:
    # NOTE: the function definitions state to scale by 5.12/100, but the code
    # doesn't do this, and the example graph in the definitions correspond to
    # the version without scaling
    # x = 0.0512 * x
    pass


def modified_schwefel(x: np.ndarray) -> np.ndarray:
    pass


def high_conditioned_elliptic(x: np.ndarray) -> np.ndarray:
    pass


def discus(x: np.ndarray) -> np.ndarray:
    pass


def ackley(x: np.ndarray) -> np.ndarray:
    pass


def weierstrass(x: np.ndarray) -> np.ndarray:
    pass


def griewank(x: np.ndarray) -> np.ndarray:
    pass


def katsuura(x: np.ndarray) -> np.ndarray:
    pass


def happy_cat(x: np.ndarray) -> np.ndarray:
    pass


def h_g_bat(x: np.ndarray) -> np.ndarray:
    pass


def expanded_griewanks_plus_rosenbrock(x: np.ndarray) -> np.ndarray:
    pass


def schaffers_f7(x: np.ndarray) -> np.ndarray:
    pass


all_functions = [
    bent_cigar,
    sum_diff_pow,
    zakharov,
    rosenbrock,
    rastrigin,
    expanded_schaffers_f6,
    lunacek_bi_rastrigin,
    non_cont_rastrigin,
    levy,
    modified_schwefel,
    high_conditioned_elliptic,
    discus,
    ackley,
    weierstrass,
    griewank,
    katsuura,
    happy_cat,
    h_g_bat,
    expanded_griewanks_plus_rosenbrock,
    schaffers_f7
]
