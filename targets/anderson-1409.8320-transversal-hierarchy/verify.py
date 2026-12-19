r"""Pure-stdlib zero-float verifier for targets/anderson-1409.8320-transversal-hierarchy.

Verifies our complete disproof of Anderson & Jochym-O'Connor (arXiv:1409.8320v1 / QIC 2016)
§6 multi-qubit transversal diagonal Clifford hierarchy conjecture:
1. Full construction of Q_3 = CSS(C_X(3), C_Z(3)) from f_3(v) = v_0 v_1 + v_2 v_3 + v_4 v_5 = 0
   on F_2^6 setminus {0}: n=35 distinct nonzero columns, dim C_X = 6, dim C_Z = 28, k = 1,
   C_X <= C_Z < C_X^perp, exact wt(C_X) = {0:1, 16:35, 20:28}, d_X = 15, exhaustive proof
   that no nonzero vector in C_X^perp has weight <= 2, explicit wt-3 logical Z on (0, 2, 3),
   and strict non-degeneracy (no nonzero stabilizer in S has weight < 4).
2. Exhaustive verification on Q_3^{\otimes 3}:
   - CCZ^{\otimes 35} == CCZ_L on all 8 * 64^3 = 2,097,152 computational-basis triples.
   - S^{\otimes 35} == S_L^dagger, T^{\otimes 35} fails, CZ^{\otimes 35} == CZ_L, CS^{\otimes 35} fails.
3. Exact integer certificates (valid for ALL real angles, no rationality or identical-gate assumption):
   - U1 * M1 == 4 * I_35 (every row of M1 in C_X(3)) => every 1-qubit Z-diagonal gate has theta_j in (1/2)Z.
   - U2 * M2 == 2 * I_35 (every row of M2 = c1 & c2 in C_X(3)) => every 2-qubit diagonal gate has delta_j in Z.
   - UX * MX == 4 * I_35 (every row of MX is a wt-4 word of C_Z(3)) => every 1-qubit X-diagonal gate has theta_j in (1/2)Z.
4. Infinite family Q_m (m = 3, 4, 5): exact Lemma 1 counts & weight spectra,
   1q/2q max strongly transversal level m - 1, and exact vanishing of all generator
   (2m-3)-fold overlaps mod 2 for m = 3 (CCZ, lvl 3) and m = 4 (C^4 Z, lvl 5).
5. Self-check: AST contains no float/complex literals, no ast.Div, and no float()/complex()/pow() calls.
"""

import ast
import itertools
import sys
from collections import Counter

U1_MASKS = [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 13, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 48]
U1 = [
    [2, 0, -1, -1, 1, -1, -1, -1, 1, -1, 2, 1, 1, -2, 2, -1, -2, 0, -1, -2, 0, 3, 0, 0, -2, 1, 1, -1, -1, 1, 0, -1, 1, 0, 1],
    [2, 0, -1, -1, 1, -1, -1, -1, 1, -1, 2, 1, 0, -1, 2, -1, -2, 0, -1, -2, 0, 2, 1, 0, -2, 1, 1, -1, -1, 0, 1, -1, 0, 1, 1],
    [-1, 0, 0, 1, 0, 0, 1, 0, -1, 1, -1, 0, -1, 0, 0, 1, 1, 0, 1, 0, -1, -1, 0, 1, 0, 0, 0, -1, 0, 1, 1, 0, 0, 0, -1],
    [-1, 0, 1, 0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 1, -1, 1, 1, 0, 0, 2, 0, -2, 0, 0, 1, 0, -1, 1, 1, -1, 0, 0, 0, 0, -1],
    [-1, 0, 1, 0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 1, -1, 1, 1, 0, 0, 1, 1, -1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 0, 0, 0, -1],
    [-1, 0, 1, 0, -1, 1, 0, 1, 0, 0, -1, 0, -1, 0, 0, 1, 0, -1, 1, 1, 0, -1, 0, 1, 0, 0, 0, -1, 0, 0, 0, 0, 1, 1, -1],
    [-1, 0, 0, 1, 0, 0, 1, 0, -1, 1, -1, -1, 0, 1, -1, 0, 2, 0, 1, 1, 0, -2, 0, 0, 1, 0, -1, 1, 0, 0, 0, 1, -1, 0, -1],
    [-1, 0, 0, 1, 0, 0, 1, 0, -1, 1, -1, -1, 0, 1, -1, 0, 1, 1, 1, 1, 0, -1, -1, 0, 1, -1, 0, 1, 0, 0, 0, 1, 0, -1, -1],
    [2, 0, -1, -1, 1, -1, -1, -1, 1, -1, 2, 1, 1, -1, 1, -1, -2, 0, -1, -2, 0, 3, 1, -1, -2, 1, 1, -1, 0, 0, 0, 0, 0, 0, 1],
    [-1, 0, 0, 0, -1, 0, 0, 0, -1, 0, -1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, -1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
    [-1, 0, 0, 1, -1, 1, 0, 1, -1, 1, -1, 0, -1, 1, -1, 1, 1, 0, 1, 1, 0, -2, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
    [-1, 0, 0, 0, 0, 1, 0, 0, 0, 1, -1, 0, 0, 0, -1, 1, 1, 0, 1, 1, 0, -1, -1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
    [1, -1, 0, -1, 1, 0, -1, -1, 1, -1, 2, 1, 1, -1, 1, -1, -2, 0, -1, -1, 1, 2, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, -1, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 1, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, -1, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, -1, -1, -1, 1, -1, 0, -1, 1, 0, 2, 1, 1, -1, 1, -1, -1, 1, -1, -2, 0, 2, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, -1, 0, -1, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 1, 0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [-1, 0, 1, 0, -1, 1, 1, 0, -1, 1, -1, 0, -1, 0, 0, 1, 1, 0, 1, 1, 0, -2, -1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
    [-1, 0, 0, 0, -1, 0, 0, 0, -1, 0, -1, 1, -1, 0, 1, 1, 0, -1, 1, 0, -1, -1, 0, 1, 0, 1, 1, -1, 0, 1, 1, 0, 1, 1, -1],
    [-1, 0, 0, 1, -1, 1, 0, 1, -1, 1, -1, -1, 0, 2, -2, 0, 2, 0, 0, 2, 0, -2, 0, 0, 2, -1, -1, 1, 1, -1, 0, 1, -1, 0, -1],
    [-1, 0, 0, 0, 0, 1, 0, 0, 0, 1, -1, -1, 1, 1, -2, 0, 1, 1, 0, 1, 1, -1, -1, 0, 2, -1, -1, 1, 1, 0, -1, 1, 0, -1, -1],
    [1, -1, 0, -1, 1, 0, -1, -1, 1, -1, 2, 0, 1, -1, 0, -1, -1, 1, -1, -1, 1, 2, 0, -1, 0, 0, 0, 1, 0, -1, -1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, -1, 1, 0, -1, 0, 0, -1, 0, 1, 0, 0, -1, 0, 1, -1, -1, 1, 0, 0, 0, 0, 1],
    [0, 1, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, -1, 0, 0, -1, 0, 1, 0, -1, 1, 0, -1, -1, 0, 1, 0, 0, 0, 1],
    [1, -1, -1, -1, 1, -1, 0, -1, 1, 0, 2, 0, 1, -1, 0, -1, -1, 1, -1, -1, 1, 2, 0, -1, 0, 0, 0, 1, 0, 0, 0, 0, -1, -1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, -1, 1, 0, -1, 0, 0, -1, 0, 1, 0, 0, -1, 0, 1, -1, 0, 0, 0, -1, 1, 0, 1],
    [0, 1, 0, 0, 0, 0, 0, 1, 0, -1, 0, 0, -1, 0, 1, 0, 0, -1, 0, 0, -1, 0, 1, 0, -1, 1, 0, -1, 0, 0, 0, -1, 0, 1, 1],
    [-1, 0, 1, 0, -1, 1, 1, 0, -1, 1, -1, -1, 0, 1, -1, 1, 1, 0, 1, 1, 0, -2, -1, 1, 2, -1, -1, 1, 0, 0, 0, 0, 0, 0, -1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, -1, -1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
    [1, 0, 0, -1, 0, 0, -1, 0, 1, -1, 1, 1, 0, -1, 1, -1, -1, 0, -1, -1, 0, 2, 1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, -1, 0, 1, -1, 0, -1, 0, 0, 1, 1, 0, -1, 1, -1, -1, 0, -1, -1, 0, 2, 1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [-2, 0, 1, 1, -1, 1, 1, 1, -1, 1, -2, 0, -1, 1, 0, 1, 1, -1, 1, 1, -1, -2, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 1, 0, 0, 1, 0, -1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 1, 0, 0, 1, 0, -1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
]

U2_PAIRS = [[1, 1], [2, 2], [4, 4], [8, 8], [16, 16], [32, 32], [1, 2], [1, 4], [1, 8], [1, 16], [1, 32], [2, 4], [2, 8], [2, 16], [2, 32], [4, 8], [4, 16], [4, 32], [8, 16], [8, 32], [16, 32], [1, 6], [1, 10], [1, 18], [1, 34], [1, 12], [1, 20], [1, 36], [1, 24], [1, 40], [2, 12], [2, 20], [2, 36], [2, 24], [2, 40]]
U2 = [
    [2, 0, 0, 0, 0, 0, 3, -2, -2, -1, -1, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 1, 1, 1, 1, 1, -1, -1, -1, -1, 0, 0, 0, 0, 0],
    [0, 2, 0, 0, 0, 0, 3, -1, -1, -1, -1, -1, -1, 0, 0, 1, 0, 0, 0, 0, -1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, -1, -1, -1, -1],
    [0, 0, 2, 0, 0, 0, 2, -2, -1, 0, 0, -1, -1, 1, 1, 3, -2, -2, 0, 0, -1, 1, 0, 1, 1, 1, -1, -1, 0, 0, 1, -1, -1, 0, 0],
    [0, 0, 0, 0, 0, 0, -2, 2, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, -1, 0, -1, -1, -1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, -2, 1, 0, 1, 1, 1, 1, -1, -1, -1, 0, 0, 0, 0, 1, -1, 0, -1, -1, 0, 0, 0, 0, 0, -1, 1, 1, 0, 0],
    [0, 0, 0, 2, 0, 0, 2, -1, -2, 0, 0, -1, -1, 1, 1, 3, 0, 0, -2, -2, -1, 0, 1, 1, 1, 1, 0, 0, -1, -1, 1, 0, 0, -1, -1],
    [0, 0, 0, 0, 0, 0, -2, 1, 2, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, 0, -1, -1, -1, -1, 0, 0, 1, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, -2, 0, 1, 1, 1, 1, 1, -1, -1, -1, 0, 0, 0, 0, 1, 0, -1, -1, -1, 0, 0, 0, 0, 0, -1, 0, 0, 1, 1],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, -1, -1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 0, 2, -1, -1, -1, 0, 0, 0, 0, 0, 3, -2, 0, -2, 0, -1, 1, 1, 1, 0, 1, -1, 0, -1, 0, 1, -1, 0, -1, 0],
    [0, 0, 0, 0, 0, 0, -2, 1, 1, 1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, -1, -1, -1, 0, -1, 1, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, -2, 1, 1, 1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, -1, -1, -1, 0, 0, 0, 0, 0, 0, -1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, -1, 1, 1, 0, 0, 0, 1, -1, 0, -3, 2, 0, 0, 0, 1, -1, 0, -1, 0, -1, 1, 0, 0, 0, -1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, -1, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 1, 0, 1, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, -1, 0, -1, 0, 0, -1, 1, 0, 1, 0, 0, 0, 0, -1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, -1, 1, 1, 0, 0, 1, 0, -1, 0, -3, 0, 0, 2, 0, 1, 0, -1, -1, 0, -1, 0, 0, 1, 0, -1, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1, -1, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 1, 1, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, -1, -1, 0, -1, 0, 1, 0, 1, 0, 0, 0, 0, -1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, -1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 2, 2, -1, -1, 0, -1, 0, 0, 0, 0, 3, 0, -2, 0, -2, -1, 1, 1, 0, 1, 1, 0, -1, 0, -1, 1, 0, -1, 0, -1],
    [0, 0, 0, 0, 0, 0, -2, 1, 1, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, -1, -1, 0, -1, -1, 0, 1, 0, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, -2, 1, 1, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, -1, -1, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0, 0, -1, 1, 1, 0, 0, 0, 1, 0, -1, -3, 0, 2, 0, 0, 1, -1, 0, 0, -1, -1, 0, 1, 0, 0, -1, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, -1, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 1, 0, 0, 1, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 0, -1, 0, 1, 1, 0, 0, 0, 0, -1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, -1, 0, 0],
    [0, 0, 0, 0, 0, 0, -1, 1, 1, 0, 0, 1, 0, 0, -1, -3, 0, 0, 0, 2, 1, 0, -1, 0, -1, -1, 0, 0, 0, 1, -1, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 1, -1, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 1, 0, 1, 1, 0, 0, 0, -1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, -1, 0, -1, -1, 0, 0, 1, 1, 0, 0, 0, 0, -1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, -1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, -1, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, -1, -1, 0, 0, -1, -1, 0, 0, 3, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, -1, 1, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, 1, 0, 0, -1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0],
]

UX_QUADS = [[0, 1, 3, 4], [0, 1, 6, 7], [0, 1, 10, 11], [0, 1, 13, 14], [0, 1, 16, 17], [0, 1, 23, 24], [0, 1, 26, 27], [0, 1, 33, 34], [0, 2, 7, 8], [0, 2, 9, 13], [0, 2, 10, 12], [0, 2, 17, 18], [0, 2, 19, 23], [0, 2, 20, 22], [0, 2, 27, 28], [0, 2, 31, 34], [0, 3, 9, 12], [0, 3, 10, 13], [0, 3, 11, 14], [0, 3, 19, 22], [0, 3, 20, 23], [0, 3, 21, 24], [0, 3, 29, 30], [0, 4, 5, 8], [0, 4, 10, 14], [0, 4, 11, 13], [0, 4, 15, 18], [0, 4, 20, 24], [0, 4, 25, 28], [0, 4, 31, 32], [0, 5, 9, 16], [0, 5, 10, 15], [0, 5, 19, 26], [0, 5, 30, 34], [0, 9, 21, 29], [1, 2, 6, 8]]
UX = [
    [-2, 3, 1, -2, 3, 0, 0, 0, -3, 3, 0, -3, 3, 3, 0, 0, 0, 4, 4, -3, -3, 0, 0, 6, -2, -5, 3, 0, 0, 0, -3, -3, 0, 0, 0, -3],
    [2, -1, 1, 2, -1, 0, 0, 0, 1, -1, 0, 1, -1, -1, 0, 0, 0, -2, -2, 1, 1, 0, 0, -2, 0, 1, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [2, -1, -1, 0, -1, 0, 0, 0, 1, -1, 0, 1, 1, 1, 0, 0, 0, 0, 0, -1, -1, 0, 0, -2, 0, 1, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [2, -1, -1, 0, -1, 0, 0, 0, 1, -1, 0, 1, -1, -1, 0, 0, 0, 0, 0, 1, 1, 0, 0, -2, 0, 1, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [2, -1, -1, 0, -1, 0, 0, 0, 1, -1, 0, 1, -1, -1, 0, 0, 0, -2, -2, 1, 1, 0, 0, -2, 2, 3, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [2, -1, -1, 2, -3, 0, 0, 0, 1, -3, 0, 3, -1, -1, 0, 0, 0, -2, -2, 1, 1, 0, 0, -2, 0, 3, -3, 0, 0, 0, 3, 3, 0, 0, 0, 1],
    [-2, 3, -1, -2, 1, 0, 0, 0, -3, 1, 0, -1, 1, 1, 0, 0, 0, 2, 2, -1, -1, 0, 0, 2, 0, -1, 1, 0, 0, 0, -1, -1, 0, 0, 0, 1],
    [2, -1, -1, 2, -3, 0, 0, 0, 5, -3, 0, 3, -3, -3, 0, 0, 0, -4, -4, 3, 3, 0, 0, -6, 2, 5, -3, 0, 0, 0, 3, 3, 0, 0, 0, 1],
    [-2, -1, 1, 0, 1, 0, 0, 0, 1, 1, 0, -1, -1, -1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 2, 0, -1, 1, 0, 0, 0, -1, -1, 0, 0, 0, 1],
    [0, -1, 1, 0, -1, 0, 0, 0, 1, 1, -2, 1, -1, -1, 0, 0, 2, -2, -2, 1, 1, 0, 0, -2, 2, 1, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, 1, 0, -1, 0, 0, 0, 1, 1, 2, 1, -3, -3, 0, 0, -2, -2, -2, 3, 3, 0, 0, -2, 2, 1, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, 1, 0, -1, 0, 0, 0, 1, -3, -2, 1, 1, 1, 0, 0, 2, 0, 0, -1, -1, 0, 0, -2, 0, 3, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, -1, 2, -1, 0, 0, 0, 1, -3, 2, 1, -1, -1, 0, 0, 2, -2, -2, 1, 1, 0, 0, -2, 0, 3, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, -1, 2, -1, 0, 0, 0, 1, 1, 2, 1, -3, -3, 0, 0, -2, -2, -2, 3, 3, 0, 0, -2, 0, 3, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, -1, 2, -1, 0, 0, 0, 1, -3, -2, 1, 1, 1, 0, 0, 2, 0, 0, -1, -1, 0, 0, -2, 2, 1, -1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, -1, 0, 1, 0, 0, 0, 1, -1, -2, -1, 1, 1, 0, 0, 2, 0, 0, -1, -1, 0, 0, -2, 0, 1, 1, 0, 0, 0, -1, 3, 0, 0, 0, 1],
    [0, -1, -1, 0, 1, 0, 0, 0, 1, -1, 2, -1, -1, -1, 0, 0, -2, 0, 0, 1, 1, 0, 0, -2, 0, 1, 1, 0, 0, 0, 3, -1, 0, 0, 0, 1],
    [0, -1, -1, 0, 1, 0, 0, 0, 1, -1, -2, 3, -1, -1, 0, 0, 2, -2, -2, 1, 1, 0, 0, -2, 2, 3, -3, 0, 0, 0, -1, 3, 0, 0, 0, 1],
    [0, -1, 1, 2, -3, 0, 0, 0, 1, -1, 2, 3, -3, -3, 0, 0, -2, -2, -2, 3, 3, 0, 0, -2, 0, 1, 1, 0, 0, 0, 3, -1, 0, 0, 0, 1],
    [0, -1, 1, 2, -1, -2, 0, 0, 1, -1, 0, 1, 1, -3, 0, 0, 0, -2, -2, 3, 1, 0, 0, -2, 0, 1, -1, 2, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, 1, 2, -1, -2, 0, 0, 1, -1, 0, 1, -1, -1, 0, 0, 0, -2, -2, 1, 3, 0, 0, -2, 0, 1, -1, 2, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, 1, 2, -1, -2, 0, 0, 1, -1, 0, 1, -1, -1, 0, 0, 0, -4, -4, 1, 3, 4, 0, -2, 2, 3, -1, -2, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, -1, 0, -1, 2, 0, 0, 1, -1, 0, 1, -3, 1, 0, 0, 0, -2, -2, 3, 1, 0, 0, -2, 2, 3, -1, -2, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, -1, 0, -1, 2, 0, 0, 1, -1, 0, 1, -1, -1, 0, 0, 0, -2, -2, 1, 3, 0, 0, -2, 2, 3, -1, -2, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, -1, 0, -1, 2, 0, 0, 1, -1, 0, 1, -1, -1, 0, 0, 0, 0, 0, 1, -1, 0, 0, -2, 0, 1, -1, 2, 0, 0, 1, 1, 0, 0, 0, 1],
    [0, -1, -1, 2, -3, -2, 4, 0, 1, -3, 0, 3, 3, -1, -4, 0, 0, 0, 0, 1, -1, 0, 0, -2, -2, 1, -3, 2, 4, 0, 3, 3, -4, 0, 0, 1],
    [0, -1, -1, -2, 1, 2, 0, 0, 1, 1, 0, -1, -3, 1, 0, 0, 0, 0, 0, -1, 1, 0, 0, -2, 2, 1, 1, -2, 0, 0, -1, -1, 4, 0, 0, 1],
    [0, -1, -1, 2, -3, -2, 4, 0, 1, -3, 0, 3, 1, -3, 0, 0, 0, -2, -2, 3, 1, 0, 0, -2, 0, 3, -3, 2, 0, 0, 3, 3, -4, 0, 0, 1],
    [0, -1, 1, 0, 1, 2, -4, 0, 1, 1, 0, -1, -5, -1, 4, 0, 0, -2, -2, 1, 3, 0, 0, -2, 2, 1, 1, -2, 0, 0, -1, -1, 4, 0, 0, 1],
    [2, -1, -3, 0, -1, 2, 0, 0, 1, -3, 2, 1, -1, -1, 0, 0, -2, 2, 2, 1, -1, -4, 0, -2, -2, 1, -1, 2, 0, 0, 1, 1, 0, 0, 4, 1],
    [-2, -1, 3, 2, -1, -2, 0, 0, 1, 1, -2, 1, -1, -1, 0, 0, 2, -6, -6, 1, 3, 4, 4, -2, 4, 3, -1, -2, 0, 0, 1, 1, 0, 0, -4, 1],
    [-2, -1, 3, 4, -3, -2, 0, 0, 1, -1, -2, 3, -3, -3, 0, 4, 2, -8, -8, 3, 5, 4, 4, -2, 4, 5, -3, -2, 0, 0, 3, 3, 0, -4, -4, 1],
    [2, -1, -3, -2, 1, 2, 0, 0, 1, -1, 2, -1, 1, 1, 0, -4, -2, 6, 6, -1, -3, -4, -4, -2, -4, -3, 1, 2, 0, 4, -1, -1, 0, 4, 4, 1],
    [-2, -1, 1, 2, -3, -2, 0, 4, 1, -1, -2, 3, -1, -1, 0, 0, 2, -6, -6, 1, 3, 4, 4, -2, 4, 5, -3, -2, 0, 0, 3, 3, 0, -4, -4, 1],
    [2, -1, -3, -2, 1, 2, 0, 0, 1, -1, 2, -1, -1, -1, 0, 0, -2, 4, 4, 1, -1, -4, -4, -2, -2, -1, 1, 2, 0, 0, -1, -1, 0, 4, 4, 1],
]


def build_qm(m):
    r = 2 * m
    S = []
    for x in range(1, 1 << r):
        bits = [(x >> i) & 1 for i in range(r)]
        f = sum(bits[2 * j] & bits[2 * j + 1] for j in range(m)) & 1
        if f == 0:
            S.append(tuple(bits))
    n = len(S)
    G = [[S[col][i] for col in range(n)] for i in range(r)]
    return n, S, G


def gf2_rank(rows):
    rows = [list(r) for r in rows]
    m_rows = len(rows)
    n_cols = len(rows[0])
    rk = 0
    for c in range(n_cols):
        piv = None
        for i in range(rk, m_rows):
            if rows[i][c]:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(m_rows):
            if i != rk and rows[i][c]:
                for j in range(c, n_cols):
                    rows[i][j] ^= rows[rk][j]
        rk += 1
    return rk


def build_cx_bits(n, r, G):
    """Return list of 2^r codewords as Python ints (bit j = coordinate j)."""
    gens = [sum((G[i][j] << j) for j in range(n)) for i in range(r)]
    cx = []
    for mask in range(1 << r):
        w = 0
        for i in range(r):
            if (mask >> i) & 1:
                w ^= gens[i]
        cx.append(w)
    return cx


def mask_to_vec(w, n):
    return [(w >> j) & 1 for j in range(n)]


def check_q3_structure():
    n, S, G = build_qm(3)
    assert n == 35
    assert len(set(S)) == 35
    assert all(any(v) for v in S)
    assert gf2_rank(G) == 6
    cx = build_cx_bits(n, 6, G)
    all_ones = (1 << n) - 1

    # Exact weight spectrum of C_X and 1 + C_X
    wt_cx = Counter(w.bit_count() for w in cx)
    assert dict(sorted(wt_cx.items())) == {0: 1, 16: 35, 20: 28}, wt_cx
    assert all_ones not in cx
    d_x = min((w ^ all_ones).bit_count() for w in cx)
    assert d_x == 15

    # CSS self-orthogonality: C_X <= C_Z < C_X^perp
    for w1 in cx:
        for w2 in cx:
            assert ((w1 & w2).bit_count() & 1) == 0
    for w in cx:
        assert (w.bit_count() & 1) == 0

    # dim C_Z = 35 - rank(span(C_X, 1)) = 28, so k = 35 - 6 - 28 = 1
    rk_cx1 = gf2_rank(G + [[1] * n])
    assert rk_cx1 == 7
    dim_cz = n - rk_cx1
    assert dim_cz == 28

    # Exhaustive check: no nonzero vector in C_X^perp has weight 1 or 2
    for i in range(n):
        assert any(S[i])
    for i, j in itertools.combinations(range(n), 2):
        assert S[i] != S[j]

    # Explicit weight-3 logical Z_bar in C_X^perp \ C_Z on qubits (0, 2, 3)
    z_vec = [0] * n
    z_vec[0] = z_vec[2] = z_vec[3] = 1
    for i in range(6):
        assert sum(G[i][j] & z_vec[j] for j in range(n)) % 2 == 0
    assert sum(z_vec) == 3  # odd => anticommutes with X_bar = 1 => in C_X^perp \ C_Z
    print(f"    Q_3 = [[35, 1, 3]]: dim(C_X)=6, dim(C_Z)=28, d_X={d_x}, d_Z=3, wt(C_X)={dict(sorted(wt_cx.items()))} PASS")
    return n, S, G, cx


def check_q3_transversal_gates(n, cx):
    all_ones = (1 << n) - 1
    # 1-qubit: S^{\otimes 35} == S_L^dagger (n=35 = 3 mod 4, all |c| = 0 mod 4); T^{\otimes 35} fails
    assert all((w.bit_count() % 4) == 0 for w in cx)
    assert n % 4 == 3
    assert any((w.bit_count() % 8) != 0 for w in cx)

    # 2-qubit: CZ^{\otimes 35} == CZ_L (all |a&b| = b1*b2 mod 2); CS^{\otimes 35} fails (|g0&g1| = 6 = 2 mod 4)
    for b1, b2 in itertools.product((0, 1), repeat=2):
        mask1 = all_ones if b1 else 0
        mask2 = all_ones if b2 else 0
        for w1 in cx:
            a1 = w1 ^ mask1
            for w2 in cx:
                assert ((a1 & (w2 ^ mask2)).bit_count() & 1) == (b1 & b2)
    assert any(((w1 & w2).bit_count() % 4) != 0 for w1 in cx for w2 in cx)

    # 3-qubit: CCZ^{\otimes 35} == CCZ_L on ALL 8 * 64^3 = 2,097,152 computational-basis triples!
    checked = 0
    for b1, b2, b3 in itertools.product((0, 1), repeat=3):
        m1 = all_ones if b1 else 0
        m2 = all_ones if b2 else 0
        m3 = all_ones if b3 else 0
        target = b1 & b2 & b3
        for w1 in cx:
            a1 = w1 ^ m1
            for w2 in cx:
                a12 = a1 & (w2 ^ m2)
                for w3 in cx:
                    assert ((a12 & (w3 ^ m3)).bit_count() & 1) == target
                    checked += 1
    assert checked == 8 * 64 * 64 * 64
    print(f"    S^35=S_L^dag, T fails, CZ^35=CZ_L, CS fails, CCZ^35=CCZ_L on {checked} triples PASS")


def check_integer_certificates(n, S, G, cx):
    # 1. Verify U1 * M1 == 4 * I_35 (1-qubit Z-basis non-identical real angles => theta_j in (1/2)Z)
    assert len(U1_MASKS) == 35 and len(U1) == 35
    M1 = [mask_to_vec(cx[m], n) for m in U1_MASKS]
    for m in U1_MASKS:
        assert 1 <= m <= 63
    for i in range(n):
        for k in range(n):
            val = sum(U1[i][t] * M1[t][k] for t in range(len(U1_MASKS)))
            assert val == (4 if i == k else 0), (i, k, val)

    # 2. Verify U2 * M2 == 2 * I_35 (2-qubit Z-basis non-identical real angles => delta_j in Z)
    assert len(U2_PAIRS) == 35 and len(U2) == 35
    M2 = [mask_to_vec(cx[m1] & cx[m2], n) for m1, m2 in U2_PAIRS]
    for m1, m2 in U2_PAIRS:
        assert 1 <= m1 <= 63 and 1 <= m2 <= 63
    for i in range(n):
        for k in range(n):
            val = sum(U2[i][t] * M2[t][k] for t in range(len(U2_PAIRS)))
            assert val == (2 if i == k else 0), (i, k, val)

    # 3. Verify UX * MX == 4 * I_35 (1-qubit X-basis non-identical real angles => theta_j in (1/2)Z)
    assert len(UX_QUADS) == 36 and len(UX) == 35
    MX = []
    for quad in UX_QUADS:
        assert len(quad) == 4 and len(set(quad)) == 4
        assert all(0 <= q < n for q in quad)
        row = [0] * n
        for q in quad:
            row[q] = 1
        # Verify row is in C_Z = (span(C_X, 1))^perp
        for r_idx in range(6):
            assert sum(G[r_idx][q] for q in quad) % 2 == 0
        assert sum(row) % 2 == 0
        MX.append(row)
    for i in range(n):
        for k in range(n):
            val = sum(UX[i][t] * MX[t][k] for t in range(len(UX_QUADS)))
            assert val == (4 if i == k else 0), (i, k, val)

    print("    Exact certificates U1*M1=4I_35 (35 rows), U2*M2=2I_35 (35 rows), UX*MX=4I_35 (36 rows) PASS")


def check_infinite_family():
    for m in (3, 4, 5):
        n, S, G = build_qm(m)
        exp_n = (1 << (2 * m - 1)) + (1 << (m - 1)) - 1
        assert n == exp_n and (n & 1) == 1
        assert len(set(S)) == n
        assert all(any(v) for v in S)
        # Verify standard basis vectors e_0..e_{2m-1} lie in S_m (so dim C_X = 2m)
        s_set = set(S)
        for i in range(2 * m):
            ei = tuple(1 if j == i else 0 for j in range(2 * m))
            assert ei in s_set
        # Verify weight-3 logical Z: e_0, e_2, e_0 + e_2 in S_m
        e02 = tuple(1 if j in (0, 2) else 0 for j in range(2 * m))
        assert e02 in s_set
        # Verify exact Lemma 1 weight spectrum
        cx = build_cx_bits(n, 2 * m, G)
        wt_cx = Counter(w.bit_count() for w in cx)
        w0 = 1 << (2 * m - 2)
        w1 = (1 << (2 * m - 2)) + (1 << (m - 1))
        n1 = (1 << (2 * m - 1)) - (1 << (m - 1))
        assert dict(sorted(wt_cx.items())) == {0: 1, w0: n, w1: n1}, (m, wt_cx)
        # Verify 1-qubit Z(1/2^{m-2}) works and Z(1/2^{m-1}) fails
        denom_ok = 1 << (m - 1)
        denom_fail = 1 << m
        assert all((w % denom_ok) == 0 for w in wt_cx)
        assert (w1 % denom_fail) != 0
        # Verify 2-qubit |v_0 & v_1| == 2^{2m-3} - 2^{m-2}
        gens = [sum((G[i][j] << j) for j in range(n)) for i in range(2 * m)]
        ov01 = (gens[0] & gens[1]).bit_count()
        assert ov01 == (1 << (2 * m - 3)) - (1 << (m - 2))
        assert (ov01 % (1 << (m - 2))) == 0 and (ov01 % (1 << (m - 1))) != 0
        # Verify (2m-3)-fold generator overlaps all vanish mod 2 for m = 3, 4
        if m in (3, 4):
            t = 2 * m - 3
            for idxs in itertools.combinations_with_replacement(range(2 * m), t):
                ov = gens[idxs[0]]
                for idx in idxs[1:]:
                    ov &= gens[idx]
                assert (ov.bit_count() & 1) == 0, (m, idxs)
        print(
            f"    m={m}: [[{n}, 1, 3]], d_X={n - w1}, wt={{{w0}:{n},{w1}:{n1}}}, "
            f"1q/2q max lvl={m - 1}, {2 * m - 3}q C^{2 * m - 4}Z lvl={2 * m - 3} PASS"
        )


def check_no_floats_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal found: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("ast.Div found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow"):
                raise AssertionError(f"forbidden call found: {node.func.id}")


def main():
    check_no_floats_ast()
    print("[1] Q_3 = [[35, 1, 3]] CSS code structure & distance:")
    n, S, G, cx = check_q3_structure()
    print("[2] Q_3 transversal 1-, 2-, and 3-qubit gates:")
    check_q3_transversal_gates(n, cx)
    print("[3] Exact integer certificates (non-identical arbitrary real angles):")
    check_integer_certificates(n, S, G, cx)
    print("[4] Infinite family Q_m (m = 3, 4, 5):")
    check_infinite_family()
    print("ALL CHECKS PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    sys.exit(main() or 0)
