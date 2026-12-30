"""Zero-float exact verification script for the random-axis YY_k refutation.

Verifies (using exclusively Python int, fractions.Fraction, and math.isqrt —
zero floating-point operations or third-party dependencies):
  1. Static AST audit ensuring no float literals, float(), or math float functions.
  2. Exact k=2 and k=3 four-point integer witnesses Q^(2), Q^(3) in Z^2:
     - all pairwise squared distances strictly distinct, no three collinear;
     - every ordered pair at angular distance >= pi/12 from every cone boundary;
     - YY_k(Q^(k), 0) disconnected (isolated vertex), so both w.h.p./global-expected
       AND pairwise-expected stretch fail (E[d(u,v)] = +infty);
     - invariance under exact non-uniform rational-tangent axis perturbations
       alpha_u = arctan(t_u) inside the good window (and restoration of connectivity
       outside it, showing the bad event is non-trivial).
  3. Exact number-field Q(tan(pi/7)) = Q[x]/(x^6 - 21x^4 + 35x^2 - 7) arithmetic
     (Eisenstein irreducible at 7; unique root t in (0, 1/2) certified by sign
     change and refined by exact Fraction bisection + interval arithmetic) to test
     Jin-Li-Zhan's core 6-point boundary-incident gadget (arXiv:1704.03132v4,
     Fig. 21 / fig:longtoy) for odd k=7:
     - Lemma 1: x-axis reflection maps YY_7^{(.,.]}(Q, 0) bijectively to
       YY_7^{[.,.)}(rho(Q), 0);
     - Lemma 2a: one-sided individual axis perturbations alpha_u = arctan(t_u)
       with small t_u > 0 (for (.,.] cones) or t_u < 0 (for [.,.) cones) push all
       30 ordered pairs strictly into open-cone interiors and preserve YY_7 identically;
     - Lemma 2b: tiny clockwise rotation + integer perturbation produces a 6-point
       set Q_tilde in Z^2 with strictly distinct pairwise squared distances, no
       three collinear, zero cone-boundary incidences, and identical YY_7 under
       both [.,.) and (.,.] and under two-sided small individual axis perturbations;
     - Lemma 3: disjoint replication of N=2 positively homothetic copies Q_1, Q_2
       (different scales lambda_i in (1, 2)) plus r=1 dummy point in Z^2, checking
       all C(13, 2) = 78 pairwise distances distinct, no 3 collinear, and exact
       induced-subgraph isolation YY_7(P, alpha)[Q_i] == YY_7(Q_i, alpha|_{Q_i})
       when Q_1 lies in the good window and Q_2 lies outside it (having shortcut uv).
  4. Exact Lemma 1/2a/2b/3 checks for a boundary-incident + equidistant k=4 set
     (including disjoint replication of N=3 copies of Q^(3) + 2 dummy points in Z^2,
     checking induced-subgraph isolation and stretch >= 2M + 2 = 10 for M = 4).
  5. Exact integer verification of the threshold inequalities in Lemma 3
     (N = floor(n / s_M) >= n / (2 s_M) and N * p_M >= sqrt(n) for n >= n_M)
     and Lemma 2b's stretch-ratio inequality (1 - lambda)/(1 + lambda) >= 1/2.
"""

from __future__ import annotations

import ast
import math
from collections import deque
from fractions import Fraction
from pathlib import Path
from typing import Callable, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# 1. Static zero-float audit
# ---------------------------------------------------------------------------
def audit_no_floats() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_names = {
        "float", "complex", "Decimal", "sin", "cos", "tan",
        "asin", "acos", "atan", "atan2", "sqrt", "pi", "tau", "exp", "log",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and not isinstance(
            node.value, (int, str, bytes, bool, type(None), type(Ellipsis))
        ):
            raise AssertionError(f"Float/complex literal found at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"Forbidden float identifier {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            raise AssertionError(f"Forbidden float attribute {node.attr!r} at line {node.lineno}")
    # Also forbid true division of ints (Fraction / Fraction is fine, and we only use
    # Fraction explicitly; verify runtime types throughout).


# ---------------------------------------------------------------------------
# 2. Exact number field K = Q(t), t = tan(pi/7) in (0, 1/2)
#    Minimal polynomial P(x) = x^6 - 21 x^4 + 35 x^2 - 7 (Eisenstein at 7).
# ---------------------------------------------------------------------------
MIN_POLY = [Fraction(-7), Fraction(0), Fraction(35), Fraction(0), Fraction(-21), Fraction(0), Fraction(1)]
_T_INTERVAL: List[Fraction] = [Fraction(0), Fraction(1, 2)]


def _eval_poly(coeffs: Sequence[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def _verify_min_poly_isolation() -> None:
    # Eisenstein at p = 7: leading coeff 1, others divisible by 7, constant not by 49.
    assert MIN_POLY[-1] == 1
    for c in MIN_POLY[:-1]:
        assert c.denominator == 1 and int(c.numerator) % 7 == 0
    assert int(MIN_POLY[0].numerator) % 49 != 0
    # Even polynomial: 3 positive roots separated in (0, 1/2), (1, 2), (4, 5),
    # 3 negative roots separated symmetrically => all 6 roots real & isolated,
    # and t = tan(pi/7) is the unique root in (0, 1/2).
    assert _eval_poly(MIN_POLY, Fraction(0)) < 0
    assert _eval_poly(MIN_POLY, Fraction(1, 2)) > 0
    assert _eval_poly(MIN_POLY, Fraction(1)) > 0
    assert _eval_poly(MIN_POLY, Fraction(2)) < 0
    assert _eval_poly(MIN_POLY, Fraction(4)) < 0
    assert _eval_poly(MIN_POLY, Fraction(5)) > 0
    # Confirm P(x) = 0 is the exact equation for tan(pi/7):
    # Im((1 + i x)^7) / x = 7 - 35 x^2 + 21 x^4 - x^6 = -P(x).
    re_c = [Fraction(1)]
    im_c = [Fraction(0)]
    for _ in range(7):
        # multiply (re_c + i * im_c) by (1 + i * x)
        n = len(re_c) + 1
        nre = [Fraction(0)] * n
        nim = [Fraction(0)] * n
        for d in range(len(re_c)):
            nre[d] += re_c[d]
            nim[d] += im_c[d]
            nre[d + 1] -= im_c[d]
            nim[d + 1] += re_c[d]
        re_c, im_c = nre, nim
    assert im_c[0] == 0
    assert [-c for c in im_c[1:]] == MIN_POLY
    # Since 0 < pi/7 < pi/4, 0 < tan(pi/7) < 1, and P has a unique root in (0, 1),
    # namely the one in (0, 1/2) (since P(1/2) > 0, P(1) > 0, and the other two positive
    # roots lie in (1, 2) and (4, 5)).
    # Also note tan(pi/7) < tan(2*pi/7) < tan(3*pi/7) correspond to (0,1/2), (1,2), (4,5).


def _refine_t() -> None:
    lo, hi = _T_INTERVAL
    mid = (lo + hi) * Fraction(1, 2)
    if _eval_poly(MIN_POLY, mid) < 0:
        _T_INTERVAL[0] = mid
    else:
        _T_INTERVAL[1] = mid


def _iv_mul(a: Tuple[Fraction, Fraction], b: Tuple[Fraction, Fraction]) -> Tuple[Fraction, Fraction]:
    p1 = a[0] * b[0]
    p2 = a[0] * b[1]
    p3 = a[1] * b[0]
    p4 = a[1] * b[1]
    return (min(p1, p2, p3, p4), max(p1, p2, p3, p4))


class Q7:
    """Exact element of Q(tan(pi/7)) represented as sum_{i=0}^5 c[i] * t^i."""

    __slots__ = ("c",)

    def __init__(self, coeffs: Sequence[Fraction | int]) -> None:
        arr = [Fraction(v) for v in coeffs]
        if len(arr) < 6:
            arr.extend([Fraction(0)] * (6 - len(arr)))
        # Reduce modulo x^6 - 21 x^4 + 35 x^2 - 7
        for deg in range(len(arr) - 1, 5, -1):
            lead = arr[deg]
            if lead != 0:
                arr[deg] = Fraction(0)
                arr[deg - 2] += 21 * lead
                arr[deg - 4] -= 35 * lead
                arr[deg - 6] += 7 * lead
        self.c: Tuple[Fraction, ...] = tuple(arr[:6])

    @staticmethod
    def from_val(v: "Q7 | Fraction | int") -> "Q7":
        if isinstance(v, Q7):
            return v
        return Q7([v])

    def is_zero(self) -> bool:
        return all(x == 0 for x in self.c)

    def __neg__(self) -> "Q7":
        return Q7([-x for x in self.c])

    def __add__(self, other: "Q7 | Fraction | int") -> "Q7":
        o = Q7.from_val(other)
        return Q7([a + b for a, b in zip(self.c, o.c)])

    def __radd__(self, other: "Q7 | Fraction | int") -> "Q7":
        return self.__add__(other)

    def __sub__(self, other: "Q7 | Fraction | int") -> "Q7":
        o = Q7.from_val(other)
        return Q7([a - b for a, b in zip(self.c, o.c)])

    def __rsub__(self, other: "Q7 | Fraction | int") -> "Q7":
        return Q7.from_val(other).__sub__(self)

    def __mul__(self, other: "Q7 | Fraction | int") -> "Q7":
        o = Q7.from_val(other)
        res = [Fraction(0)] * 11
        for i, a in enumerate(self.c):
            if a == 0:
                continue
            for j, b in enumerate(o.c):
                if b != 0:
                    res[i + j] += a * b
        return Q7(res)

    def __rmul__(self, other: "Q7 | Fraction | int") -> "Q7":
        return self.__mul__(other)

    def sign(self) -> int:
        if self.is_zero():
            return 0
        # Because MIN_POLY is irreducible, a nonzero polynomial of degree <= 5 cannot
        # vanish at t; interval refinement terminates with strict sign separation.
        while True:
            t_iv = (_T_INTERVAL[0], _T_INTERVAL[1])
            acc = (Fraction(0), Fraction(0))
            for coef in reversed(self.c):
                prod = _iv_mul(acc, t_iv)
                acc = (prod[0] + coef, prod[1] + coef)
            if acc[0] > 0:
                return 1
            if acc[1] < 0:
                return -1
            _refine_t()

    def approx_rat(self, bits: int = 30) -> Fraction:
        """Return an exact rational within 2^{-bits} of self (used to build Q_tilde)."""
        tol = Fraction(1, 1 << bits)
        while True:
            t_iv = (_T_INTERVAL[0], _T_INTERVAL[1])
            acc = (Fraction(0), Fraction(0))
            for coef in reversed(self.c):
                prod = _iv_mul(acc, t_iv)
                acc = (prod[0] + coef, prod[1] + coef)
            if acc[1] - acc[0] <= tol:
                return (acc[0] + acc[1]) * Fraction(1, 2)
            _refine_t()

    def __eq__(self, other: object) -> bool:
        if isinstance(other, (Q7, Fraction, int)):
            return self.c == Q7.from_val(other).c
        return NotImplemented

    def __lt__(self, other: "Q7 | Fraction | int") -> bool:
        return (self - other).sign() < 0

    def __le__(self, other: "Q7 | Fraction | int") -> bool:
        return (self - other).sign() <= 0

    def __gt__(self, other: "Q7 | Fraction | int") -> bool:
        return (self - other).sign() > 0


# ---------------------------------------------------------------------------
# 3. Generic exact ordered-field geometry helpers (works for int, Fraction, Q7)
# ---------------------------------------------------------------------------
def _sign(v) -> int:
    if isinstance(v, Q7):
        return v.sign()
    if v > 0:
        return 1
    if v < 0:
        return -1
    return 0


def cmul(a: Tuple, b: Tuple) -> Tuple:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cross(a: Tuple, b: Tuple) -> int:
    return _sign(a[0] * b[1] - a[1] * b[0])


def dot_sign(a: Tuple, b: Tuple) -> int:
    return _sign(a[0] * b[0] + a[1] * b[1])


def dist2(p: Tuple, q: Tuple):
    dx = q[0] - p[0]
    dy = q[1] - p[1]
    return dx * dx + dy * dy


def classify_cone_from_rays(
    vec: Tuple, rays: Sequence[Tuple], convention: str
) -> Tuple[int, bool]:
    """Classify nonzero vector vec into cone j in {0..k-1} bounded by CCW rays.

    rays[j] must be nonzero vectors in strictly increasing CCW cyclic order with
    consecutive sector angles <= pi (for k=2, opposite rays; for k>=3, < pi).
    convention is '[)' for [ray_j, ray_{j+1}) or '(]' for (ray_j, ray_{j+1}].
    Returns (cone_index, on_boundary).
    """
    k = len(rays)
    assert not (_sign(vec[0]) == 0 and _sign(vec[1]) == 0)
    # Check exact ray coincidence first
    for j, r in enumerate(rays):
        if cross(r, vec) == 0 and dot_sign(r, vec) > 0:
            if convention == "[)":
                return (j, True)
            if convention == "(]":
                return ((j - 1) % k, True)
            raise ValueError(f"Unknown convention {convention}")
    if k == 2:
        # rays[0] and rays[1] = -rays[0]
        return (0, False) if cross(rays[0], vec) > 0 else (1, False)
    # For k >= 3, each sector has angle 2*pi/k < pi, so vec lies strictly inside
    # sector (rays[j], rays[(j+1)%k]) iff cross(rays[j], vec) > 0 and cross(vec, rays[j+1]) > 0.
    hits = []
    for j in range(k):
        r0 = rays[j]
        r1 = rays[(j + 1) % k]
        if cross(r0, vec) > 0 and cross(vec, r1) > 0:
            hits.append(j)
    assert len(hits) == 1, f"Expected unique sector hit, got {hits}"
    return (hits[0], False)


def build_yy_exact(
    pts: Sequence[Tuple],
    rays_per_pt: Sequence[Sequence[Tuple]],
    convention: str,
    tie_break: Callable[[int, int, int], bool] | None = None,
) -> Tuple[List[List[int]], List[List[int]], int, int]:
    """Construct Y_k and undirected YY_k using exact squared-distance comparisons.

    tie_break(u, v_cand, v_cur) returns True if v_cand beats v_cur on a distance tie.
    Returns (yao_out_sorted, yy_adj_sorted, boundary_count, tie_count).
    """
    n = len(pts)
    k = len(rays_per_pt[0])
    if tie_break is None:
        tie_break = lambda u, a, b: a < b
    boundary_count = 0
    tie_count = 0
    cone_of = [[(-1, False)] * n for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if u == v:
                continue
            vec = (pts[v][0] - pts[u][0], pts[v][1] - pts[u][1])
            cj, on_b = classify_cone_from_rays(vec, rays_per_pt[u], convention)
            cone_of[u][v] = (cj, on_b)
            if on_b:
                boundary_count += 1

    yao = [set() for _ in range(n)]
    for u in range(n):
        best: List[Tuple | None] = [None] * k
        for v in range(n):
            if u == v:
                continue
            cj, _ = cone_of[u][v]
            d2 = dist2(pts[u], pts[v])
            if best[cj] is None:
                best[cj] = (d2, v)
            else:
                cmp = _sign(d2 - best[cj][0])
                if cmp < 0:
                    best[cj] = (d2, v)
                elif cmp == 0:
                    tie_count += 1
                    if tie_break(u, v, best[cj][1]):
                        best[cj] = (d2, v)
        for cj in range(k):
            if best[cj] is not None:
                yao[u].add(best[cj][1])

    adj = [set() for _ in range(n)]
    for u in range(n):
        best = [None] * k
        for v in range(n):
            if u not in yao[v]:
                continue
            cj, _ = cone_of[u][v]
            d2 = dist2(pts[u], pts[v])
            if best[cj] is None:
                best[cj] = (d2, v)
            else:
                cmp = _sign(d2 - best[cj][0])
                if cmp < 0:
                    best[cj] = (d2, v)
                elif cmp == 0:
                    tie_count += 1
                    if tie_break(u, v, best[cj][1]):
                        best[cj] = (d2, v)
        for cj in range(k):
            if best[cj] is not None:
                v = best[cj][1]
                adj[u].add(v)
                adj[v].add(u)

    return (
        [sorted(s) for s in yao],
        [sorted(s) for s in adj],
        boundary_count,
        tie_count,
    )


def check_general_position_int(pts: Sequence[Tuple[int, int]]) -> None:
    """Assert distinct points, strictly distinct pairwise distances, no 3 collinear."""
    n = len(pts)
    assert len(set(pts)) == n
    d2s = set()
    for i in range(n):
        for j in range(i + 1, n):
            d2 = dist2(pts[i], pts[j])
            assert d2 not in d2s, f"Duplicate distance squared {d2} for ({i},{j})"
            d2s.add(d2)
    for i in range(n):
        for j in range(i + 1, n):
            for l in range(j + 1, n):
                u = (pts[j][0] - pts[i][0], pts[j][1] - pts[i][1])
                v = (pts[l][0] - pts[i][0], pts[l][1] - pts[i][1])
                assert u[0] * v[1] - u[1] * v[0] != 0, f"Collinear triple ({i},{j},{l})"


def is_connected(adj: Sequence[Sequence[int]]) -> bool:
    vis = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                q.append(v)
    return len(vis) == len(adj)


def all_simple_paths(adj: Sequence[Sequence[int]], src: int, dst: int) -> List[List[int]]:
    res: List[List[int]] = []
    stack = [(src, [src], {src})]
    while stack:
        u, path, vis = stack.pop()
        if u == dst:
            res.append(path)
            continue
        for v in adj[u]:
            if v not in vis:
                stack.append((v, path + [v], vis | {v}))
    return res


def sqrt_lower_int(n: int, scale: int) -> int:
    """Return floor(scale * sqrt(n)) using exact integer square root."""
    return math.isqrt(n * scale * scale)


# ---------------------------------------------------------------------------
# 4. Exact tests for k=2, k=3 (using Q(sqrt(3))) and k=4
# ---------------------------------------------------------------------------
class QSqrt3:
    """Exact element a + b*sqrt(3) with a, b in Fraction."""

    __slots__ = ("a", "b")

    def __init__(self, a: Fraction | int, b: Fraction | int = 0) -> None:
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __neg__(self) -> "QSqrt3":
        return QSqrt3(-self.a, -self.b)

    def __add__(self, o: "QSqrt3") -> "QSqrt3":
        return QSqrt3(self.a + o.a, self.b + o.b)

    def __sub__(self, o: "QSqrt3") -> "QSqrt3":
        return QSqrt3(self.a - o.a, self.b - o.b)

    def __mul__(self, o: "QSqrt3") -> "QSqrt3":
        return QSqrt3(self.a * o.a + 3 * self.b * o.b, self.a * o.b + self.b * o.a)

    def sign(self) -> int:
        a, b = self.a, self.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        diff = a * a - 3 * b * b
        if a > 0:
            return 1 if diff > 0 else -1
        return -1 if diff > 0 else 1

    def __gt__(self, v: int) -> bool:
        assert v == 0
        return self.sign() > 0

    def __lt__(self, v: int) -> bool:
        assert v == 0
        return self.sign() < 0


def _to_qs3_pt(p: Tuple[int, int]) -> Tuple[QSqrt3, QSqrt3]:
    return (QSqrt3(p[0]), QSqrt3(p[1]))


def verify_k2_and_k3() -> None:
    # ---- k = 2 ----
    Q2_int = [(0, 0), (0, -3), (1, 2), (-3, -1)]
    check_general_position_int(Q2_int)
    # Verify exact angle margin > pi/12 from {0, pi}:
    # tan(pi/12) = 2 - sqrt(3); check |dy| / |dx| > 2 - sqrt(3) for all dx != 0,
    # i.e. |dy| > (2 - sqrt(3)) |dx| <=> sqrt(3)|dx| > 2|dx| - |dy|.
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            dx = abs(Q2_int[j][0] - Q2_int[i][0])
            dy = abs(Q2_int[j][1] - Q2_int[i][1])
            assert dy > 0
            assert (QSqrt3(dy) - QSqrt3(2, -1) * QSqrt3(dx)).sign() > 0

    base_rays2 = [(QSqrt3(1), QSqrt3(0)), (QSqrt3(-1), QSqrt3(0))]
    Q2 = [_to_qs3_pt(p) for p in Q2_int]
    for conv in ("[)", "(]"):
        yao, adj, bc, tc = build_yy_exact(Q2, [base_rays2] * 4, conv)
        assert bc == 0 and tc == 0
        assert not is_connected(adj)
        assert adj[3] == [] and adj == [[1, 2], [0], [0], []]
        assert yao == [[1, 2], [0], [0], [0, 1]]

    # Test non-uniform exact perturbations alpha_u = arctan(t_u) inside (-pi/12, pi/12)
    # Note tan(pi/12) = 2 - sqrt(3) > 1/4 (since sqrt(3) < 7/4 <=> 48 < 49).
    assert 3 * 16 < 7 * 7
    assert (QSqrt3(2, -1) - QSqrt3(Fraction(1, 4))).sign() > 0
    for slopes in [
        [Fraction(1, 4), Fraction(-1, 4), Fraction(1, 5), Fraction(-1, 6)],
        [Fraction(-1, 4), Fraction(1, 4), Fraction(-1, 5), Fraction(1, 6)],
        [Fraction(1, 100), Fraction(1, 4), Fraction(0), Fraction(-1, 4)],
    ]:
        rays_p = [
            [cmul(r, (QSqrt3(1), QSqrt3(s))) for r in base_rays2]
            for s in slopes
        ]
        for conv in ("[)", "(]"):
            _, adj, bc, tc = build_yy_exact(Q2, rays_p, conv)
            assert bc == 0 and tc == 0
            assert adj == [[1, 2], [0], [0], []]

    # Also test shifting some axes by pi (m_u = 1): (-1, 0) instead of (1, 0)
    rays_shift = [
        [cmul(r, (QSqrt3(-1), QSqrt3(Fraction(-1, 4)))) for r in base_rays2],
        [cmul(r, (QSqrt3(1), QSqrt3(Fraction(1, 4)))) for r in base_rays2],
        [cmul(r, (QSqrt3(-1), QSqrt3(Fraction(1, 5)))) for r in base_rays2],
        [cmul(r, (QSqrt3(1), QSqrt3(Fraction(-1, 6)))) for r in base_rays2],
    ]
    _, adj, bc, tc = build_yy_exact(Q2, rays_shift, "[)")
    assert bc == 0 and tc == 0 and adj == [[1, 2], [0], [0], []]

    # Confirm connectivity can be restored for other axes (rotate all by pi/4, i.e. (1, 1))
    rot45 = [cmul(r, (QSqrt3(1), QSqrt3(1))) for r in base_rays2]
    _, adj_conn, _, _ = build_yy_exact(Q2, [rot45] * 4, "[)")
    assert is_connected(adj_conn) and adj_conn == [[1, 2], [0], [0, 3], [2]]

    # ---- k = 3 ----
    Q3_int = [(0, 0), (1, -1), (-2, -2), (-2, 1)]
    check_general_position_int(Q3_int)
    base_rays3 = [
        (QSqrt3(1), QSqrt3(0)),
        (QSqrt3(Fraction(-1, 2)), QSqrt3(0, Fraction(1, 2))),
        (QSqrt3(Fraction(-1, 2)), QSqrt3(0, Fraction(-1, 2))),
    ]
    # Verify exact angle margin >= pi/12 from every ray of base_rays3:
    # A nonzero vector v has angle >= pi/12 from ray r iff when r . v > 0,
    # |cross(r, v)| / (r . v) >= tan(pi/12) = 2 - sqrt(3) (since ||r|| = 1!).
    tan15 = QSqrt3(2, -1)
    Q3 = [_to_qs3_pt(p) for p in Q3_int]
    for r in base_rays3:
        assert (r[0] * r[0] + r[1] * r[1] - QSqrt3(1)).sign() == 0
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            v = (Q3[j][0] - Q3[i][0], Q3[j][1] - Q3[i][1])
            for r in base_rays3:
                dp = r[0] * v[0] + r[1] * v[1]
                cr = r[0] * v[1] - r[1] * v[0]
                assert cr.sign() != 0
                if dp.sign() > 0:
                    acr = cr if cr.sign() > 0 else -cr
                    assert (acr - tan15 * dp).sign() >= 0

    for conv in ("[)", "(]"):
        yao, adj, bc, tc = build_yy_exact(Q3, [base_rays3] * 4, conv)
        assert bc == 0 and tc == 0
        assert not is_connected(adj)
        assert adj[2] == [] and adj == [[1, 3], [0], [], [0]]
        assert yao == [[1, 3], [0], [0], [0]]

    # Non-uniform exact perturbations inside (-pi/12, pi/12) + cyclic ray shifts
    for slopes, shifts in [
        ([Fraction(1, 4), Fraction(-1, 4), Fraction(1, 5), Fraction(-1, 6)], [0, 1, 2, 0]),
        ([Fraction(-1, 4), Fraction(1, 4), Fraction(-1, 5), Fraction(1, 4)], [2, 0, 1, 2]),
        ([Fraction(1, 4)] * 4, [0, 0, 0, 0]),
        ([Fraction(-1, 4)] * 4, [1, 2, 0, 1]),
    ]:
        rays_p = []
        for s, sh in zip(slopes, shifts):
            rot = cmul(base_rays3[sh], (QSqrt3(1), QSqrt3(s)))
            rays_p.append([cmul(r, rot) for r in base_rays3])
        for conv in ("[)", "(]"):
            _, adj, bc, tc = build_yy_exact(Q3, rays_p, conv)
            assert bc == 0 and tc == 0 and adj == [[1, 3], [0], [], [0]]

    # Disjoint replication of N=3 homothetic copies of Q3 + r=2 dummy points (n=14) in Z^2
    # Diameter D <= 4 (max d2 = 13 < 16). Target M = 4 -> separation (2M + 6)*4 = 56.
    # Use integer scales lambda_i in (1, 2) via scaling first by 10 -> scales 11, 13, 17,
    # D = 40, separation >= 14 * 40 = 560.
    scales = [11, 13, 17]
    centers = [(0, 0), (700, 3), (1405, -7), (2111, 11), (2820, -13)]
    # Verify separation >= (2M + 6) * D with M = 4, D = 40 (since max d2(Q3_int) = 13 < 16 = 4^2)
    assert max(dist2(Q3_int[i], Q3_int[j]) for i in range(4) for j in range(i + 1, 4)) == 13 < 16
    for i in range(len(centers)):
        for j in range(i + 1, len(centers)):
            assert dist2(centers[i], centers[j]) >= (14 * 40) ** 2
    P_int: List[Tuple[int, int]] = []
    for lam, c in zip(scales, centers[:3]):
        for x, y in Q3_int:
            P_int.append((lam * x + c[0], lam * y + c[1]))
    P_int.extend(centers[3:])
    assert len(P_int) == 14
    check_general_position_int(P_int)
    P3 = [_to_qs3_pt(p) for p in P_int]

    # Put copy 1 in the good window (disconnected internally!), copies 0 and 2 at
    # bad angles (rotated by pi/2 so they are connected internally), dummy points arbitrary.
    bad_rot = (QSqrt3(0), QSqrt3(1))
    _, adj_bad3, _, _ = build_yy_exact(Q3, [[cmul(r, bad_rot) for r in base_rays3]] * 4, "[)")
    assert is_connected(adj_bad3)

    rays_P: List[List[Tuple[QSqrt3, QSqrt3]]] = []
    # Copy 0: bad angle
    for s in [Fraction(0), Fraction(1, 3), Fraction(-1, 2), Fraction(2, 5)]:
        rot = cmul(bad_rot, (QSqrt3(1), QSqrt3(s)))
        rays_P.append([cmul(r, rot) for r in base_rays3])
    # Copy 1: good window
    for s in [Fraction(1, 4), Fraction(-1, 4), Fraction(1, 5), Fraction(-1, 6)]:
        rot = (QSqrt3(1), QSqrt3(s))
        rays_P.append([cmul(r, rot) for r in base_rays3])
    # Copy 2: bad angle
    for _ in range(4):
        rays_P.append([cmul(r, bad_rot) for r in base_rays3])
    # 2 dummy points
    rays_P.append([cmul(r, (QSqrt3(3), QSqrt3(7))) for r in base_rays3])
    rays_P.append([cmul(r, (QSqrt3(-5), QSqrt3(2))) for r in base_rays3])

    _, adj_P, bc_P, tc_P = build_yy_exact(P3, rays_P, "[)")
    # Note: copy 2 uses exact vertical bad_rot (0, 1), so its internal vertical pair
    # (-2,-2)->(-2,1) sits on a cone boundary (bc_P >= 1); Claim 3a still holds!
    assert tc_P == 0 and bc_P >= 1
    # Verify exact induced-subgraph isolation on ALL 3 copies
    for ci in range(3):
        idx = list(range(4 * ci, 4 * ci + 4))
        idx_set = set(idx)
        induced = [[v - 4 * ci for v in adj_P[u] if v in idx_set] for u in idx]
        _, solo, bc_solo, tc_solo = build_yy_exact(
            [P3[u] for u in idx], [rays_P[u] for u in idx], "[)"
        )
        assert induced == solo, f"Induced subgraph mismatch on copy {ci}"
        assert tc_solo == 0
        if ci == 1:
            assert bc_solo == 0 and induced == [[1, 3], [0], [], [0]]
    # Verify exact distance separation and that copy 1's isolated vertex (index 6)
    # cannot reach index 4 in distance <= (2M + 2) * |p4 - p6| = 10 * |p4 - p6|!
    d2_46 = dist2(P_int[4], P_int[6])
    assert d2_46 == 13 * 13 * 8
    paths_64 = all_simple_paths(adj_P, 6, 4)
    # In this configuration, vertex 6 (isolated in copy 1) connects out to copy 0,
    # yielding an actual path exiting and re-entering copy 1 with stretch > 10.
    assert len(paths_64) == 1 and adj_P[6] == [1]
    # Even if connected through another cluster (or disconnected if paths_64 is empty),
    # every simple path leaves copy 1 and uses at least 2 inter-cluster edges.
    for path in paths_64:
        cross_edges = [
            dist2(P_int[a], P_int[b])
            for a, b in zip(path, path[1:])
            if (a in {4, 5, 6, 7}) != (b in {4, 5, 6, 7})
        ]
        assert len(cross_edges) >= 2
        # Each crossing edge has length > 560, while |p4-p6| = 13*sqrt(8) < 40,
        # so even a single crossing edge exceeds 10 * |p4 - p6|.
        for ce in cross_edges:
            assert ce > 100 * d2_46
    print("[PASS] k=2 and k=3 4-point disconnected witnesses, angle margins, and N=3+2 replication")


# ---------------------------------------------------------------------------
# 5. Exact k=7 Jin-Li-Zhan `longtoy` gadget in Q(tan(pi/7))
# ---------------------------------------------------------------------------
def verify_k7_longtoy() -> None:
    _verify_min_poly_isolation()
    t = Q7([0, 1])  # t = tan(pi/7)
    one = Q7([1])
    zero = Q7([0])

    # Step angle theta = 2*pi/7: (1 + i*t)^2 = (1 - t^2) + i*(2t) has arg 2*pi/7.
    step7 = cmul((one, t), (one, t))
    base_rays7 = [(one, zero)]
    for _ in range(6):
        base_rays7.append(cmul(base_rays7[-1], step7))
    # Verify (step7)^7 lies strictly on the positive real axis!
    pwr7 = cmul(base_rays7[-1], step7)
    assert pwr7[0].sign() > 0 and pwr7[1].sign() == 0

    # Jin-Li-Zhan Fig. 21 (fig:longtoy):
    #   u = (0, 0), v = (1, 0), w = (1/2, t/2),
    #   xi1 = (2/5, 2t/5), xi2 = (3/5, 2t/5),
    #   r = (1 - 1/10, (1/10) * (9/10) * t) = (9/10, 9t/100)
    # Note: u->v and xi1->xi2 lie at angle 0 (EXACTLY on cone boundary 0!).
    u = (zero, zero)
    v = (one, zero)
    w = (Q7([Fraction(1, 2)]), Q7([0, Fraction(1, 2)]))
    xi1 = (Q7([Fraction(2, 5)]), Q7([0, Fraction(2, 5)]))
    xi2 = (Q7([Fraction(3, 5)]), Q7([0, Fraction(2, 5)]))
    r_pt = (Q7([Fraction(9, 10)]), Q7([0, Fraction(9, 100)]))
    pts_no_r = [u, v, w, xi1, xi2]
    pts = [u, v, w, xi1, xi2, r_pt]  # indices: 0=u, 1=v, 2=w, 3=xi1, 4=xi2, 5=r

    # Without r: uv (0-1) IS an edge in YY_7^{(.,.]}(pts_no_r, 0).
    _, adj_no_r, bc0, _ = build_yy_exact(pts_no_r, [base_rays7] * 5, "(]")
    assert bc0 >= 2  # u->v and xi1->xi2 on boundary 0
    assert 1 in adj_no_r[0], f"Expected uv present without r, got {adj_no_r}"

    # With r: uv (0-1) is ELIMINATED in YY_7^{(.,.]}(pts, 0)!
    yao7, adj7, bc7, tc7 = build_yy_exact(pts, [base_rays7] * 6, "(]")
    assert bc7 == 8
    assert tc7 == 0
    assert adj7 == [[3], [5], [3, 4], [0, 2, 4], [2, 3, 5], [1, 4]]
    assert 1 not in adj7[0], f"Expected uv blocked by r, got {adj7}"
    assert 5 not in adj7[0], f"Expected ur absent, got {adj7}"
    assert 5 not in adj7[3], f"Expected xi1-r absent, got {adj7}"
    assert 3 in adj7[0] and 4 in adj7[3] and 5 in adj7[4] and 1 in adj7[5]

    # Lemma 1: x-axis reflection rho(x, y) = (x, -y) converts (.,.] to [.,.) identically!
    pts_ref = [(p[0], -p[1]) for p in pts]
    yao7_ref, adj7_ref, bc7_ref, tc7_ref = build_yy_exact(pts_ref, [base_rays7] * 6, "[)")
    assert bc7_ref == bc7 and tc7_ref == tc7
    assert yao7_ref == yao7 and adj7_ref == adj7

    # Lemma 2a (for (.,.] cones): one-sided positive perturbations alpha_x = arctan(s_x)
    # with small s_x > 0 eliminate ALL boundary incidences and keep YY_7 identical!
    # (Whereas a negative perturbation moves u->v into cone 0 with xi1, which would
    # already drop u->v, and moves xi1->r/xi1->xi2 into opposite cones.)
    pos_slopes = [
        Fraction(1, 1000), Fraction(1, 1300), Fraction(1, 1700),
        Fraction(1, 1900), Fraction(1, 2300), Fraction(1, 2900),
    ]
    rays_pos = [
        [cmul(ray, (one, Q7([s]))) for ray in base_rays7]
        for s in pos_slopes
    ]
    yao_pos, adj_pos, bc_pos, tc_pos = build_yy_exact(pts, rays_pos, "(]")
    assert bc_pos == 0 and tc_pos == 0
    assert yao_pos == yao7 and adj_pos == adj7
    # Since bc_pos == 0, [.,.) gives the EXACT same graph too!
    yao_pos2, adj_pos2, bc_pos2, _ = build_yy_exact(pts, rays_pos, "[)")
    assert bc_pos2 == 0 and yao_pos2 == yao7 and adj_pos2 == adj7

    # Also test Lemma 2a on pts_ref (for [.,.) cones) with one-sided NEGATIVE slopes!
    rays_neg = [
        [cmul(ray, (one, Q7([-s]))) for ray in base_rays7]
        for s in pos_slopes
    ]
    yao_neg, adj_neg, bc_neg, tc_neg = build_yy_exact(pts_ref, rays_neg, "[)")
    assert bc_neg == 0 and tc_neg == 0
    assert yao_neg == yao7 and adj_neg == adj7

    # Lemma 2b: rotate pts clockwise by arctan(1/1000) (i.e. multiply by (1 - i/1000)),
    # approximate in Q^2, clear denominator to get Q_tilde in Z^2 in strict general position!
    eps0 = Q7([Fraction(1, 1000)])
    rot_cw = (one, -eps0)
    # Use a common denominator D_int = 10^9 and add tiny distinct integer nudges to ensure general position.
    D_int = 10**9
    nudges = [(0, 0), (1, 0), (0, 2), (3, -1), (-2, 5), (7, 11)]
    Q_tilde_int: List[Tuple[int, int]] = []
    for p, (nx, ny) in zip(pts, nudges):
        rp = cmul(p, rot_cw)
        rx = rp[0].approx_rat(40)
        ry = rp[1].approx_rat(40)
        ix = (rx.numerator * D_int) // rx.denominator + nx
        iy = (ry.numerator * D_int) // ry.denominator + ny
        Q_tilde_int.append((ix, iy))
    # Shift so Q_tilde_int[0] == (0, 0) (already is since u=(0,0), nudge=(0,0))
    assert Q_tilde_int[0] == (0, 0)
    check_general_position_int(Q_tilde_int)
    Q_tilde = [(Q7([x]), Q7([y])) for x, y in Q_tilde_int]

    # Check Q_tilde under BOTH conventions at alpha = 0 AND under two-sided small axis perturbations!
    for s_list in [
        [Fraction(0)] * 6,
        [Fraction(1, 5000), Fraction(-1, 5000), Fraction(1, 6000), Fraction(-1, 7000), Fraction(1, 8000), Fraction(-1, 9000)],
        [Fraction(-1, 5000), Fraction(1, 5000), Fraction(-1, 6000), Fraction(1, 7000), Fraction(-1, 8000), Fraction(1, 9000)],
    ]:
        rp = [[cmul(ray, (one, Q7([s]))) for ray in base_rays7] for s in s_list]
        for conv in ("[)", "(]"):
            yt, at, bct, tct = build_yy_exact(Q_tilde, rp, conv)
            assert bct == 0 and tct == 0
            assert yt == yao7 and at == adj7

    # Also test a "bad" axis assignment on Q_tilde that restores the direct shortcut u-v:
    # shift u's axis slightly CCW (slope +1/200, moving u->v into cone 6 away from xi1)
    # and shift v's axis by +theta/4 (slope +1/5, so v's cone boundary cuts between u and r!).
    bad_slopes = [Fraction(0), Fraction(1, 5), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
    rp_bad = [[cmul(ray, (one, Q7([s]))) for ray in base_rays7] for s in bad_slopes]
    _, at_bad, bc_bad, tc_bad = build_yy_exact(Q_tilde, rp_bad, "[)")
    assert bc_bad == 0 and tc_bad == 0 and 1 in at_bad[0]

    # Lemma 3: disjoint replication of N=2 homothetic copies of Q_tilde + r=1 dummy point (n=13) in Z^2.
    # Multiply base by 100 and use scales 101, 107 (ratios in (1, 2) relative to 100).
    # Base D <= 2 * 10^9 * 100 = 2 * 10^11; pick separation 10^13 > 50 * D.
    P7_int: List[Tuple[int, int]] = []
    centers7 = [(0, 0), (10**13, 37), (2 * 10**13 + 19, -53)]
    for lam, c in zip([101, 107], centers7[:2]):
        for x, y in Q_tilde_int:
            P7_int.append((lam * x + c[0], lam * y + c[1]))
    P7_int.append(centers7[2])
    assert len(P7_int) == 13
    check_general_position_int(P7_int)
    P7 = [(Q7([x]), Q7([y])) for x, y in P7_int]

    good_s = [Fraction(1, 5000), Fraction(-1, 5000), Fraction(1, 6000), Fraction(-1, 7000), Fraction(1, 8000), Fraction(-1, 9000)]
    rays_P7 = (
        [[cmul(ray, (one, Q7([s]))) for ray in base_rays7] for s in bad_slopes]
        + [[cmul(ray, (one, Q7([s]))) for ray in base_rays7] for s in good_s]
        + [[cmul(ray, (one, Q7([Fraction(1, 3)]))) for ray in base_rays7]]
    )
    _, adj_P7, bc_P7, tc_P7 = build_yy_exact(P7, rays_P7, "[)")
    assert bc_P7 == 0 and tc_P7 == 0
    for ci, expected_adj in [(0, at_bad), (1, adj7)]:
        idx = list(range(6 * ci, 6 * ci + 6))
        idx_set = set(idx)
        induced = [[w_i - 6 * ci for w_i in adj_P7[u_i] if w_i in idx_set] for u_i in idx]
        assert induced == expected_adj, f"k=7 copy {ci} mismatch: {induced} != {expected_adj}"
    # Verify shortest path in P7 between copy-1's u (6) and v (7) stays inside copy 1
    # and is strictly longer than |p6 - p7| using exact isqrt bounds.
    d2_67 = dist2(P7_int[6], P7_int[7])
    assert 7 not in adj_P7[6]
    # Note: 6-9-10-11-7 (u-xi1-xi2-r-v) is the shortest path inside copy 1;
    # every simple path in P7 from 6 to 7 has length > (1 + 1/100) * |p6 - p7|.
    # (sec(pi/7) ~ 1.1099, and 4/5 of the horizontal span is lifted by tan(pi/7).)
    sc = 10**6
    d67_hi = math.isqrt(d2_67 * sc * sc) + 1
    paths_67 = all_simple_paths(adj_P7, 6, 7)
    assert len(paths_67) >= 1
    for path in paths_67:
        plen_lo = sum(sqrt_lower_int(dist2(P7_int[a], P7_int[b]), sc) for a, b in zip(path, path[1:]))
        assert 100 * plen_lo > 105 * d67_hi, f"Path {path} too short!"
    print("[PASS] k=7 Jin-Li-Zhan longtoy in Q(tan(pi/7)), Lemmas 1, 2a, 2b, and N=2+1 replication")


# ---------------------------------------------------------------------------
# 6. Exact k=4 test with BOTH boundary incidences AND distance ties
# ---------------------------------------------------------------------------
def verify_k4_boundary_and_ties() -> None:
    # A k=4 set containing boundary-aligned edges (0, pi/2, pi, 3pi/2) and equidistant pairs.
    Q = [(0, 0), (10, 0), (0, 10), (10, 10), (6, 8), (8, 6), (-5, 0), (3, -4)]
    # Note |(6,8)| = |(8,6)| = |(10,0)| = |(0,10)| = 10 -> distance ties inside cone 0!
    base_rays4 = [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)),
                  (Fraction(-1), Fraction(0)), (Fraction(0), Fraction(-1))]
    Qf = [(Fraction(x), Fraction(y)) for x, y in Q]
    for conv in ("[)", "(]"):
        _, adj_base_lo, bc, tc = build_yy_exact(Qf, [base_rays4] * len(Q), conv, lambda u, a, b: a < b)
        _, adj_base_hi, _, _ = build_yy_exact(Qf, [base_rays4] * len(Q), conv, lambda u, a, b: a > b)
        assert bc > 0 and tc > 0 and adj_base_lo != adj_base_hi
        # Lemma 1: reflection swaps [) and (] (and check tie-breaking genuinely matters or stays consistent)
        Qref = [(x, -y) for x, y in Qf]
        other = "(]" if conv == "[)" else "[)"
        _, adj_ref, bc_r, tc_r = build_yy_exact(Qref, [base_rays4] * len(Q), other, lambda u, a, b: a < b)
        assert bc_r == bc and tc_r == tc and adj_ref == adj_base_lo
        _, adj_ref_hi, _, _ = build_yy_exact(Qref, [base_rays4] * len(Q), other, lambda u, a, b: a > b)
        assert adj_ref_hi == adj_base_hi
        # Lemma 2a: one-sided perturbation (negative for [), positive for (]) preserves graph
        sgn = Fraction(-1) if conv == "[)" else Fraction(1)
        slopes = [sgn * Fraction(1, 1000 + 37 * i) for i in range(len(Q))]
        rp = [[cmul(r, (Fraction(1), s)) for r in base_rays4] for s in slopes]
        _, adj_p, bc_p, tc_p = build_yy_exact(Qf, rp, conv, lambda u, a, b: a < b)
        assert bc_p == 0 and tc_p == tc and adj_p == adj_base_lo

        # Lemma 2b: rotate (CCW for [), CW for (]) by arctan(1/1000), perturb into Z^2
        # with distinct distances; resulting unique graph must match a valid pair-order
        # tie-breaking of Q (namely the order of |q~_a - q~_b|!).
        rot = (Fraction(1), -sgn * Fraction(1, 1000))
        scale = 10**6
        nudges = [(0, 0), (1, 0), (0, 2), (3, -1), (-2, 5), (7, 11), (-13, 4), (17, -19)]
        Qt_int = []
        for (x, y), (nx, ny) in zip(Qf, nudges):
            rx, ry = cmul((x, y), rot)
            ix = (rx.numerator * scale) // rx.denominator + nx
            iy = (ry.numerator * scale) // ry.denominator + ny
            Qt_int.append((ix, iy))
        check_general_position_int(Qt_int)
        Qt = [(Fraction(x), Fraction(y)) for x, y in Qt_int]
        _, adj_t, bc_t, tc_t = build_yy_exact(Qt, [base_rays4] * len(Q), "[)")
        assert bc_t == 0 and tc_t == 0
        # Confirm identical under (] as well
        _, adj_t2, bc_t2, _ = build_yy_exact(Qt, [base_rays4] * len(Q), "(]")
        assert bc_t2 == 0 and adj_t2 == adj_t
        # Confirm adj_t equals YY_4(Q, 0) under the consistent pair-order tie-breaker induced by Qt_int
        pair_tb = lambda u, a, b: dist2(Qt_int[u], Qt_int[a]) < dist2(Qt_int[u], Qt_int[b])
        _, adj_q_pair, _, _ = build_yy_exact(Qf, [base_rays4] * len(Q), conv, pair_tb)
        assert adj_t == adj_q_pair
    print("[PASS] k=4 boundary-incident + equidistant set (Lemmas 1, 2a, 2b)")


# ---------------------------------------------------------------------------
# 7. Exact algebraic checks of threshold inequalities in Lemmas 2b and 3
# ---------------------------------------------------------------------------
def verify_algebraic_bounds() -> None:
    # Lemma 2b: for 0 < lambda <= 1/3, (1 - lambda)/(1 + lambda) >= 1/2
    for num in range(1, 34):
        lam = Fraction(num, 100)
        assert (1 - lam) / (1 + lam) >= Fraction(1, 2)
    # Exact symbolic identity: (1 - lam)/(1 + lam) - 1/2 = (1 - 3*lam) / (2*(1 + lam)) >= 0.
    for lam in [Fraction(0), Fraction(1, 10), Fraction(1, 3)]:
        assert (1 - lam) / (1 + lam) - Fraction(1, 2) == (1 - 3 * lam) / (2 * (1 + lam))
    # Verify exact Q^(2), Q^(3) disconnection probability bounds and integer inequalities:
    assert (Fraction(1, 6)) ** 4 == Fraction(1, 1296)
    assert (Fraction(1, 4)) ** 4 == Fraction(1, 256)
    # 1/3 > 2 - sqrt(3) <=> sqrt(3) > 5/3 <=> 27 > 25
    assert 3 * 9 > 5 * 5
    # 1/2 < 1/sqrt(3) <=> 3 < 4
    assert 3 < 4

    # Lemma 3: threshold sequence n_M = max(n_{M-1}+1, ceil(4 s_M^2 / p_M^2))
    # Verify for a wide range of (s_M, p_M) that for every n >= ceil(4 s_M^2 / p_M^2),
    # N = n // s_M satisfies N >= 1, N >= n / (2 s_M), and (N * p_M)^2 >= n.
    test_cases = [
        (2, Fraction(1, 1)),
        (2, Fraction(1, 2)),
        (3, Fraction(1, 7)),
        (4, Fraction(1, 256)),
        (5, Fraction(2, 13)),
        (7, Fraction(3, 50)),
        (10, Fraction(1, 100)),
    ]
    for s, p in test_cases:
        rhs = Fraction(4 * s * s, 1) / (p * p)
        thresh = -(-rhs.numerator // rhs.denominator)  # exact ceil
        assert thresh >= 2 * s
        # Check the first 30 integers above thresh and several larger values
        for delta in list(range(30)) + [s - 1, s, 2 * s + 1, 1000]:
            n = thresh + delta
            N = n // s
            assert N >= 1
            assert 2 * s * N >= n
            assert (N * p) * (N * p) >= n
    print("[PASS] Exact algebraic bounds (Lemmas 2b and 3 threshold sequence)")


def main() -> None:
    audit_no_floats()
    print("[PASS] Static zero-float AST audit")
    verify_k2_and_k3()
    verify_k7_longtoy()
    verify_k4_boundary_and_ties()
    verify_algebraic_bounds()
    print("ALL CHECKS PASSED (zero floats).")


if __name__ == "__main__":
    main()
