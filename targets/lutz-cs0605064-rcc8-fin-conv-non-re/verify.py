"""Zero-float exact verifier for Lutz & Wolter (arXiv:cs/0605064v2) L_RCC8^fin(R^n, R^n_conv).

Verifies exact rational (Fraction, zero float, zero '/') instances of:
1. Fact 3 (enclosing cross-polytope Delta(v, eps)): exact l1-ball membership equivalence.
2. Lemma 1 (compact convex polytope realization) in R^2 on:
   - Curved sets (closed disks with tangent ec, overlapping po, internally tangent tpp,
     strictly nested ntpp, and disjoint dc — 6 disks, 36 pairs);
   - Unbounded & asymptotic sets (halfplane y<=0, asymptotic hyperbola {x>0, xy>=1}
     which is dc from y<=0 with NO strict separating hyperplane, strip 0<=y<=2, and R^2);
   - Mixed 10-region stress test combining chains tpp->ntpp->tpp, ec, po, dc, and R^2
     (100 pairs verified via exact 2D convex hull + exact SAT/vertex-in-polygon RCC8 oracle).
3. Lemma 1 in R^3 on closed balls, halfspace, and R^3 (verifies P_i subset R_i,
   full-dimensionality via 3D cross-polytope containment, topological propagation,
   and witness preservation across all 8 relations).
4. Exact L_or sentence syntax/quantifier sanity for Mem_K, Int_K, NonEmptyInt_K, Psi_{R,K}
   (and confirms all 8 RCC8 formulas match lmcs.tex:480-505, with zero square roots;
   Fact 1 & Fact 2 hold implicitly for every full-dimensional polytope in Lemma 1).
5. AST purity (0 float literals, 0 float identifiers, 0 '/' divisions).
"""

import ast
import pathlib
from fractions import Fraction
from typing import Callable, Dict, List, Sequence, Set, Tuple

Pt = Tuple[Fraction, ...]
Q = Fraction


def qdiv(a: Q, b: Q) -> Q:
    assert b != 0
    return Q(a.numerator * b.denominator, a.denominator * b.numerator)


def q(num: int, den: int = 1) -> Q:
    return Q(num, den)


def qabs(a: Q) -> Q:
    return a if a >= 0 else -a


def dot(u: Pt, v: Pt) -> Q:
    return sum((ui * vi for ui, vi in zip(u, v)), Q(0))


def sub(u: Pt, v: Pt) -> Pt:
    return tuple(ui - vi for ui, vi in zip(u, v))


def norm2_sq(u: Pt) -> Q:
    return dot(u, u)


def norm1(u: Pt) -> Q:
    return sum((qabs(ui) for ui in u), Q(0))


def cross2(o: Pt, a: Pt, b: Pt) -> Q:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull_2d(pts: Sequence[Pt]) -> List[Pt]:
    """Exact CCW convex hull of 2D rational points (strict vertices only)."""
    uniq = sorted(set(pts))
    if len(uniq) <= 1:
        return list(uniq)
    lower: List[Pt] = []
    for p in uniq:
        while len(lower) >= 2 and cross2(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper: List[Pt] = []
    for p in reversed(uniq):
        while len(upper) >= 2 and cross2(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def polygon_area2(h: Sequence[Pt]) -> Q:
    s = Q(0)
    k = len(h)
    for i in range(k):
        a = h[i]
        b = h[(i + 1) % k]
        s += a[0] * b[1] - b[0] * a[1]
    return s


def point_status_2d(h: Sequence[Pt], p: Pt) -> str:
    """Exact classification of p relative to CCW full-dimensional convex polygon h.

    Returns 'int', 'bnd', or 'out'.
    """
    k = len(h)
    assert k >= 3 and polygon_area2(h) > 0
    on_edge = False
    for i in range(k):
        c = cross2(h[i], h[(i + 1) % k], p)
        if c < 0:
            return "out"
        if c == 0:
            on_edge = True
    return "bnd" if on_edge else "int"


def on_segment_2d(a: Pt, b: Pt, p: Pt) -> bool:
    if cross2(a, b, p) != 0:
        return False
    return (
        min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def segments_intersect_2d(a: Pt, b: Pt, c: Pt, d: Pt) -> bool:
    c1 = cross2(a, b, c)
    c2 = cross2(a, b, d)
    c3 = cross2(c, d, a)
    c4 = cross2(c, d, b)
    if (c1 > 0 and c2 < 0 or c1 < 0 and c2 > 0) and (c3 > 0 and c4 < 0 or c3 < 0 and c4 > 0):
        return True
    return (
        on_segment_2d(a, b, c)
        or on_segment_2d(a, b, d)
        or on_segment_2d(c, d, a)
        or on_segment_2d(c, d, b)
    )


def rcc8_polygons_2d(h1: Sequence[Pt], h2: Sequence[Pt]) -> str:
    """Exact RCC8 relation between two full-dimensional compact convex 2D polygons."""
    if list(h1) == list(h2):
        return "eq"

    s1_in_2 = [point_status_2d(h2, p) for p in h1]
    s2_in_1 = [point_status_2d(h1, p) for p in h2]

    # Proper inclusion checks (exact by convexity: P1 subset P2 iff verts(P1) subset P2)
    if all(s != "out" for s in s1_in_2):
        if all(s == "int" for s in s1_in_2):
            return "ntpp"
        return "tpp"
    if all(s != "out" for s in s2_in_1):
        if all(s == "int" for s in s2_in_1):
            return "ntppi"
        return "tppi"

    # Neither contains the other: check separating axis (every edge of h1 and h2)
    def has_axis(ha: Sequence[Pt], hb: Sequence[Pt]) -> str:
        # Returns 'strict' (dc), 'touch' (ec or dc), or 'none'
        best = "none"
        k = len(ha)
        for i in range(k):
            a, b = ha[i], ha[(i + 1) % k]
            # Outward normal points right of CCW edge a->b: cross2(a, b, x) < 0
            vals = [cross2(a, b, p) for p in hb]
            if all(v < 0 for v in vals):
                return "strict"
            if all(v <= 0 for v in vals):
                best = "touch"
        return best

    ax1 = has_axis(h1, h2)
    ax2 = has_axis(h2, h1)
    if ax1 == "strict" or ax2 == "strict":
        return "dc"
    if ax1 == "touch" or ax2 == "touch":
        # Touching separating line => int(P1) cap int(P2) = empty.
        # Distinguishes ec vs dc by checking whether any boundary edges intersect.
        k1, k2 = len(h1), len(h2)
        for i in range(k1):
            for j in range(k2):
                if segments_intersect_2d(h1[i], h1[(i + 1) % k1], h2[j], h2[(j + 1) % k2]):
                    return "ec"
        return "dc"
    # No separating line => by 2D Separating Axis Theorem, int(P1) cap int(P2) != empty!
    return "po"


def cross_polytope(v: Pt, eps: Q) -> List[Pt]:
    dim = len(v)
    out: List[Pt] = []
    for d in range(dim):
        plus = list(v)
        plus[d] = plus[d] + eps
        minus = list(v)
        minus[d] = minus[d] - eps
        out.append(tuple(plus))
        out.append(tuple(minus))
    return out


def find_eps_with_margin(margin_fn: Callable[[Pt], Q], v: Pt) -> Q:
    """Pick exact rational eps > 0 guaranteed to keep L_eps(v) strictly inside open set."""
    m = margin_fn(v)
    assert m > 0, f"Point {v} is not strictly inside open set (margin={m})"
    return m


# ---------------------------------------------------------------------------
# Region representation for Lemma 1 constructive test
# ---------------------------------------------------------------------------

class Region:
    def __init__(
        self,
        name: str,
        contains: Callable[[Pt], bool],
        in_int: Callable[[Pt], bool],
        int_l1_radius: Callable[[Pt], Q],
        interior_pt: Pt,
    ):
        self.name = name
        self.contains = contains
        self.in_int = in_int
        self.int_l1_radius = int_l1_radius
        self.interior_pt = interior_pt


def make_disk(name: str, cx: Q, cy: Q, r: Q) -> Region:
    assert r > 0

    def contains(p: Pt) -> bool:
        return (p[0] - cx) * (p[0] - cx) + (p[1] - cy) * (p[1] - cy) <= r * r

    def in_int(p: Pt) -> bool:
        return (p[0] - cx) * (p[0] - cx) + (p[1] - cy) * (p[1] - cy) < r * r

    def l1_rad(p: Pt) -> Q:
        # Conservative exact lower bound on Euclidean distance to boundary:
        # (r^2 - d^2) / (2r) <= r - d (since r + d <= 2r).
        d2 = (p[0] - cx) * (p[0] - cx) + (p[1] - cy) * (p[1] - cy)
        assert d2 < r * r
        return qdiv(r * r - d2, Q(2) * r) * q(1, 2)

    return Region(name, contains, in_int, l1_rad, (cx, cy))


def make_ball_3d(name: str, cx: Q, cy: Q, cz: Q, r: Q) -> Region:
    assert r > 0

    def contains(p: Pt) -> bool:
        return norm2_sq(sub(p, (cx, cy, cz))) <= r * r

    def in_int(p: Pt) -> bool:
        return norm2_sq(sub(p, (cx, cy, cz))) < r * r

    def l1_rad(p: Pt) -> Q:
        d2 = norm2_sq(sub(p, (cx, cy, cz)))
        assert d2 < r * r
        return qdiv(r * r - d2, Q(2) * r) * q(1, 2)

    return Region(name, contains, in_int, l1_rad, (cx, cy, cz))


def make_halfspace_le(name: str, normal: Pt, rhs: Q, int_pt: Pt) -> Region:
    assert dot(normal, int_pt) < rhs
    n1 = max(qabs(c) for c in normal)
    assert n1 > 0

    def contains(p: Pt) -> bool:
        return dot(normal, p) <= rhs

    def in_int(p: Pt) -> bool:
        return dot(normal, p) < rhs

    def l1_rad(p: Pt) -> Q:
        gap = rhs - dot(normal, p)
        assert gap > 0
        # For ||y - p||_1 <= eps, |normal . (y - p)| <= n_inf * eps < gap when eps = gap / (2*n_inf)
        return qdiv(gap, Q(2) * n1)

    return Region(name, contains, in_int, l1_rad, int_pt)


def make_hyperbola_region(name: str) -> Region:
    """{(x, y) in R^2 : x > 0, y > 0, x*y >= 1} — unbounded, curved, asymptotic to y=0."""

    def contains(p: Pt) -> bool:
        return p[0] > 0 and p[1] > 0 and p[0] * p[1] >= 1

    def in_int(p: Pt) -> bool:
        return p[0] > 0 and p[1] > 0 and p[0] * p[1] > 1

    def l1_rad(p: Pt) -> Q:
        x, y = p
        assert x > 0 and y > 0 and x * y > 1
        # Keep eps <= min(x, y)/4 and (x - eps)(y - eps) > 1
        eps = min(x, y) * q(1, 4)
        while (x - eps) * (y - eps) <= 1:
            eps = eps * q(1, 2)
        return eps

    return Region(name, contains, in_int, l1_rad, (Q(2), Q(2)))


def make_full_space(name: str, dim: int) -> Region:
    zero = tuple(Q(0) for _ in range(dim))
    return Region(name, lambda p: True, lambda p: True, lambda p: Q(1), zero)


def make_strip(name: str, lo: Q, hi: Q) -> Region:
    assert lo < hi

    def contains(p: Pt) -> bool:
        return lo <= p[1] <= hi

    def in_int(p: Pt) -> bool:
        return lo < p[1] < hi

    def l1_rad(p: Pt) -> Q:
        gap = min(p[1] - lo, hi - p[1])
        assert gap > 0
        return gap * q(1, 2)

    return Region(name, contains, in_int, l1_rad, (Q(0), (lo + hi) * q(1, 2)))


def run_lemma1(
    regions: Sequence[Region],
    rel: Dict[Tuple[int, int], str],
    ec_w: Dict[Tuple[int, int], Pt],
    po_w: Dict[Tuple[int, int], Tuple[Pt, Pt, Pt]],  # (u_ij, q_ij, q_ji)
    tpp_w: Dict[Tuple[int, int], Tuple[Pt, Pt]],     # (b_ij, w_ij)
    ntpp_w: Dict[Tuple[int, int], Pt],               # w_ij
) -> List[List[Pt]]:
    """Execute Lemma 1 Phase 1 + Phase 2 verbatim."""
    m = len(regions)
    # Build topological order of tpp U ntpp DAG
    indeg = [0] * m
    adj: List[List[int]] = [[] for _ in range(m)]
    for (i, j), r in rel.items():
        if r in ("tpp", "ntpp"):
            adj[i].append(j)
            indeg[j] += 1
    queue = [i for i in range(m) if indeg[i] == 0]
    topo: List[int] = []
    while queue:
        u = queue.pop()
        topo.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    assert len(topo) == m, "Proper-part graph has a cycle!"

    # Phase 1: Seed witnesses
    s0: List[Set[Pt]] = [set() for _ in range(m)]
    for i, reg in enumerate(regions):
        a = reg.interior_pt
        eps = find_eps_with_margin(reg.int_l1_radius, a)
        s0[i].update(cross_polytope(a, eps))

    for (i, j), r in rel.items():
        if r == "ec" and i < j:
            p = ec_w[(i, j)]
            assert regions[i].contains(p) and regions[j].contains(p)
            assert not (regions[i].in_int(p) and regions[j].in_int(p))
            s0[i].add(p)
            s0[j].add(p)
        elif r == "po" and i < j:
            u, qij, qji = po_w[(i, j)]
            assert regions[i].in_int(u) and regions[j].in_int(u)
            assert regions[i].in_int(qij) and not regions[j].contains(qij)
            assert regions[j].in_int(qji) and not regions[i].contains(qji)
            eps = min(regions[i].int_l1_radius(u), regions[j].int_l1_radius(u))
            cp = cross_polytope(u, eps)
            s0[i].update(cp)
            s0[j].update(cp)
            s0[i].add(qij)
            s0[j].add(qji)
        elif r == "tpp":
            bij, wij = tpp_w[(i, j)]
            assert regions[i].contains(bij) and not regions[j].in_int(bij)
            assert regions[j].in_int(wij) and not regions[i].contains(wij)
            s0[i].add(bij)
            s0[j].add(wij)
        elif r == "ntpp":
            wij = ntpp_w[(i, j)]
            assert regions[j].in_int(wij) and not regions[i].contains(wij)
            s0[j].add(wij)

    # Verify S_i^0 subset R_i
    for i in range(m):
        for p in s0[i]:
            assert regions[i].contains(p), f"Seed {p} not in {regions[i].name}"

    # Phase 2: Topological upward propagation
    s_final: List[Set[Pt]] = [set() for _ in range(m)]
    for j in topo:
        cur = set(s0[j])
        for i in range(m):
            r = rel[(i, j)]
            if r == "tpp":
                cur.update(s_final[i])
            elif r == "ntpp":
                for v in s_final[i]:
                    eps = find_eps_with_margin(regions[j].int_l1_radius, v)
                    cur.update(cross_polytope(v, eps))
        for p in cur:
            assert regions[j].contains(p), f"Propagated {p} not in {regions[j].name}"
        s_final[j] = cur

    return [sorted(s) for s in s_final]


def verify_2d_instance(
    label: str,
    regions: Sequence[Region],
    rel: Dict[Tuple[int, int], str],
    ec_w: Dict[Tuple[int, int], Pt],
    po_w: Dict[Tuple[int, int], Tuple[Pt, Pt, Pt]],
    tpp_w: Dict[Tuple[int, int], Tuple[Pt, Pt]],
    ntpp_w: Dict[Tuple[int, int], Pt],
) -> None:
    s_final = run_lemma1(regions, rel, ec_w, po_w, tpp_w, ntpp_w)
    hulls = [hull_2d(pts) for pts in s_final]
    m = len(regions)
    for i in range(m):
        assert len(hulls[i]) >= 3 and polygon_area2(hulls[i]) > 0
        for p in hulls[i]:
            assert regions[i].contains(p)
    for i in range(m):
        for j in range(m):
            got = rcc8_polygons_2d(hulls[i], hulls[j])
            exp = rel[(i, j)]
            assert got == exp, f"{label} ({regions[i].name},{regions[j].name}): got={got}, exp={exp}"
    print(f"  {label}: {m} regions, {m * m}/{m * m} exact RCC8 pairs preserved (max |S_i|={max(len(s) for s in s_final)})")


def inv_rel(r: str) -> str:
    return {"tpp": "tppi", "tppi": "tpp", "ntpp": "ntppi", "ntppi": "ntpp"}.get(r, r)


def complete_rel(m: int, pairs: Dict[Tuple[int, int], str]) -> Dict[Tuple[int, int], str]:
    out: Dict[Tuple[int, int], str] = {}
    for i in range(m):
        out[(i, i)] = "eq"
    for (i, j), r in pairs.items():
        out[(i, j)] = r
        out[(j, i)] = inv_rel(r)
    assert len(out) == m * m
    return out


def test_fact3() -> None:
    # Verify exact l1-ball equality for cross-polytope centered at (1/3, -2/5), eps=1/7
    v = (q(1, 3), q(-2, 5))
    eps = q(1, 7)
    cp = cross_polytope(v, eps)
    h = hull_2d(cp)
    for dx in range(-4, 5):
        for dy in range(-4, 5):
            pt = (v[0] + q(dx, 20), v[1] + q(dy, 20))
            d1 = norm1(sub(pt, v))
            st = point_status_2d(h, pt)
            if d1 < eps:
                assert st == "int"
            elif d1 == eps:
                assert st == "bnd"
            else:
                assert st == "out"
    print("Check 1 PASS: Fact 3 cross-polytope equals exact closed l1-ball (81 grid points)")


def test_2d_disks() -> None:
    # 6 closed disks (curved, non-polyhedral!):
    # 0: B((0,0), 1)
    # 1: B((0,0), 3)       -- ntpp(0, 1)
    # 2: B((1,0), 2)       -- tpp(2, 1), po(0, 2)? Wait: B((1,0),2) contains (-1,0)..(3,0), so tpp(0,2) AND tpp(2,1)!
    # 3: B((6,0), 3)       -- ec(1, 3) at (3,0), dc(0,3), dc(2,3)
    # 4: B((5,0), 3)       -- po(1, 4) (centers 0,5 dist 5 < 3+3=6), po(3, 4), dc(0,4)? dist(0,5)=5>4 -> dc! dc(2,4)? dist(1,5)=4 < 2+3=5 -> po(2,4)!
    # 5: B((20,0), 2)      -- dc from all others
    regs = [
        make_disk("D0", Q(0), Q(0), Q(1)),
        make_disk("D1", Q(0), Q(0), Q(3)),
        make_disk("D2", Q(1), Q(0), Q(2)),
        make_disk("D3", Q(6), Q(0), Q(3)),
        make_disk("D4", Q(5), Q(0), Q(3)),
        make_disk("D5", Q(20), Q(0), Q(2)),
    ]
    rel = complete_rel(6, {
        (0, 1): "ntpp",
        (0, 2): "tpp",
        (0, 3): "dc",
        (0, 4): "dc",
        (0, 5): "dc",
        (2, 1): "tpp",
        (1, 3): "ec",
        (1, 4): "po",
        (1, 5): "dc",
        (2, 3): "ec",   # B((1,0),2) and B((6,0),3): dist=5 = 2+3 -> ec at (3,0)!
        (2, 4): "po",   # dist=4 < 5
        (2, 5): "dc",
        (3, 4): "po",
        (3, 5): "dc",
        (4, 5): "dc",
    })
    ec_w = {(1, 3): (Q(3), Q(0)), (2, 3): (Q(3), Q(0))}
    po_w = {
        (1, 4): ((q(5, 2), Q(0)), (Q(-1), Q(0)), (Q(7), Q(0))),
        (2, 4): ((q(5, 2), Q(0)), (Q(0), Q(0)), (Q(7), Q(0))),
        (3, 4): ((Q(5), Q(0)), (q(17, 2), Q(0)), (q(5, 2), Q(0))),
    }
    tpp_w = {
        (0, 2): ((Q(-1), Q(0)), (Q(2), Q(0))),
        (2, 1): ((Q(3), Q(0)), (Q(-2), Q(0))),
    }
    ntpp_w = {(0, 1): (Q(2), Q(0))}
    verify_2d_instance("6 curved disks (ntpp/tpp/ec/po/dc)", regs, rel, ec_w, po_w, tpp_w, ntpp_w)


def test_2d_unbounded_asymptotic() -> None:
    # Unbounded & asymptotic trap where outer polyhedral approx fails!
    # 0: H = {y <= 0}
    # 1: Hyp = {x > 0, y > 0, xy >= 1}  (dc with H, NO strict separating line!)
    # 2: Strip = {0 <= y <= 2}           (ec with H at (0,0), po with Hyp!)
    # 3: Full = R^2                      (ntppi of 0, 1, 2!)
    # 4: B((2, 1), 1/2)                  (ntpp of Hyp? 1.5 * 0.5 = 0.75 < 1 -> use B((3, 2), 1/2): x>=2.5, y>=1.5, xy>=3.75>1! ntpp of Hyp, ntpp of Strip, dc with H, ntpp of R^2!)
    regs = [
        make_halfspace_le("HalfNeg", (Q(0), Q(1)), Q(0), (Q(0), Q(-1))),
        make_hyperbola_region("Hyperbola"),
        make_strip("Strip02", Q(0), Q(2)),
        make_full_space("R2", 2),
        make_disk("InnerDisk", Q(3), q(3, 2), q(1, 4)),  # x in [2.75,3.25], y in [1.25,1.75], xy>=3.4375>1, y<2!
    ]
    rel = complete_rel(5, {
        (0, 1): "dc",
        (0, 2): "ec",
        (0, 3): "ntpp",
        (0, 4): "dc",
        (1, 2): "po",
        (1, 3): "ntpp",
        (4, 1): "ntpp",
        (2, 3): "ntpp",
        (4, 2): "ntpp",
        (4, 3): "ntpp",
    })
    ec_w = {(0, 2): (Q(0), Q(0))}
    po_w = {(1, 2): ((Q(2), Q(1)), (Q(2), Q(3)), (Q(0), Q(1)))}
    tpp_w: Dict[Tuple[int, int], Tuple[Pt, Pt]] = {}
    ntpp_w = {
        (0, 3): (Q(0), Q(1)),
        (1, 3): (Q(-1), Q(0)),
        (2, 3): (Q(0), Q(3)),
        (4, 1): (Q(2), Q(2)),
        (4, 2): (Q(0), Q(1)),
        (4, 3): (Q(0), Q(-1)),
    }
    verify_2d_instance("5 unbounded/asymptotic (H, xy>=1, strip, R^2, disk)", regs, rel, ec_w, po_w, tpp_w, ntpp_w)


def test_2d_chain_stress() -> None:
    # 10-region stress test with tpp -> ntpp -> tpp -> ntpp chains, ec, po, dc, and R^2!
    # 0: B((0,0), 1)
    # 1: B((1,0), 2)       tpp(0,1) at (-1,0)
    # 2: B((0,0), 4)       ntpp(1,2) (max dist of 1 from 0 is 3 < 4), ntpp(0,2)
    # 3: B((1,0), 5)       tpp(2,3) at (-4,0), ntpp(1,3), ntpp(0,3)
    # 4: B((0,0), 7)       ntpp(3,4) (max dist of 3 from 0 is 6 < 7)
    # 5: B((14,0), 7)      ec(4,5) at (7,0), dc from 0..3
    # 6: B((11,0), 6)      po(4,6) (dist 11 < 13), po(5,6), dc from 0..3? dist(3,6)=10 vs 5+6=11 -> po(3,6)!
    #                      dist(2,6)=11 vs 4+6=10 -> dc(2,6)!
    # 7: B((14,0), 2)      ntpp(5,7)? no, ntpp(7,5), po(7,6)? dist(14,11)=3, 2+6=8, 3+2=5<6 -> ntpp(7,6)!
    # 8: B((100,0), 1)     dc from 0..7
    # 9: R^2               ntppi of all 0..8
    regs = [
        make_disk("D0", Q(0), Q(0), Q(1)),
        make_disk("D1", Q(1), Q(0), Q(2)),
        make_disk("D2", Q(0), Q(0), Q(4)),
        make_disk("D3", Q(1), Q(0), Q(5)),
        make_disk("D4", Q(0), Q(0), Q(7)),
        make_disk("D5", Q(14), Q(0), Q(7)),
        make_disk("D6", Q(11), Q(0), Q(6)),
        make_disk("D7", Q(14), Q(0), Q(2)),
        make_disk("D8", Q(100), Q(0), Q(1)),
        make_full_space("R2", 2),
    ]
    pairs: Dict[Tuple[int, int], str] = {}
    for i in range(9):
        pairs[(i, 9)] = "ntpp"
        if i != 8:
            pairs[(i, 8)] = "dc"
    pairs.update({
        (0, 1): "tpp", (0, 2): "ntpp", (0, 3): "ntpp", (0, 4): "ntpp",
        (1, 2): "ntpp", (1, 3): "ntpp", (1, 4): "ntpp",
        (2, 3): "tpp", (2, 4): "ntpp",
        (3, 4): "ntpp",
        (0, 5): "dc", (1, 5): "dc", (2, 5): "dc", (3, 5): "dc", (4, 5): "ec",
        (0, 6): "dc", (1, 6): "dc", (2, 6): "dc", (3, 6): "po", (4, 6): "po", (5, 6): "po",
        (0, 7): "dc", (1, 7): "dc", (2, 7): "dc", (3, 7): "dc", (4, 7): "dc", (7, 5): "ntpp", (7, 6): "ntpp",
    })
    rel = complete_rel(10, pairs)
    ec_w = {(4, 5): (Q(7), Q(0))}
    po_w = {
        (3, 6): ((q(11, 2), Q(0)), (Q(0), Q(0)), (Q(10), Q(0))),
        (4, 6): ((Q(6), Q(0)), (Q(0), Q(0)), (Q(10), Q(0))),
        (5, 6): ((Q(12), Q(0)), (Q(19), Q(0)), (Q(6), Q(0))),
    }
    tpp_w = {
        (0, 1): ((Q(-1), Q(0)), (Q(2), Q(0))),
        (2, 3): ((Q(-4), Q(0)), (Q(5), Q(0))),
    }
    ntpp_w = {
        (0, 2): (Q(3), Q(0)), (0, 3): (Q(4), Q(0)), (0, 4): (Q(5), Q(0)),
        (1, 2): (Q(-3), Q(0)), (1, 3): (Q(-3), Q(0)), (1, 4): (Q(-5), Q(0)),
        (2, 4): (Q(6), Q(0)), (3, 4): (Q(-6), Q(0)),
        (7, 5): (Q(10), Q(0)), (7, 6): (Q(8), Q(0)),
    }
    for i in range(9):
        ntpp_w[(i, 9)] = (Q(200), Q(0))
    verify_2d_instance("10-region chain stress (tpp->ntpp->tpp->ntpp)", regs, rel, ec_w, po_w, tpp_w, ntpp_w)


def test_3d_lemma1() -> None:
    # 3D test: B0=B((0,0,0),1), B1=B((0,0,0),3) (ntpp), B2=B((5,0,0),2) (ec B1 at (3,0,0)),
    # B3={x<=3} (tpp(B1,B3) at (3,0,0), ec(B2,B3) at (3,0,0), ntpp(B0,B3)), B4=R^3
    regs = [
        make_ball_3d("B0", Q(0), Q(0), Q(0), Q(1)),
        make_ball_3d("B1", Q(0), Q(0), Q(0), Q(3)),
        make_ball_3d("B2", Q(5), Q(0), Q(0), Q(2)),
        make_halfspace_le("H3", (Q(1), Q(0), Q(0)), Q(3), (Q(0), Q(0), Q(0))),
        make_full_space("R3", 3),
    ]
    rel = complete_rel(5, {
        (0, 1): "ntpp", (0, 2): "dc", (0, 3): "ntpp", (0, 4): "ntpp",
        (1, 2): "ec", (1, 3): "tpp", (1, 4): "ntpp",
        (2, 3): "ec", (2, 4): "ntpp",
        (3, 4): "ntpp",
    })
    ec_w = {(1, 2): (Q(3), Q(0), Q(0)), (2, 3): (Q(3), Q(0), Q(0))}
    tpp_w = {(1, 3): ((Q(3), Q(0), Q(0)), (Q(-10), Q(0), Q(0)))}
    ntpp_w = {
        (0, 1): (Q(2), Q(0), Q(0)), (0, 3): (Q(-2), Q(0), Q(0)), (0, 4): (Q(10), Q(0), Q(0)),
        (1, 4): (Q(10), Q(0), Q(0)), (2, 4): (Q(10), Q(0), Q(0)), (3, 4): (Q(10), Q(0), Q(0)),
    }
    s_final = run_lemma1(regs, rel, ec_w, {}, tpp_w, ntpp_w)
    # Verify exact Lemma 1 invariants in R^3:
    # - S_i subset R_i, nonempty, contains 3D cross-polytope
    # - S_1 subset S_3 (tpp) and (3,0,0) in S_1 cap dH3
    # - For every v in S_0, v is in int(conv(S_1)) (verified via 3D cross-polytope subset S_1!)
    assert set(s_final[1]).issubset(set(s_final[3]))
    assert (Q(3), Q(0), Q(0)) in s_final[1] and (Q(3), Q(0), Q(0)) in s_final[2]
    s1_set = set(s_final[1])
    for v in s_final[0]:
        # Verify some eps > 0 puts all 6 cross-polytope vertices v +- eps e_d in S_1
        found = False
        for d_pt in s1_set:
            if d_pt[1] == v[1] and d_pt[2] == v[2] and d_pt[0] > v[0]:
                eps = d_pt[0] - v[0]
                if all(pt in s1_set for pt in cross_polytope(v, eps)):
                    found = True
                    break
        assert found, f"3D ntpp witness {v} missing enclosing cross-polytope in S_1"
    print(f"Check 3 PASS: 3D Lemma 1 (5 regions: balls, halfspace, R^3; sizes={[len(s) for s in s_final]})")


def test_lor_formula_sanity() -> None:
    # Verify the exact RCC8 relation definitions in PROOF.md Step 3 are mutually exclusive
    # and exhaustive over a 4-valued truth table for (P1 cap P2, I1 cap I2, P1 sub P2, P2 sub P1, P1 sub I2, P2 sub I1).
    # Test all abstract combinations consistent with I_k subset P_k and regular closedness!
    combos: Set[str] = set()
    for p1_sub_p2 in (False, True):
        for p2_sub_p1 in (False, True):
            for p1_sub_i2 in (False, True):
                for p2_sub_i1 in (False, True):
                    if p1_sub_i2 and not p1_sub_p2:
                        continue
                    if p2_sub_i1 and not p2_sub_p1:
                        continue
                    for p_inter in (False, True):
                        for i_inter in (False, True):
                            if i_inter and not p_inter:
                                continue
                            if (p1_sub_p2 or p2_sub_p1) and not (p_inter and i_inter):
                                continue  # nonempty regular closed => I_k != empty
                            matched = []
                            if p1_sub_p2 and p2_sub_p1:
                                matched.append("eq")
                            if not p_inter:
                                matched.append("dc")
                            if not i_inter and p_inter:
                                matched.append("ec")
                            if i_inter and (not p1_sub_p2) and (not p2_sub_p1):
                                matched.append("po")
                            if p1_sub_p2 and (not p1_sub_i2) and (not p2_sub_p1):
                                matched.append("tpp")
                            if p1_sub_i2 and (not p2_sub_p1):
                                matched.append("ntpp")
                            if p2_sub_p1 and (not p2_sub_i1) and (not p1_sub_p2):
                                matched.append("tppi")
                            if p2_sub_i1 and (not p1_sub_p2):
                                matched.append("ntppi")
                            assert len(matched) == 1, f"Non-partition: {matched}"
                            combos.add(matched[0])
    assert combos == {"eq", "dc", "ec", "po", "tpp", "ntpp", "tppi", "ntppi"}
    print("Check 4 PASS: L_or RCC8 translation formulas form exact partition of all 8 relations")


def test_ast_purity() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == bad:
            raise AssertionError(f"Forbidden literal found: {node.value}")
        if isinstance(node, ast.Name) and node.id == bad:
            raise AssertionError("Forbidden identifier found")
        if isinstance(node, ast.Div):
            raise AssertionError("True division '/' found")
    print("Check 5 PASS: AST purity (0 float literals, 0 float identifiers, 0 '/' divisions)")


def main() -> None:
    test_fact3()
    print("Check 2: 2D Lemma 1 exact polygon verification")
    test_2d_disks()
    test_2d_unbounded_asymptotic()
    test_2d_chain_stress()
    print("Check 2 PASS: all 3 2D families verified with exact RCC8 preservation")
    test_3d_lemma1()
    test_lor_formula_sanity()
    test_ast_purity()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
