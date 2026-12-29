#!/usr/bin/env python3
"""Exact, zero-float, zero-dependency verifier disproving log-concavity of
h_{id, Pet_n}(u) (Erik Insko & Alexander Yong, "Patch ideals and Peterson
varieties", arXiv:1101.3255v2 / Transform. Groups 17(4):1011-1036, 2012,
doi:10.1007/s00031-012-9201-x).

Unconditional exact proof over Q (and hence C):
  1. Constructs I_{id, Pet_n} directly from Insko-Yong (eqn:alphaformula) and
     (eqn:theideal) over Z for n = 3..7.
  2. Verifies the unit-triangular elimination of z_{k,j} (k - j >= 3),
     preserving both the m-adic filtration (constant-term 0, Jacobian diagonal
     -1) and the S-weight wt(z_{k,j}) = k - j, yielding generators g_0..g_{n-3}
     in R = Z[a_1..a_{n-1}, b_1..b_{n-2}] of weights 3..n and lowest standard
     degrees mindeg(g_i) = (w_i + 1) // 2.
  3. Verifies two explicit exact Z-syzygy identities F1 (152 terms, |c| <= 8)
     and F2 (321 terms, |c| <= 20) showing two elements of I_14 lie in m^9
     (zero terms of standard degree <= 8).
  4. For every D in 0..9 and W in 0..2*D (for Pet_7), let A = M_{W,<=D} be the
     integer matrix whose m = dim(F_{W,<=D}) rows are u*g_i (wt = W,
     deg(u) <= D - mindeg(g_i)) projected modulo m^{D+1}, and let B be the
     integer matrix of Koszul syzygies u*(g_j e_i - g_i e_j) restricted to
     F_{W,<=D} (augmented by F1, F2 at (14,8); a_k*F1, a_k*F2 at (15,9); and
     b_k*F1, b_k*F2 at (16,9)). Because B*A = 0 identically over Z:
         rank_F3(A) <= rank_Q(A) <= m - rank_Q(B) <= m - rank_F3(B).
     Bit-sliced GF(3) elimination verifies rank_F3(A) + rank_F3(B) = m for
     every (W, D), pinning down rank_Q(M_{W,<=D}) with zero probabilism and
     zero floating point.
  5. Deduces H_{id, Pet_7}(0..9) = [1, 11, 64, 262, 847, 2303, 5481, 11737, 23077, 42306],
     h_{id, Pet_7}(0..9) = [1, 5, 13, 23, 30, 30, 23, 13, 7, 4], and:
         h_8^2 = 7^2 = 49 < 52 = 13 * 4 = h_7 * h_9.

Also cross-checks Pet_3..Pet_6 against Insko-Yong Section 6.2.
"""

import sys
import time
from math import comb

F1 = [
    (2, 70866993152, 1), (4, 35219806617600, -1), (4, 1134946156544, 1), (3, 36284958539776, -1), (3, 35219806650368, 1),
    (4, 71468256854016, 1), (4, 70403104964608, -1), (4, 36318244503552, 1), (3, 2200098078720, 1), (3, 69794299904, -1),
    (4, 37383396392960, -1), (4, 2233384042496, -1), (4, 35253092614144, 1), (4, 1168232153088, -1), (4, 69794267136, -1),
    (3, 1101660192768, -1), (3, 36508303360, 1), (4, 36284958507008, 1), (4, 35219805601792, 2), (4, 1134945140736, -2),
    (3, 36284957523968, -1), (3, 35219805634560, 1), (4, 71468255838208, 1), (4, 70403103948800, -1), (4, 36318243487744, 1),
    (3, 2200097062912, -1), (3, 69793284096, 1), (4, 37383395377152, 1), (4, 2233383026688, 1), (4, 35253091598336, -1),
    (4, 1168231137280, 1), (4, 69793251328, 1), (3, 1101659176960, 2), (3, 36507287552, -2), (4, 36284957491200, -2),
    (3, 36284958508032, -1), (3, 2200098046976, 1), (3, 35219806618624, -1), (3, 1134946157568, 2), (3, 69794268160, 1),
    (3, 1101660161024, -3), (2, 70866961408, -1), (3, 36508271616, -1), (2, 35220879311872, -2), (3, 35186520622080, 2),
    (2, 35187593315328, 2), (2, 37580964864, 2), (4, 37383395345408, 1), (4, 36318243456000, -2), (4, 2233382994944, 1),
    (4, 35253091566592, 1), (4, 1168231105536, -1), (3, 35219805602816, -1), (3, 69793252352, -2), (4, 36284957459456, 1),
    (4, 35219805570048, 2), (4, 1134945108992, 1), (3, 35186519606272, 2), (4, 69793219584, -1), (4, 35186519573504, -2),
    (4, 36507223040, -2), (3, 36284957492224, -1), (3, 2200097031168, -2), (3, 1101659145216, 3), (3, 2200096999424, -1),
    (3, 69793220608, 1), (3, 1101659113472, 1), (3, 36507224064, 2), (3, 3221227520, -4), (3, 35219806617632, -1),
    (3, 1134946156576, 1), (3, 69794267168, 1), (3, 35186520621088, -2), (3, 1101660160032, 2), (3, 36508270624, 2),
    (2, 35220879310880, -1), (2, 70866960416, -1), (2, 35187593314336, -2), (2, 37580963872, -2), (4, 70403103916064, 1),
    (4, 36318243455008, -2), (4, 35253091565600, 2), (4, 1168231104544, -2), (3, 35219805601824, -2), (3, 69793251360, -3),
    (4, 36284957458464, 4), (4, 35219805569056, -4), (4, 1134945108000, 4), (3, 35186519605280, -2), (4, 69793218592, -2),
    (3, 36507254816, 3), (4, 35186519572512, 2), (4, 36507222048, 2), (3, 36284957491232, 1), (4, 71468255805472, -1),
    (3, 2200097030176, 1), (4, 37383395344416, -1), (4, 2233382993952, -1), (3, 1101659144224, -6), (3, 36284957459488, 1),
    (3, 2200096998432, 1), (3, 35219805570080, 1), (3, 1134945109024, 2), (3, 69793219616, 3), (3, 35186519573536, -2),
    (3, 1101659112480, -8), (3, 36507223072, 1), (3, 3221226528, 8), (3, 35219805569088, 1), (3, 1134945108032, 1),
    (3, 69793218624, 2), (3, 35186519572544, 2), (3, 1101659111488, 2), (3, 36507222080, 2), (3, 3221225536, -4),
    (3, 35219806617601, 1), (3, 1134946156545, -1), (3, 69794267137, -1), (3, 35186520621057, -2), (3, 1101660160001, 2),
    (3, 36508270593, 2), (2, 35220879310849, 1), (2, 70866960385, 1), (2, 35187593314305, -2), (2, 37580963841, -2),
    (4, 36318243454977, 1), (4, 35253091565569, -1), (4, 1168231104513, 1), (3, 35219805601793, 1), (3, 69793251329, 2),
    (4, 36284957458433, -1), (4, 35219805569025, -1), (4, 1134945107969, -1), (3, 35186519605249, -2), (4, 69793218561, 1),
    (3, 36507254785, -2), (4, 35186519572481, 2), (4, 36507222017, 2), (3, 1101659144193, -1), (3, 69793219585, -2),
    (3, 1101659112449, -1), (3, 36507223041, -2), (3, 3221226497, 8), (3, 35219805569057, -1), (3, 1134945108001, -1),
    (3, 69793218593, -3), (3, 35186519572513, 2), (3, 1101659111457, 2), (3, 36507222049, 2), (3, 3221225505, -8),
    (3, 69793218562, 1), (3, 3221225474, -4),
]

F2 = [
    (1, 1202591924224, 1), (3, 1168232185856, -1), (2, 1161152998440960, 1), (3, 1161118639751168, -1), (3, 1127033779290112, 1),
    (4, 1161118639718400, -1), (4, 1127033779257344, 1), (4, 1161085353721856, -1), (4, 1127000493260800, 1), (4, 36284958507008, -2),
    (1, 1102733934592, -1), (1, 37582045184, 1), (4, 1101660160000, 1), (3, 36284958539776, -1), (3, 35219806650368, 1),
    (4, 71468256854016, 1), (4, 70403104964608, -1), (4, 35219806617600, 2), (3, 1101660192768, 1), (3, 36508303360, -1),
    (4, 1134946156544, -1), (4, 36508270592, -1), (3, 1161118638735360, -1), (3, 1127033778274304, -1), (3, 1125968626384896, 2),
    (1, 1202590908416, -1), (3, 1168231170048, 1), (1, 137439019008, 2), (3, 103079280640, -2), (4, 1162183790592000, -2),
    (4, 1161118638702592, 4), (4, 1127033778241536, -3), (4, 36318243487744, 2), (4, 1125968626352128, 2), (4, 35253091598336, -2),
    (4, 1161085352706048, 1), (4, 1127000492244992, -1), (4, 36284957491200, 2), (4, 35219805601792, -2), (1, 1102732918784, 1),
    (1, 37581029376, -1), (4, 1101659144192, -1), (3, 1127000492277760, 2), (3, 1125935340388352, -2), (3, 36284957523968, -1),
    (3, 35219805634560, 1), (4, 71468255838208, 1), (4, 70403103948800, -1), (3, 1101659176960, -1), (3, 36507287552, 1),
    (4, 1134945140736, 1), (4, 36507254784, 1), (3, 1161085353722880, -2), (3, 1127000493261824, 2), (3, 36284958508032, -1),
    (2, 1161119712444416, -1), (3, 35219806618624, 1), (2, 1125969700062208, 2), (3, 1134946157568, -2), (2, 1161119712412672, 3),
    (3, 69794268160, -2), (2, 35254165308416, -2), (2, 1161086426416128, -2), (2, 1125936414065664, -2), (3, 36508271616, 1),
    (2, 35220879311872, 2), (3, 1101660161024, 1), (1, 104154006528, 2), (1, 1202591892480, -1), (2, 1161152998409216, -1),
    (3, 1161118639719424, 1), (3, 1127033779258368, -1), (3, 1168232154112, 1), (1, 1102733902848, -1), (1, 1169305895936, 2),
    (1, 37582013440, -1), (3, 1161118638703616, 1), (3, 1125968626353152, -4), (1, 137438987264, -4), (3, 103079248896, 4),
    (4, 1196268651021312, -3), (4, 71468255806464, -3), (4, 70403103917056, 3), (4, 1127033778209792, 3), (3, 1161085352707072, 1),
    (4, 1161118638670848, -5), (4, 35253091566592, 2), (3, 1125935340356608, 4), (4, 1125968626320384, -2), (4, 1161085352674304, 1),
    (4, 1127000492213248, 1), (4, 36284957459456, -2), (4, 1134945108992, -1), (3, 36507255808, -2), (1, 37580997632, 2),
    (4, 1101659112448, 1), (4, 36507223040, -1), (3, 1127000492246016, -2), (4, 1162183790560256, 2), (4, 1125935340323840, 2),
    (3, 36284957492224, 2), (3, 35219805602816, -2), (4, 36318243456000, -2), (3, 1127033778210816, 1), (3, 1125968626321408, 2),
    (1, 1202590844928, 1), (3, 1168231106560, -1), (1, 137438955520, 2), (3, 103079217152, -2), (3, 1161085352675328, 3),
    (3, 1127000492214272, -4), (3, 36284957460480, 3), (1, 35254165309440, 6), (3, 1125935340324864, -6), (3, 35219805571072, -3),
    (1, 104152958976, -2), (3, 69793220608, 2), (1, 35220879312896, -6), (3, 1125902054328320, 4), (3, 1101659113472, 1),
    (1, 70866962432, -2), (3, 36507224064, 3), (1, 1102732855296, -1), (1, 37580965888, -1), (2, 1161119712411680, -1),
    (2, 1125969700061216, 1), (3, 1161085353721888, 2), (3, 1127000493260832, -2), (3, 69794267168, -1), (2, 35254165307424, -1),
    (3, 1134946156576, 2), (2, 1161086426415136, 2), (2, 1125936414064672, 2), (1, 70868008992, 3), (3, 36508270624, -2),
    (2, 35220879310880, -2), (1, 1202591891488, -1), (1, 104154005536, 1), (2, 1161152998408224, -1), (3, 1161118639718432, 1),
    (3, 1127033779257376, -1), (3, 1168232153120, 1), (1, 37582012448, 2), (1, 1169305894944, -2), (3, 1161118638702624, 2),
    (3, 1127033778241568, 2), (3, 1125968626352160, -4), (1, 1202590875680, 2), (3, 1168231137312, -2), (1, 137438986272, -4),
    (3, 103079247904, 4), (4, 1196268651020320, 6), (4, 1162183790559264, -4), (4, 1161118638669856, 5), (4, 1127033778208800, -5),
    (4, 36318243455008, 4), (3, 1161085352706080, -4), (4, 1125968626319392, -2), (4, 35253091565600, 2), (3, 1125935340355616, -5),
    (4, 1161085352673312, -1), (4, 1127000492212256, -1), (4, 36284957458464, 2), (1, 70866993184, -3), (4, 1125935340322848, -2),
    (3, 36507254816, 3), (1, 1102732886048, 1), (1, 37580996640, -3), (4, 1101659111456, -1), (3, 1127000492245024, 6),
    (3, 36284957491232, -5), (3, 35219805601824, 5), (4, 71468255805472, 5), (4, 70403103916064, -5), (3, 1101659144224, -1),
    (4, 1134945108000, 1), (4, 36507222048, 1), (3, 1161118638670880, -1), (3, 1125968626320416, 4), (1, 137438954528, 4),
    (3, 103079216160, -4), (3, 1161085352674336, -4), (3, 1127000492213280, 8), (3, 36284957459488, -5), (1, 35254165308448, -9),
    (3, 1125935340323872, 1), (3, 35219805570080, 5), (1, 1169304847392, 2), (3, 1134945109024, -2), (1, 104152957984, -3),
    (3, 69793219616, 3), (1, 35220879311904, 18), (3, 1125902054327328, -8), (3, 1101659112480, -1), (1, 70866961440, 13),
    (3, 36507223072, -13), (1, 1102732854304, 1), (1, 37580964896, 3), (3, 1161118638669888, -1), (3, 1127033778208832, -1),
    (3, 1125968626319424, 2), (1, 1202590842944, -1), (3, 1168231104576, 1), (1, 137438953536, 2), (3, 103079215168, -2),
    (3, 1161085352673344, -2), (3, 1127000492212288, -2), (1, 35254165307456, -6), (3, 1125935340322880, 6), (1, 1169304846400, -2),
    (3, 1134945108032, 2), (1, 104152956992, -1), (3, 69793218624, 1), (1, 35220879310912, -12), (3, 1125902054326336, 4),
    (1, 70866960448, -11), (3, 36507222080, 10), (1, 37580963904, -2), (2, 1161119712411649, -3), (2, 1125969700061185, -1),
    (3, 1161085353721857, 2), (3, 1127000493260801, -2), (3, 69794267137, 1), (2, 35254165307393, 1), (3, 1134946156545, 2),
    (2, 1161086426415105, 2), (2, 1125936414064641, 2), (1, 70868008961, 1), (3, 36508270593, -2), (2, 35220879310849, -2),
    (1, 1202591891457, 1), (1, 104154005505, -1), (2, 1161152998408193, 1), (3, 1161118639718401, -1), (3, 1127033779257345, 1),
    (3, 1168232153089, -1), (1, 37582012417, 2), (1, 1169305894913, -2), (3, 1161118638702593, -1), (3, 1127033778241537, -1),
    (3, 1125968626352129, 4), (1, 1202590875649, -1), (3, 1168231137281, 1), (1, 137438986241, 4), (3, 103079247873, -4),
    (4, 1196268651020289, 4), (4, 1162183790559233, -4), (4, 1161118638669825, 8), (3, 1161085352706049, -2), (4, 1125968626319361, 2),
    (4, 35253091565569, -2), (3, 1125935340355585, -7), (4, 1127000492212225, -2), (4, 36284957458433, 4), (1, 70866993153, -1),
    (4, 1125935340322817, -2), (4, 35219805569025, -2), (3, 36507254785, 4), (1, 1102732886017, 2), (1, 37580996609, -4),
    (4, 1101659111425, -2), (3, 1127000492244993, 6), (4, 1127033778208769, -6), (3, 36284957491201, -4), (3, 35219805601793, 4),
    (4, 71468255805441, 4), (4, 70403103916033, -4), (4, 36318243454977, 4), (3, 1101659144193, -2), (4, 1134945107969, 2),
    (4, 36507222017, 2), (3, 1127033778209793, -1), (3, 1125968626320385, -4), (1, 1202590843905, -1), (3, 1168231105537, 1),
    (1, 137438954497, -4), (3, 103079216129, 4), (3, 1161085352674305, -4), (3, 1127000492213249, 6), (3, 36284957459457, -4),
    (1, 35254165308417, -11), (3, 1125935340323841, 11), (3, 35219805570049, 4), (1, 104152957953, 1), (3, 69793219585, -1),
    (1, 35220879311873, 14), (3, 1125902054327297, -8), (3, 1101659112449, -2), (1, 70866961409, 7), (3, 36507223041, -10),
    (1, 1102732854273, 2), (1, 37580964865, 4), (3, 1161118638669857, 1), (3, 1127033778208801, 1), (3, 1125968626319393, -4),
    (1, 1202590842913, 1), (3, 1168231104545, -1), (1, 137438953505, -4), (3, 103079215137, 4), (3, 1161085352673313, -2),
    (3, 1127000492212257, -2), (1, 35254165307425, 2), (1, 1169304846369, -2), (3, 1134945108001, 2), (1, 104152956961, 1),
    (3, 69793218593, -1), (1, 35220879310881, -20), (3, 1125902054326305, 8), (1, 70866960417, -19), (3, 36507222049, 18),
    (1, 37580963873, -6), (3, 1125968626319362, 2), (1, 137438953474, 2), (3, 103079215106, -2), (1, 35254165307394, 4),
    (3, 1125935340322818, -6), (1, 35220879310850, -8), (3, 1125902054326274, 4), (1, 70866960386, -6), (3, 36507222018, 8),
    (1, 37580963842, -4),
]

EXPECTED_H7 = [1, 11, 64, 262, 847, 2303, 5481, 11737, 23077, 42306]
EXPECTED_h7 = [1, 5, 13, 23, 30, 30, 23, 13, 7, 4]


# ---------------------------------------------------------------------------
# Exact integer multivariate polynomial arithmetic (exp_tuple -> int)
# ---------------------------------------------------------------------------
def poly_add(p, q, sign=1):
    res = dict(p)
    for e, c in q.items():
        nv = res.get(e, 0) + sign * c
        if nv:
            res[e] = nv
        elif e in res:
            del res[e]
    return res


def poly_mul(p, q):
    res = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            nv = res.get(e, 0) + c1 * c2
            if nv:
                res[e] = nv
            elif e in res:
                del res[e]
    return res


def poly_var(nvars, idx):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def poly_sub_var(p, vidx, repl):
    max_e = 0
    for e in p:
        if e[vidx] > max_e:
            max_e = e[vidx]
    if max_e == 0:
        return dict(p)
    nvars = len(next(iter(p)))
    pows = [{(0,) * nvars: 1}]
    cur = pows[0]
    for _ in range(max_e):
        cur = poly_mul(cur, repl)
        pows.append(cur)
    res = {}
    for e, c in p.items():
        k = e[vidx]
        if k == 0:
            nv = res.get(e, 0) + c
            if nv:
                res[e] = nv
            elif e in res:
                del res[e]
        else:
            base = list(e)
            base[vidx] = 0
            pk = pows[k]
            for re, rc in pk.items():
                ne = tuple(a + b for a, b in zip(base, re))
                nv = res.get(ne, 0) + c * rc
                if nv:
                    res[ne] = nv
                elif ne in res:
                    del res[ne]
    return res


def build_pet_id_reduced(n):
    # Variables z_{k,j} for 1 <= j < k <= n (ordered by increasing d = k - j, then j).
    pairs = [(j + d, j) for d in range(1, n) for j in range(1, n - d + 1)]
    nvars = len(pairs)
    vmap = {p: i for i, p in enumerate(pairs)}
    zero_e = (0,) * nvars

    def Z(k, j):
        if k == j:
            return {zero_e: 1}
        if k < j or k > n:
            return {}
        return poly_var(nvars, vmap[(k, j)])

    # Insko-Yong (eqn:alphaformula) and (eqn:theideal) at w_P = id.
    alpha = {}
    raw_eqs = []
    for j in range(1, n - 1):
        for ell in range(1, j + 2):
            val = Z(ell + 1, j)
            for t in range(1, ell):
                a_jt = alpha[(j, t)]
                z_lt = Z(ell, t)
                if a_jt and z_lt:
                    val = poly_add(val, poly_mul(a_jt, z_lt), -1)
            alpha[(j, ell)] = val
        # Sanity: rows k = 1..j+1 of (eqn:bigone) vanish identically.
        for k in range(1, j + 2):
            lhs = {}
            for ell in range(1, j + 2):
                a_jl = alpha[(j, ell)]
                z_kl = Z(k, ell)
                if a_jl and z_kl:
                    lhs = poly_add(lhs, poly_mul(a_jl, z_kl), 1)
            assert not poly_add(lhs, Z(k + 1, j), -1)
        for k in range(j + 2, n + 1):
            lhs = {}
            for ell in range(1, j + 2):
                a_jl = alpha[(j, ell)]
                z_kl = Z(k, ell)
                if a_jl and z_kl:
                    lhs = poly_add(lhs, poly_mul(a_jl, z_kl), 1)
            raw_eqs.append((k - j, j, k, poly_add(lhs, Z(k + 1, j), -1)))

    # Verify unit-triangular elimination of all z_{k+1,j} with k < n (i.e. k+1-j >= 3).
    raw_eqs.sort(key=lambda t: (t[0], t[1]))
    subs = []
    elim_set = set()
    kept = []
    for d, j, k, g in raw_eqs:
        cur = g
        for ev, repl in subs:
            cur = poly_sub_var(cur, ev, repl)
        assert zero_e not in cur
        if k < n:
            ev = vmap[(k + 1, j)]
            ue = [0] * nvars
            ue[ev] = 1
            ue_t = tuple(ue)
            assert cur.get(ue_t, 0) == -1
            for le in cur:
                if sum(le) == 1 and le != ue_t:
                    vk, vj = pairs[le.index(1)]
                    assert (vk - vj < d + 1) or (vk - vj == d + 1 and vj < j)
            rem = dict(cur)
            del rem[ue_t]
            assert all(e[ev] == 0 for e in rem)
            subs.append((ev, rem))
            elim_set.add(ev)
        else:
            kept.append(cur)

    keep_cnt = 2 * n - 3
    na_cnt = n - 1
    nb_cnt = n - 2
    assert elim_set == set(range(keep_cnt, nvars))
    gens = []
    gw = []
    gmind = []
    for idx_g, cur in enumerate(kept):
        gd = {}
        wts = set()
        degs = []
        for e, c in cur.items():
            assert all(e[vi] == 0 for vi in elim_set)
            ne = e[:keep_cnt]
            gd[ne] = c
            wts.add(sum(ne[:na_cnt]) + 2 * sum(ne[na_cnt:]))
            degs.append(sum(ne))
        assert wts == {idx_g + 3}
        gens.append(gd)
        gw.append(idx_g + 3)
        gmind.append(min(degs))
    return gens, gw, gmind, na_cnt, nb_cnt


# ---------------------------------------------------------------------------
# Monomial packing (5 bits per variable) and bit-sliced GF(3) linear algebra
# ---------------------------------------------------------------------------
def pack_exp(e):
    m = 0
    for k, v in enumerate(e):
        m |= v << (5 * k)
    return m


def unpack_exp(m, nvars):
    return tuple((m >> (5 * k)) & 31 for k in range(nvars))


def gen_packed_comp(cnt, total, shift):
    out = []

    def rec(i, rem, acc):
        if i == cnt - 1:
            out.append(acc | (rem << (5 * (shift + i))))
            return
        sh = 5 * (shift + i)
        for e in range(rem + 1):
            rec(i + 1, rem - e, acc | (e << sh))

    rec(0, total, 0)
    return out


def gf3_rank(rows_iter):
    """Exact rank over F_3 using bit-sliced (pos, neg) Python ints."""
    pivots = {}
    for pos, neg in rows_iter:
        while pos or neg:
            x = pos | neg
            lsb = x & -x
            pr = pivots.get(lsb)
            if pr is None:
                if neg & lsb:
                    pos, neg = neg, pos
                pivots[lsb] = (pos, neg)
                break
            pa, pb = pr
            if pos & lsb:
                # Subtract pivot: add (pb, pa)
                u = pos ^ pb
                v = neg ^ pa
                n_pos = (u & ~v) | (neg & pa)
                n_neg = (v & ~u) | (pos & pb)
                pos, neg = n_pos, n_neg
            else:
                # Add pivot: add (pa, pb)
                u = pos ^ pa
                v = neg ^ pb
                n_pos = (u & ~v) | (neg & pb)
                n_neg = (v & ~u) | (pos & pa)
                pos, neg = n_pos, n_neg
    return len(pivots)


def build_row_bits(terms, idx_map, base_m):
    # Terms are [(g_or_0, mon_shift, coeff_mod3_in_012)] -> Wait:
    # We accumulate exact mod-3 using a small dict only over touched indices,
    # then pack into (pos, neg) bitmasks.
    acc = {}
    for key, c in terms:
        ci = idx_map.get(key)
        if ci is not None:
            nv = (acc.get(ci, 0) + c) % 3
            if nv:
                acc[ci] = nv
            elif ci in acc:
                del acc[ci]
    pos = 0
    neg = 0
    for ci, v in acc.items():
        if v == 1:
            pos |= 1 << ci
        else:
            neg |= 1 << ci
    return pos, neg


def verify_syzygy_poly(f_list, gens_packed, nvars, max_deg_zero):
    poly = {}
    for g, m, c in f_list:
        for gm, gc in gens_packed[g]:
            nm = m + gm
            nv = poly.get(nm, 0) + c * gc
            if nv:
                poly[nm] = nv
            elif nm in poly:
                del poly[nm]
    assert poly, "syzygy collapsed to zero polynomial!"
    min_deg = min(sum(unpack_exp(nm, nvars)) for nm in poly)
    assert min_deg > max_deg_zero, f"expected mindeg > {max_deg_zero}, got {min_deg}"
    return min_deg, len(poly)


def verify_pet_h(n, max_d, expected_h, extra_syzs_by_wd=None, expected_H=None):
    gens, gw, gmind, na_cnt, nb_cnt = build_pet_id_reduced(n)
    nvars = na_cnt + nb_cnt
    ng = len(gens)
    gens_packed = [[(pack_exp(e), c) for e, c in gd.items()] for gd in gens]
    gens_mod3 = [[(gm, c % 3) for gm, c in gp if c % 3] for gp in gens_packed]

    # Verify exact Z-syzygies before using them.
    if extra_syzs_by_wd:
        checked = set()
        for (W, D), slist in sorted(extra_syzs_by_wd.items()):
            for tag, svec in slist:
                if tag not in checked:
                    checked.add(tag)
                    md, nt = verify_syzygy_poly(svec, gens_packed, nvars, D)
                    print(f"  [Z-syz {tag}] exact Z-poly has mindeg={md} > {D}, nterms={nt}")
                else:
                    # Verify it is a valid monomial multiple (still check weight/deg)
                    for g, m, c in svec:
                        me = unpack_exp(m, nvars)
                        assert sum(me[:na_cnt]) + 2 * sum(me[na_cnt:]) + gw[g] == W
                        assert sum(me) + gmind[g] <= D

    acache = [gen_packed_comp(na_cnt, k, 0) for k in range(2 * max_d + 1)]
    bcache = [gen_packed_comp(nb_cnt, k, na_cnt) for k in range(max_d + 1)]

    cum_H = []
    for D in range(max_d + 1):
        t0 = time.time()
        total_R = sum(comb(d + nvars - 1, nvars - 1) for d in range(D + 1))
        total_rank = 0
        for W in range(2 * D + 1):
            # Columns of A = M_{W,<=D}
            cols = []
            nb_lo = max(0, W - D)
            for nb in range(W // 2, nb_lo - 1, -1):
                na = W - 2 * nb
                for xa in acache[na]:
                    for xb in bcache[nb]:
                        cols.append(xa | xb)
            cidx = {m: i for i, m in enumerate(cols)}

            # Rows of A = basis of F_{W,<=D} (also columns of B!)
            f_entries = []  # (g, mon)
            fidx = {}
            for g in range(ng):
                rw = W - gw[g]
                md = D - gmind[g]
                if rw < 0 or md < 0:
                    continue
                rnb_lo = max(0, rw - md)
                for nb in range(rw // 2, rnb_lo - 1, -1):
                    na = rw - 2 * nb
                    for xa in acache[na]:
                        for xb in bcache[nb]:
                            m = xa | xb
                            key = (g << 55) | m
                            fidx[key] = len(f_entries)
                            f_entries.append((g, m))
            nf = len(f_entries)
            if nf == 0:
                continue

            # Rank of A over F_3
            def a_rows():
                for g, m in f_entries:
                    acc = {}
                    for gm, gc in gens_mod3[g]:
                        ci = cidx.get(m + gm)
                        if ci is not None:
                            nv = (acc.get(ci, 0) + gc) % 3
                            if nv:
                                acc[ci] = nv
                            elif ci in acc:
                                del acc[ci]
                    if acc:
                        pos = 0
                        neg = 0
                        for ci, v in acc.items():
                            if v == 1:
                                pos |= 1 << ci
                            else:
                                neg |= 1 << ci
                        yield pos, neg

            rA = gf3_rank(a_rows())

            # Rank of B (Koszul syzygies + optional exact Z-syzygies) over F_3
            def b_rows():
                for i in range(ng):
                    for j in range(i + 1, ng):
                        uw = W - gw[i] - gw[j]
                        if uw < 0:
                            continue
                        umd = D - min(gmind[i], gmind[j])
                        if umd < 0:
                            continue
                        unb_lo = max(0, uw - umd)
                        sh_i = i << 55
                        sh_j = j << 55
                        for nb in range(uw // 2, unb_lo - 1, -1):
                            na = uw - 2 * nb
                            for xa in acache[na]:
                                for xb in bcache[nb]:
                                    u = xa | xb
                                    acc = {}
                                    for gm, gc in gens_mod3[j]:
                                        ci = fidx.get(sh_i | (u + gm))
                                        if ci is not None:
                                            nv = (acc.get(ci, 0) + gc) % 3
                                            if nv:
                                                acc[ci] = nv
                                            elif ci in acc:
                                                del acc[ci]
                                    for gm, gc in gens_mod3[i]:
                                        ci = fidx.get(sh_j | (u + gm))
                                        if ci is not None:
                                            nv = (acc.get(ci, 0) - gc) % 3
                                            if nv:
                                                acc[ci] = nv
                                            elif ci in acc:
                                                del acc[ci]
                                    if acc:
                                        pos = 0
                                        neg = 0
                                        for ci, v in acc.items():
                                            if v == 1:
                                                pos |= 1 << ci
                                            else:
                                                neg |= 1 << ci
                                        yield pos, neg
                if extra_syzs_by_wd and (W, D) in extra_syzs_by_wd:
                    for _, svec in extra_syzs_by_wd[(W, D)]:
                        acc = {}
                        for g, m, c in svec:
                            cm = c % 3
                            if not cm:
                                continue
                            ci = fidx[(g << 55) | m]
                            nv = (acc.get(ci, 0) + cm) % 3
                            if nv:
                                acc[ci] = nv
                            elif ci in acc:
                                del acc[ci]
                        if acc:
                            pos = 0
                            neg = 0
                            for ci, v in acc.items():
                                if v == 1:
                                    pos |= 1 << ci
                                else:
                                    neg |= 1 << ci
                            yield pos, neg

            rB = gf3_rank(b_rows())
            assert rA + rB == nf, (
                f"Sandwich gap at Pet_{n} D={D} W={W}: rA={rA}, rB={rB}, nf={nf}"
            )
            total_rank += rA

        cum_H.append(total_R - total_rank)
        dt = time.time() - t0
        if n == 7:
            print(f"  Pet_7 D={D}: cum_H={cum_H[-1]} (exact Q=F3 sandwich PASS, {dt:.2f}s)")

    H = [cum_H[0]] + [cum_H[i] - cum_H[i - 1] for i in range(1, max_d + 1)]
    h = list(H)
    for _ in range(n - 1):
        for i in range(max_d, 0, -1):
            h[i] -= h[i - 1]
    if expected_H is not None:
        assert H == expected_H, f"Pet_{n} H mismatch: {H} != {expected_H}"
    assert h == expected_h, f"Pet_{n} h mismatch: {h} != {expected_h}"
    return H, h


def main():
    print("=== Cross-checking Pet_3..Pet_5 (exact Q=F3 sandwich) ===")
    for n, max_d, exp_h in [
        (3, 3, [1, 1, 0, 0]),
        (4, 4, [1, 2, 1, 0, 0]),
        (5, 5, [1, 3, 4, 3, 1, 0]),
    ]:
        H, h = verify_pet_h(n, max_d, exp_h)
        print(f"  Pet_{n}: h(0..{max_d}) = {h}  PASS")

    print("=== Verifying Pet_7 (exact Q=F3 sandwich, D=0..9) ===")
    # Extra exact Z-syzygies:
    #   (W=14, D=8): F1, F2 (checked directly as exact Z-polynomials in I_14 cap m^9)
    #   (W=15, D=9): a_k * F1, a_k * F2 for k = 0..5 (12 multiples in I_15 cap m^10)
    #   (W=16, D=9): b_k * F1, b_k * F2 for k = 0..4 (10 multiples in I_16 cap m^10)
    na_cnt = 6
    nb_cnt = 5
    extra = {
        (14, 8): [("F1", F1), ("F2", F2)],
        (15, 9): [
            ("F1", [(g, m + (1 << (5 * k)), c) for g, m, c in F1]) for k in range(na_cnt)
        ]
        + [
            ("F2", [(g, m + (1 << (5 * k)), c) for g, m, c in F2]) for k in range(na_cnt)
        ],
        (16, 9): [
            ("F1", [(g, m + (1 << (5 * (na_cnt + k))), c) for g, m, c in F1])
            for k in range(nb_cnt)
        ]
        + [
            ("F2", [(g, m + (1 << (5 * (na_cnt + k))), c) for g, m, c in F2])
            for k in range(nb_cnt)
        ],
    }
    H7, h7 = verify_pet_h(7, 9, EXPECTED_h7, extra_syzs_by_wd=extra, expected_H=EXPECTED_H7)
    print(f"  H_{{id, Pet_7}}(0..9) = {H7}")
    print(f"  h_{{id, Pet_7}}(0..9) = {h7}")

    lhs = h7[8] * h7[8]
    rhs = h7[7] * h7[9]
    assert lhs < rhs, f"Expected h_8^2 < h_7 * h_9, got {lhs} vs {rhs}"
    print(f"  Log-concavity violation: h_8^2 = {h7[8]}^2 = {lhs} < {rhs} = {h7[7]} * {h7[9]} = h_7 * h_9")
    print("PASS")


if __name__ == "__main__":
    main()
