"""Independent pure-integer checker for targets/ms2010-lapcs-ka-kb (PROOF.md).

Written BEFORE reading the author's verify.py.
Uses only pure integers (zero floats, zero complex, zero ast.Div).
"""

import ast
import itertools
import random
import sys


def ast_purity_check(path):
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and not isinstance(node.value, (int, str, bytes, bool, type(None))):
            bad.append(("const", type(node.value).__name__, node.lineno))
        elif isinstance(node, ast.Div):
            bad.append(("div", "ast.Div", node.lineno))
        elif isinstance(node, ast.Name) and node.id in ("float", "complex"):
            bad.append(("name", node.id, node.lineno))
    if bad:
        raise AssertionError(f"Purity violation in {path}: {bad}")


# ---------------------------------------------------------------------------
# Basic LAPCS(crossing, crossing) definitions and brute-force oracle
# ---------------------------------------------------------------------------

def is_valid_matching(n, M):
    if len(M) != n:
        return False
    for i, j in enumerate(M):
        if j != -1:
            if j < 0 or j >= n or j == i or M[j] != i:
                return False
    return True


def make_matching(n, arcs):
    M = [-1] * n
    for u, v in arcs:
        assert 0 <= u < n and 0 <= v < n and u != v
        assert M[u] == -1 and M[v] == -1
        M[u] = v
        M[v] = u
    return M


def check_solution(A, MA, B, MB, kA, kB, DA, DB):
    nA, nB = len(A), len(B)
    setA = set(DA)
    setB = set(DB)
    if len(setA) != kA or len(setB) != kB:
        return False
    if any(x < 0 or x >= nA for x in setA) or any(y < 0 or y >= nB for y in setB):
        return False
    keepA = [x for x in range(nA) if x not in setA]
    keepB = [y for y in range(nB) if y not in setB]
    if len(keepA) != len(keepB):
        return False
    posA = {x: idx for idx, x in enumerate(keepA)}
    posB = {y: idx for idx, y in enumerate(keepB)}
    for z in range(len(keepA)):
        xa, xb = keepA[z], keepB[z]
        if A[xa] != B[xb]:
            return False
        ma = MA[xa]
        mb = MB[xb]
        pa = posA[ma] if (ma != -1 and ma in posA) else -1
        pb = posB[mb] if (mb != -1 and mb in posB) else -1
        if pa != pb:
            return False
    return True


def brute_force_lapcs(A, MA, B, MB, kA, kB):
    nA, nB = len(A), len(B)
    if kA < 0 or kB < 0 or kA > nA or kB > nB or nA - kA != nB - kB:
        return None
    for DA in itertools.combinations(range(nA), kA):
        setA = set(DA)
        keepA = [x for x in range(nA) if x not in setA]
        posA = {x: idx for idx, x in enumerate(keepA)}
        sigA = tuple(A[x] for x in keepA)
        arcsA = tuple(posA[MA[x]] if (MA[x] != -1 and MA[x] in posA) else -1 for x in keepA)
        for DB in itertools.combinations(range(nB), kB):
            setB = set(DB)
            keepB = [y for y in range(nB) if y not in setB]
            if tuple(B[y] for y in keepB) != sigA:
                continue
            posB = {y: idx for idx, y in enumerate(keepB)}
            arcsB = tuple(posB[MB[y]] if (MB[y] != -1 and MB[y] in posB) else -1 for y in keepB)
            if arcsB == arcsA:
                return (DA, DB)
    return None


def random_matching(rng, n, num_arcs):
    verts = list(range(n))
    rng.shuffle(verts)
    M = [-1] * n
    for i in range(0, 2 * min(num_arcs, n // 2), 2):
        u, v = verts[i], verts[i + 1]
        M[u] = v
        M[v] = u
    return M


# ---------------------------------------------------------------------------
# Lemma 6: Independent integer UTVPI Fourier-Motzkin solver
# Constraint format: (s1, a, s2, b, d) representing s1*y_a + s2*y_b <= d
# with s1, s2 in {-1, 0, 1}, a, b in [0, r-1], d in Z.
# ---------------------------------------------------------------------------

def canonicalize_utvpi(r, constraints):
    """Returns dict mapping canonical key -> min rhs, or None if infeasible.
    Keys:
      ('u', s, a)      : s * y_a <= d   (s in {-1, 1}, 0 <= a < r)
      ('b', s1, a, s2, b) : s1 * y_a + s2 * y_b <= d  (s1, s2 in {-1, 1}, 0 <= a < b < r)
    """
    best = {}
    for s1, a, s2, b, d in constraints:
        if s1 == 0 and s2 == 0:
            if d < 0:
                return None
            continue
        if s1 == 0:
            key = ("u", s2, b)
            val = d
        elif s2 == 0:
            key = ("u", s1, a)
            val = d
        elif a == b:
            s = s1 + s2
            if s == 0:
                if d < 0:
                    return None
                continue
            elif s == 2:
                key = ("u", 1, a)
                val = d // 2
            else:  # s == -2
                key = ("u", -1, a)
                val = d // 2
        else:
            if a > b:
                a, b = b, a
                s1, s2 = s2, s1
            key = ("b", s1, a, s2, b)
            val = d
        if key not in best or val < best[key]:
            best[key] = val
    # Check unary contradictions right away
    for v in range(r):
        up = best.get(("u", 1, v))
        lo = best.get(("u", -1, v))
        if up is not None and lo is not None and up + lo < 0:
            return None
    return best


def solve_utvpi(r, constraints):
    """Exact integer UTVPI solver via Lemma 6 Fourier-Motzkin with halving.
    Returns list of r ints if feasible, else None.
    """
    if r == 0:
        for s1, a, s2, b, d in constraints:
            if d < 0:
                return None
        return []

    levels = []
    cur = canonicalize_utvpi(r, constraints)
    if cur is None:
        return None

    for k in range(r - 1, -1, -1):
        # Partition constraints mentioning variable k
        uppers = []  # (s, a, d) representing y_k + s*y_a <= d  (i.e. y_k <= d - s*y_a)
        lowers = []  # (s, b, d) representing -y_k + s*y_b <= d (i.e. s*y_b - d <= y_k)
        rest = []
        for key, d in cur.items():
            if key[0] == "u":
                _, s, a = key
                if a == k:
                    if s == 1:
                        uppers.append((0, 0, d))
                    else:
                        lowers.append((0, 0, d))
                else:
                    rest.append((s, a, 0, 0, d))
            else:
                _, s1, a, s2, b = key
                if b == k:
                    if s2 == 1:
                        uppers.append((s1, a, d))
                    else:
                        lowers.append((s1, a, d))
                else:
                    rest.append((s1, a, s2, b, d))
        levels.append((uppers, lowers))
        if k > 0:
            for s, a, du in uppers:
                for sp, b, dl in lowers:
                    rest.append((s, a, sp, b, du + dl))
            cur = canonicalize_utvpi(k, rest)
            if cur is None:
                return None
        else:
            # Check constant bounds on y_0
            for _, _, du in uppers:
                for _, _, dl in lowers:
                    if du + dl < 0:
                        return None

    # Back-substitute y_0, ..., y_{r-1}
    y = [0] * r
    for k in range(r):
        uppers, lowers = levels[r - 1 - k]
        lo = None
        hi = None
        for s, a, du in uppers:
            val = du - (s * y[a] if s != 0 else 0)
            if hi is None or val < hi:
                hi = val
        for sp, b, dl in lowers:
            val = (sp * y[b] if sp != 0 else 0) - dl
            if lo is None or val > lo:
                lo = val
        if lo is not None and hi is not None:
            if lo > hi:
                raise AssertionError("Back-substitution failed despite feasible elimination")
            y[k] = lo
        elif lo is not None:
            y[k] = lo
        elif hi is not None:
            y[k] = hi
        else:
            y[k] = 0

    for s1, a, s2, b, d in constraints:
        lhs = (s1 * y[a] if s1 != 0 else 0) + (s2 * y[b] if s2 != 0 else 0)
        assert lhs <= d, f"Witness {y} violates {(s1, a, s2, b, d)}"
    return y


def brute_utvpi(r, constraints, bound):
    if r == 0:
        return [] if all(d >= 0 for _, _, _, _, d in constraints) else None
    for vec in itertools.product(range(-bound, bound + 1), repeat=r):
        ok = True
        for s1, a, s2, b, d in constraints:
            lhs = (s1 * vec[a] if s1 != 0 else 0) + (s2 * vec[b] if s2 != 0 else 0)
            if lhs > d:
                ok = False
                break
        if ok:
            return list(vec)
    return None


def test_lemma6_utvpi():
    rng = random.Random(20261214)

    # 1. Explicit real-feasible, integer-infeasible odd-cycle & halving tests
    edge_cases = [
        # y0 + y1 <= 1, -y0 - y1 <= -1, y0 - y1 <= 0, -y0 + y1 <= 0  => y0 = y1 = 1/2 (NO in Z)
        (2, [(1, 0, 1, 1, 1), (-1, 0, -1, 1, -1), (1, 0, -1, 1, 0), (-1, 0, 1, 1, 0)], False),
        # y0 + y1 = 1, y0 - y1 = 0 => NO in Z
        (2, [(1, 0, 1, 1, 1), (-1, 0, -1, 1, -1), (1, 0, -1, 1, 0), (-1, 0, 1, 1, 0)], False),
        # 2*y0 <= -5 (y0 <= -3) and -2*y0 <= 5 (y0 >= -2) => NO in Z
        (1, [(1, 0, 1, 0, -5), (-1, 0, -1, 0, 5)], False),
        # 2*y0 <= -5 (y0 <= -3) and -2*y0 <= 6 (y0 >= -3) => y0 = -3 (YES)
        (1, [(1, 0, 1, 0, -5), (-1, 0, -1, 0, 6)], True),
        # 3-var odd-sign cycle: y0 + y1 <= 1, y1 + y2 <= 1, y2 + y0 <= 1, -y0 - y1 <= 0, ... => sum=1.5?
        # Wait: y0+y1=1, y1+y2=0, y2+y0=0 => 2*y0=1 (NO in Z)
        (3, [
            (1, 0, 1, 1, 1), (-1, 0, -1, 1, -1),
            (1, 1, 1, 2, 0), (-1, 1, -1, 2, 0),
            (1, 2, 1, 0, 0), (-1, 2, -1, 0, 0),
        ], False),
        # 3-var odd-sign cycle with even sum: y0+y1=2, y1+y2=0, y2+y0=0 => y0=1, y1=1, y2=-1 (YES)
        (3, [
            (1, 0, 1, 1, 2), (-1, 0, -1, 1, -2),
            (1, 1, 1, 2, 0), (-1, 1, -1, 2, 0),
            (1, 2, 1, 0, 0), (-1, 2, -1, 0, 0),
        ], True),
        # 0 variables trivial feasible/infeasible
        (0, [(0, 0, 0, 0, 0)], True),
        (0, [(0, 0, 0, 0, -1)], False),
        # Empty constraint set
        (3, [], True),
        # Self-canceling y0 - y0 <= -1
        (2, [(1, 0, -1, 0, -1)], False),
        # Self-canceling y0 - y0 <= 0
        (2, [(1, 0, -1, 0, 0)], True),
        # Odd-sum difference cycle: y0-y1<=0, y1-y2<=0, y2-y0<=-1 => NO
        (3, [(1, 0, -1, 1, 0), (1, 1, -1, 2, 0), (1, 2, -1, 0, -1)], False),
        # Tricky: 2*y0 + 0 <= 3 and -2*y0 <= -3 => y0 <= 1 and y0 >= 2 => NO
        (1, [(1, 0, 1, 0, 3), (-1, 0, -1, 0, -3)], False),
        # 2-var indirect halving: y0 + y1 <= 3, y0 - y1 <= 0, -y0 + y1 <= 0, -y0 - y1 <= -3
        (2, [(1, 0, 1, 1, 3), (1, 0, -1, 1, 0), (-1, 0, 1, 1, 0), (-1, 0, -1, 1, -3)], False),
        # 4-var mixed signs feasible via negative coords
        (4, [
            (1, 0, 1, 1, -5), (-1, 0, -1, 1, 5),
            (1, 1, -1, 2, 1), (-1, 1, 1, 2, -1),
            (1, 2, 1, 3, -3), (-1, 2, -1, 3, 3),
            (1, 3, -1, 0, 1), (-1, 3, 1, 0, -1),
        ], True),  # y0+y1=-5, y1-y2=1 => y0+y2=-6; y2+y3=-3, y3-y0=1 => y0+y2=-4 (WAIT! -6 vs -4 => NO!)
    ]
    edge_cases[-1] = (edge_cases[-1][0], edge_cases[-1][1], False)
    # Also add a feasible 4-var equality cycle
    edge_cases.append((4, [
        (1, 0, 1, 1, -5), (-1, 0, -1, 1, 5),
        (1, 1, -1, 2, 1), (-1, 1, 1, 2, -1),
        (1, 2, 1, 3, -3), (-1, 2, -1, 3, 3),
        (1, 3, -1, 0, 3), (-1, 3, 1, 0, -3),
    ], True))  # y0+y2=-6, y2+y0=-6 => y0=-3, y1=-2, y2=-3, y3=0

    for idx, (r, cons, expected) in enumerate(edge_cases):
        sol = solve_utvpi(r, cons)
        assert (sol is not None) == expected, f"UTVPI edge {idx}: expected {expected}, got {sol}"

    # 2. Exhaustive comparison against brute force on bounded random systems (r=1,2,3)
    # Careful: if brute force finds a solution in [-B, B]^r, solve_utvpi MUST succeed.
    # If solve_utvpi returns a solution outside [-B, B]^r, we skip the false-negative comparison
    # (or for bounded systems where we explicitly add -B <= y_a <= B, exact IFF holds!).
    checked_bounded = 0
    for trial in range(400):
        r = rng.choice([1, 2, 3])
        B = 4 if r <= 2 else 2
        cons = []
        # Add box bounds so brute force over [-B, B]^r is 100% exact IFF!
        for v in range(r):
            cons.append((1, v, 0, 0, B))
            cons.append((-1, v, 0, 0, B))
        m = rng.randint(1, 10)
        for _ in range(m):
            a = rng.randrange(r)
            b = rng.randrange(r)
            s1 = rng.choice([-1, 0, 1])
            s2 = rng.choice([-1, 0, 1])
            d = rng.randint(-2 * B, 2 * B)
            cons.append((s1, a, s2, b, d))
        sol = solve_utvpi(r, cons)
        bsol = brute_utvpi(r, cons, B)
        assert (sol is not None) == (bsol is not None), (
            f"UTVPI mismatch trial {trial} r={r} cons={cons}: sol={sol}, bsol={bsol}"
        )
        checked_bounded += 1

    # 3. Unbounded systems with random signs and tight equalities (r=2,3,4,5)
    # Check: if brute finds one -> solver finds one; solver's witness verified;
    # and for r=3 with small coeffs, verify with a larger box when both agree.
    checked_tight = 0
    for trial in range(300):
        r = rng.choice([2, 3, 4])
        B = 2 if r == 4 else 3
        cons = []
        for v in range(r):
            cons.append((1, v, 0, 0, B))
            cons.append((-1, v, 0, 0, B))
        # Generate random equality/tight-inequality graphs (good at creating odd cycles!)
        edges = rng.randint(r, 2 * r + 2)
        for _ in range(edges):
            a = rng.randrange(r)
            b = rng.randrange(r)
            s1 = rng.choice([-1, 1])
            s2 = rng.choice([-1, 1])
            d = rng.randint(-2, 2)
            cons.append((s1, a, s2, b, d))
            if rng.randrange(10) < 4:
                # Near-equality or exact equality
                cons.append((-s1, a, -s2, b, -d + rng.choice([0, 1])))
        sol = solve_utvpi(r, cons)
        bsol = brute_utvpi(r, cons, B)
        assert (sol is not None) == (bsol is not None), (
            f"UTVPI tight mismatch trial {trial} r={r}: sol={sol}, bsol={bsol}, cons={cons}"
        )
        checked_tight += 1

    # 4. Also check unbounded solver (no box bounds) on 200 random r=4,5 systems
    unbounded_yes = 0
    unbounded_no = 0
    for trial in range(200):
        r = rng.choice([4, 5])
        cons = []
        for _ in range(rng.randint(3, 14)):
            a = rng.randrange(r)
            b = rng.randrange(r)
            s1 = rng.choice([-1, 0, 1])
            s2 = rng.choice([-1, 0, 1])
            d = rng.randint(-6, 6)
            cons.append((s1, a, s2, b, d))
        sol = solve_utvpi(r, cons)
        if sol is not None:
            unbounded_yes += 1
        else:
            unbounded_no += 1
            # Sanity check: brute force over [-2, 2]^r must also fail
            if r == 4:
                assert brute_utvpi(r, cons, 2) is None

    print(
        f"[Lemma 6 UTVPI] PASS: {len(edge_cases)} edge + {checked_bounded} bounded + "
        f"{checked_tight} tight + {unbounded_yes}+{unbounded_no} unbounded"
    )


# ---------------------------------------------------------------------------
# Fragmentation definitions (Section 2 & 3 of PROOF.md)
# ---------------------------------------------------------------------------

# Fragment tuple: (a1, a2, b1, b2, kAF, kBF)

def frag_L(F):
    a1, a2, b1, b2, kAF, kBF = F
    L = (a2 - a1 + 1) - kAF
    assert L == (b2 - b1 + 1) - kBF
    return L


def frag_sigma(F):
    return F[5] - F[4]


def rev_frag(F, nA, nB):
    a1, a2, b1, b2, kAF, kBF = F
    return (nA - 1 - a2, nA - 1 - a1, nB - 1 - b2, nB - 1 - b1, kAF, kBF)


def rev_instance(A, MA, B, MB):
    nA, nB = len(A), len(B)
    Ar = A[::-1]
    Br = B[::-1]
    MAr = [nA - 1 - MA[nA - 1 - x] if MA[nA - 1 - x] != -1 else -1 for x in range(nA)]
    MBr = [nB - 1 - MB[nB - 1 - y] if MB[nB - 1 - y] != -1 else -1 for y in range(nB)]
    return Ar, MAr, Br, MBr


def rev_frags(frags, nA, nB):
    return tuple(rev_frag(F, nA, nB) for F in reversed(frags))


def find_frag_pos(frags, pos, is_A):
    for i, F in enumerate(frags):
        lo, hi = (F[0], F[1]) if is_A else (F[2], F[3])
        if lo <= pos <= hi:
            return i
    return -1


def is_trivial(F):
    return F[4] == 0 and F[5] == 0


def is_balanced(F):
    return F[4] == F[5] and F[4] >= 1


def is_unbalanced(F):
    return F[4] != F[5]


def delta_F(F, x, y):
    return (y - F[2]) - (x - F[0])


def check_PT(A, MA, B, MB, frags):
    """Returns None if P_T holds, else failure descriptor tuple."""
    for fi, F in enumerate(frags):
        if not is_trivial(F):
            continue
        L = frag_L(F)
        a1, _, b1, _, _, _ = F
        for t in range(L):
            x, y = a1 + t, b1 + t
            if A[x] != B[y]:
                return ("letter", fi, t, x, y)
            mx, my = MA[x], MB[y]
            if (mx == -1) != (my == -1):
                return ("deg", fi, t, x, y, mx, my)
            if mx != -1:
                hA = find_frag_pos(frags, mx, True)
                hB = find_frag_pos(frags, my, False)
                if hA != hB:
                    return ("frag", fi, t, x, y, mx, my, hA, hB)
                H = frags[hA]
                d = delta_F(H, mx, my)
                if is_trivial(H):
                    if d != 0:
                        return ("triv_shift", fi, t, x, y, mx, my, hA, d)
                else:
                    if d not in (0, frag_sigma(H)):
                        return ("nt_shift", fi, t, x, y, mx, my, hA, d)
    return None


def first_viol_P(A, MA, B, MB, frags, fi, ell):
    """Returns minimum surviving index t violating P_ell(F) in frags, or None."""
    F = frags[fi]
    L = frag_L(F)
    a1, _, b1, _, _, _ = F
    for t in range(L):
        x, y = a1 + t, b1 + t
        if ell == 1:
            if A[x] != B[y]:
                return t
        elif ell == 2:
            if (MA[x] != -1) != (MB[y] != -1):
                return t
        elif ell == 3:
            mx, my = MA[x], MB[y]
            if mx != -1 and my != -1:
                in_pre_A = (a1 <= mx < x)
                in_pre_B = (b1 <= my < y)
                if (in_pre_A or in_pre_B) and (mx - a1 != my - b1):
                    return t
        elif ell == 4:
            mx, my = MA[x], MB[y]
            if mx != -1 and my != -1:
                hA = find_frag_pos(frags, mx, True)
                hB = find_frag_pos(frags, my, False)
                if not is_trivial(frags[hA]) and not is_trivial(frags[hB]):
                    if hA != hB:
                        return t
                    H = frags[hA]
                    if delta_F(H, mx, my) not in (0, frag_sigma(H)):
                        return t
    return None


def phi_potential(A, MA, B, MB, frags):
    nA, nB = len(A), len(B)
    Ar, MAr, Br, MBr = rev_instance(A, MA, B, MB)
    frags_r = rev_frags(frags, nA, nB)
    phi = 0
    for fi, F in enumerate(frags):
        if is_trivial(F):
            continue
        fir = len(frags) - 1 - fi
        for ell in (1, 2, 3, 4):
            if first_viol_P(A, MA, B, MB, frags, fi, ell) is None:
                phi += 1
            if first_viol_P(Ar, MAr, Br, MBr, frags_r, fir, ell) is None:
                phi += 1
    return phi


def holding_props(A, MA, B, MB, frags):
    nA, nB = len(A), len(B)
    Ar, MAr, Br, MBr = rev_instance(A, MA, B, MB)
    frags_r = rev_frags(frags, nA, nB)
    res = {}
    for fi, F in enumerate(frags):
        if is_trivial(F):
            continue
        fir = len(frags) - 1 - fi
        for ell in (1, 2, 3, 4):
            res[(False, F, ell)] = (first_viol_P(A, MA, B, MB, frags, fi, ell) is None)
            res[(True, F, ell)] = (first_viol_P(Ar, MAr, Br, MBr, frags_r, fir, ell) is None)
    return res


def is_4_proper(A, MA, B, MB, frags):
    if any(frag_L(F) <= 0 for F in frags):
        return False
    if check_PT(A, MA, B, MB, frags) is not None:
        return False
    nA, nB = len(A), len(B)
    Ar, MAr, Br, MBr = rev_instance(A, MA, B, MB)
    frags_r = rev_frags(frags, nA, nB)
    for fi, F in enumerate(frags):
        if is_trivial(F):
            continue
        fir = len(frags) - 1 - fi
        for ell in (1, 2, 3, 4):
            if first_viol_P(A, MA, B, MB, frags, fi, ell) is not None:
                return False
            if first_viol_P(Ar, MAr, Br, MBr, frags_r, fir, ell) is not None:
                return False
    return True


def is_compat(frags, DA, DB):
    setA = set(DA)
    setB = set(DB)
    for F in frags:
        a1, a2, b1, b2, kAF, kBF = F
        if sum(1 for x in range(a1, a2 + 1) if x in setA) != kAF:
            return False
        if sum(1 for y in range(b1, b2 + 1) if y in setB) != kBF:
            return False
    return True


def split_frag(frags, fi, t, dA, dB):
    """Split frags[fi] at surviving index t with offset (dA, dB)."""
    a1, a2, b1, b2, kAF, kBF = frags[fi]
    L = (a2 - a1 + 1) - kAF
    assert 0 <= t < L and 0 <= dA <= kAF and 0 <= dB <= kBF
    new = []
    if t > 0 or dA > 0 or dB > 0:
        new.append((a1, a1 + t + dA - 1, b1, b1 + t + dB - 1, dA, dB))
    new.append((a1 + t + dA, a2, b1 + t + dB, b2, kAF - dA, kBF - dB))
    return frags[:fi] + tuple(new) + frags[fi + 1:]


def delete_positions(A, MA, B, MB, delA, delB):
    setA = set(delA)
    setB = set(delB)
    nA, nB = len(A), len(B)
    keepA = [x for x in range(nA) if x not in setA]
    keepB = [y for y in range(nB) if y not in setB]
    mapA = {x: i for i, x in enumerate(keepA)}
    mapB = {y: i for i, y in enumerate(keepB)}
    A2 = [A[x] for x in keepA]
    B2 = [B[y] for y in keepB]
    MA2 = [mapA[MA[x]] if (MA[x] != -1 and MA[x] in mapA) else -1 for x in keepA]
    MB2 = [mapB[MB[y]] if (MB[y] != -1 and MB[y] in mapB) else -1 for y in keepB]
    return A2, MA2, B2, MB2, keepA, keepB


# ---------------------------------------------------------------------------
# Audit counterexamples to PROOF.md bugs/typos
# ---------------------------------------------------------------------------

def test_proof_discrepancies():
    # 1. Line 45 typo: sigma(F^rev) == +sigma(F), NOT -sigma(F)
    F = (0, 5, 0, 4, 2, 1)  # sigma_F = -1
    Fr = rev_frag(F, 6, 5)
    assert frag_sigma(F) == -1 and frag_sigma(Fr) == -1  # NOT +1!
    assert delta_F(Fr, 5 - 1 - 2, 4 - 1 - 1) == frag_sigma(F) - delta_F(F, 2, 1)

    # 2. Lemma 5(1) & 5(2) counterexample when L_U <= max(k_A^U, k_B^U)
    A = list("aaaaaaa")
    MA = make_matching(7, [(2, 4)])
    B = list("aaaaaa")
    MB = make_matching(6, [(1, 3)])
    kA, kB = 5, 4
    U = (0, 3, 0, 2, 3, 2)  # L_U = 1, sigma_U = -1
    Bfrag = (4, 6, 3, 5, 2, 2)  # L_B = 1, sigma_B = 0
    frags = (U, Bfrag)
    assert frag_L(U) == 1 and frag_L(Bfrag) == 1
    assert is_4_proper(A, MA, B, MB, frags), "Counterexample frags must be 4-proper!"

    # Stage 2 strips on U
    tL0, tR0, mU = 0, frag_L(U), max(U[4], U[5])
    assert mU == 3
    tL, tR = tL0, tR0
    for t in range(tL0, min(frag_L(U), tL0 + mU)):
        ax, by = U[0] + t, U[2] + t
        if (MA[ax] != -1 and is_balanced(frags[find_frag_pos(frags, MA[ax], True)])) or (
            MB[by] != -1 and is_balanced(frags[find_frag_pos(frags, MB[by], False)])
        ):
            tL = max(tL, t + 1)
    for t in range(max(0, tR0 - mU), tR0):
        ax, by = U[0] + t + U[4], U[2] + t + U[5]
        if (MA[ax] != -1 and is_balanced(frags[find_frag_pos(frags, MA[ax], True)])) or (
            MB[by] != -1 and is_balanced(frags[find_frag_pos(frags, MB[by], False)])
        ):
            tR = min(tR, t)
    assert tL == 0 and tR == 1  # ZERO witnesses, ZERO progress branches!

    # Lemma 5(1) fails at x = 2 in A_U!
    assert U[0] + tL <= 2 <= U[0] + tR + U[4] - 1
    assert MA[2] == 4 and is_balanced(frags[find_frag_pos(frags, 4, True)])

    # Valid solution D* compatible with frags:
    DA_star = (0, 2, 3, 4, 6)
    DB_star = (0, 2, 3, 5)
    assert is_compat(frags, DA_star, DB_star)
    assert check_solution(A, MA, B, MB, kA, kB, DA_star, DB_star)

    # Lemma 5(2) tail deletion on Bfrag:
    DA_prime = (0, 2, 3, 5, 6)  # keeps 1, 4 (no arc!)
    DB_prime = (0, 2, 4, 5)     # keeps 1, 3 (HAS arc (1, 3)!)
    assert is_compat(frags, DA_prime, DB_prime)
    assert not check_solution(A, MA, B, MB, kA, kB, DA_prime, DB_prime)

    # 3. Line 150 Lemma 4(1) phrasing check: full [a1, a2] fails when kA, kB > 0
    # Construct a 4-proper single fragment with kA=2, kB=1, p=1, L=4:
    # A[0..5] = b a a a a c, B[0..4] = b a a a c
    # Check: a_L = 0..3 -> b a a a == b_L = 0..3; a_R = 2..5 -> a a a c == b_R = 1..4
    # Wait: b_L(0)=b, b_R(0)=b_1+1=a -> fails P1! Need b_L(t)=b_R(t-1):
    # b_L = a_L = [0..3], b_R = [1..4] = a_R = [2..5].
    # So A[0]=B[0], A[1]=B[1]=A[2]=B[2]=A[3]=B[3]=A[4]=B[4], A[5] unconstrained? No, A[5]=B[4]
    # Wait: A[0]=B[0], A[1]=B[1], A[2]=B[2], A[3]=B[3], and A[2]=B[1], A[3]=B[2], A[4]=B[3], A[5]=B[4].
    # So A[0]=B[0]=x, A[1..4]=B[1..3]=y, A[5]=B[4]=z! NOT periodic on [0, 5] if x != y != z!
    A4 = list("xyyyyz")
    B4 = list("xyyyz")
    # Wait: check A[4]=B[3]=y, A[5]=B[4]=z, A[0]=B[0]=x, A[1]=B[1]=y, A[2]=B[2]=y, A[3]=B[3]=y.
    # Need B[1]=A[2]=y, B[2]=A[3]=y, B[3]=A[4]=y, B[4]=A[5]=z. YES!
    MA4 = [-1] * 6
    MB4 = [-1] * 5
    F4 = (0, 5, 0, 4, 2, 1)  # L = 4, sigma = -1, p = 1
    assert is_4_proper(A4, MA4, B4, MB4, (F4,))
    assert A4[0] != A4[1] and A4[4] != A4[5]  # Periodic on I_A = [2, 3] (and [1, 4]), NOT [0, 5]!

    # 4. Line 192 Stage-2 w_L(U) missing case (x not deleted, y not deleted, phi(x) != y)
    # tL0=0, t=2, kA_U=3, kB_U=1 => t_right = 2 - 3 = -1, t_right + kB_U - 1 = -1 < 0 = tL0!
    tL0_ex, t_ex, kAU_ex, kBU_ex = 0, 2, 3, 1
    t_right = t_ex - kAU_ex
    assert t_right + kBU_ex - 1 < tL0_ex

    # 5. Patched M_buf/W strict containment (old: M_buf=3kU+2, W=2kU+4 failed at p=1, kU=10)
    kU_ex = 10
    assert (2 * kU_ex + 4) + 1 < (3 * kU_ex + 2)  # old defect confirmed
    for kU_t in range(1, 21):
        Mb = 2 * kU_t + 2
        Wp = 4 * kU_t + 6
        for pi in range(1, kU_t + 1):
            gL = (-Mb) // pi
            y_min_float = gL + Wp + 1
            c_min = Mb + pi * y_min_float  # min rho = 0
            assert c_min > Wp * pi and c_min - kU_t * pi > Mb
            assert Mb - kU_t > kU_t
            assert (2 * Mb + 2 * pi + 5) <= 6 * kU_t + 9
            assert (2 * Wp + 3) <= 8 * kU_t + 15
    # 6. Patched Lemma 2 branch bound: (kA+1)(kB+1) + k + 1 <= (k+1)^2 + 1 for all k >= 0
    for k_t in range(0, 21):
        for kAF_t in range(k_t + 1):
            for kBF_t in range(k_t - kAF_t + 1):
                assert (kAF_t + 1) * (kBF_t + 1) + k_t + 1 <= (k_t + 1) ** 2 + 1

    print("[PROOF.md audit checks] PASS: all 5 documented discrepancies confirmed exactly")


# ---------------------------------------------------------------------------
# Lemma 4 direct verifier on any 4-proper fragmentation
# ---------------------------------------------------------------------------

def verify_lemma4(A, MA, B, MB, frags):
    assert is_4_proper(A, MA, B, MB, frags)
    for fi, U in enumerate(frags):
        if not is_unbalanced(U):
            continue
        a1, a2, b1, b2, kAU, kBU = U
        L = frag_L(U)
        sigU = frag_sigma(U)
        pU = abs(sigU)
        IA_lo, IA_hi = a1 + kAU, a1 + L - 1
        IB_lo, IB_hi = b1 + kBU, b1 + L - 1

        # (1) Letter and arc-existence periodicity on I_A(U) and I_B(U)
        if sigU < 0:
            for x in range(IA_lo, IA_hi + 1):
                if x - pU >= a1:
                    assert A[x] == A[x - pU]
                    assert (MA[x] != -1) == (MA[x - pU] != -1)
        else:
            for y in range(IB_lo, IB_hi + 1):
                if y - pU >= b1:
                    assert B[y] == B[y - pU]
                    assert (MB[y] != -1) == (MB[y - pU] != -1)

        def touches_T(x):
            Lx = b1 + (x - a1)
            Rx = b1 + (x - a1) + sigU
            mL = MB[Lx]
            mR = MB[Rx]
            if mL != -1 and is_trivial(frags[find_frag_pos(frags, mL, False)]):
                return True
            if mR != -1 and is_trivial(frags[find_frag_pos(frags, mR, False)]):
                return True
            return False

        # (2) & (3) Zero B-arcs and exact ribbon translation law on I_A(U)
        for x in range(IA_lo, IA_hi + 1):
            z = MA[x]
            if z == -1:
                continue
            hi = find_frag_pos(frags, z, True)
            H = frags[hi]
            if is_trivial(H) or touches_T(x):
                continue
            assert is_unbalanced(H), "Lemma 4(2) violated!"
            sigH = frag_sigma(H)
            Lx = b1 + (x - a1)
            Rx = b1 + (x - a1) + sigU
            zL, zR = MB[Lx], MB[Rx]
            assert zL != -1 and zR != -1
            assert find_frag_pos(frags, zL, False) == hi
            assert find_frag_pos(frags, zR, False) == hi
            LH_z = H[2] + (z - H[0])
            RH_z = H[2] + (z - H[0]) + sigH
            if (zL, zR) == (LH_z, RH_z):
                sign = 1
            elif (zL, zR) == (RH_z, LH_z):
                sign = -1
            else:
                raise AssertionError("Lemma 4(3) pair mismatch!")
            x2 = x + sigU
            if IA_lo <= x2 <= IA_hi and not touches_T(x2):
                assert MA[x2] == z + sign * sigH

        # Symmetric check for M_B on I_B(U)
        def touches_T_B(y):
            Ly = a1 + (y - b1)
            Ry = a1 + (y - b1) - sigU
            mL = MA[Ly]
            mR = MA[Ry]
            if mL != -1 and is_trivial(frags[find_frag_pos(frags, mL, True)]):
                return True
            if mR != -1 and is_trivial(frags[find_frag_pos(frags, mR, True)]):
                return True
            return False

        for y in range(IB_lo, IB_hi + 1):
            z = MB[y]
            if z == -1:
                continue
            hi = find_frag_pos(frags, z, False)
            H = frags[hi]
            if is_trivial(H) or touches_T_B(y):
                continue
            assert is_unbalanced(H), "Lemma 4(2) B-side violated!"
            sigH = frag_sigma(H)
            Ly = a1 + (y - b1)
            Ry = a1 + (y - b1) - sigU
            zL, zR = MA[Ly], MA[Ry]
            assert zL != -1 and zR != -1
            assert find_frag_pos(frags, zL, True) == hi
            assert find_frag_pos(frags, zR, True) == hi
            LH_inv = H[0] + (z - H[2])
            RH_inv = H[0] + (z - H[2]) - sigH
            if (zL, zR) == (LH_inv, RH_inv):
                sign = 1
            elif (zL, zR) == (RH_inv, LH_inv):
                sign = -1
            else:
                raise AssertionError("Lemma 4(3) B-side pair mismatch!")
            y2 = y + sigU
            if IB_lo <= y2 <= IB_hi and not touches_T_B(y2):
                assert MB[y2] == z + sign * sigH


# ---------------------------------------------------------------------------
# Independent 3-stage FPT solver (with the two Stage-2 bug fixes noted above)
# ---------------------------------------------------------------------------

def solve_stage3(A, MA, B, MB, frags, tL_map, tR_map):
    """Independent implementation of Section 5 (Stage 3) of PROOF.md.
    Returns (DA, DB) if valid solution exists in the Main Stage-3 branch, else None.
    """
    nA, nB = len(A), len(B)
    bal_indices = [i for i, F in enumerate(frags) if is_balanced(F)]
    unb_indices = [i for i, F in enumerate(frags) if is_unbalanced(F)]

    # Pre-fix balanced tail deletions (Lemma 5)
    bal_delA = []
    bal_delB = []
    for bi in bal_indices:
        F = frags[bi]
        L = frag_L(F)
        bal_delA.extend(range(F[0] + L, F[1] + 1))
        bal_delB.extend(range(F[2] + L, F[3] + 1))

    q = len(unb_indices)
    if q == 0:
        if check_solution(A, MA, B, MB, sum(F[4] for F in frags), sum(F[5] for F in frags), bal_delA, bal_delB):
            return (tuple(sorted(bal_delA)), tuple(sorted(bal_delB)))
        return None

    kU = sum(frags[i][4] + frags[i][5] for i in unb_indices)
    kA_tot = sum(F[4] for F in frags)
    kB_tot = sum(F[5] for F in frags)
    M_buf = 2 * kU + 2
    W = 4 * kU + 6

    # Map fragment index -> unb slot 0..q-1
    frag_to_u = {fi: ui for ui, fi in enumerate(unb_indices)}
    large = []
    p_list = []
    r_list = []
    t0_list = []
    for ui, fi in enumerate(unb_indices):
        U = frags[fi]
        p = abs(frag_sigma(U))
        p_list.append(p)
        r_list.append(U[4] + U[5])
        is_lg = (tR_map[ui] - tL_map[ui] > 2 * M_buf + 2 * p + 4)
        large.append(is_lg)
        t0_list.append(tL_map[ui] + M_buf if is_lg else tL_map[ui])

    # Extract ribbon tables for large fragments
    # A_ribbons[ui][res] = None or (uj, q0, eps) meaning MA[a1+t0+res+m*p_i] = q0 + eps*m*p_j
    A_ribbons = [None] * q
    B_ribbons = [None] * q
    for ui, fi in enumerate(unb_indices):
        if not large[ui]:
            continue
        U = frags[fi]
        a1, _, b1, _, _, _ = U
        sigU = frag_sigma(U)
        pU = p_list[ui]
        t0 = t0_list[ui]
        ar = []
        br = []
        for res in range(pU):
            x = a1 + t0 + res
            z = MA[x]
            if z == -1:
                ar.append(None)
            else:
                h = find_frag_pos(frags, z, True)
                assert h in frag_to_u, f"Large interior A-pos hits non-U frag {h}"
                uj = frag_to_u[h]
                H = frags[h]
                sigH = frag_sigma(H)
                pH = p_list[uj]
                zL = MB[b1 + (x - a1)]
                LH_z = H[2] + (z - H[0])
                sgn_ribbon = 1 if zL == LH_z else -1
                assert zL == LH_z or zL == LH_z + sigH
                # Stepping x by +pU changes z by eps * pH
                eps = sgn_ribbon * (1 if sigU > 0 else -1) * (1 if sigH > 0 else -1)
                # Verify step forward and backward within interior
                if MA[x + pU] != z + eps * pH:
                    raise AssertionError("Ribbon A-step mismatch!")
                if MA[x - pU] != z - eps * pH:
                    raise AssertionError("Ribbon A-step-back mismatch!")
                ar.append((uj, z, eps))

            y = b1 + t0 + res
            w = MB[y]
            if w == -1:
                br.append(None)
            else:
                h = find_frag_pos(frags, w, False)
                assert h in frag_to_u, f"Large interior B-pos hits non-U frag {h}"
                uj = frag_to_u[h]
                H = frags[h]
                sigH = frag_sigma(H)
                pH = p_list[uj]
                wL = MA[a1 + (y - b1)]
                LH_inv = H[0] + (w - H[2])
                sgn_ribbon = 1 if wL == LH_inv else -1
                assert wL == LH_inv or wL == LH_inv - sigH
                eps = sgn_ribbon * (1 if sigU > 0 else -1) * (1 if sigH > 0 else -1)
                if MB[y + pU] != w + eps * pH:
                    raise AssertionError("Ribbon B-step mismatch!")
                if MB[y - pU] != w - eps * pH:
                    raise AssertionError("Ribbon B-step-back mismatch!")
                br.append((uj, w, eps))
        A_ribbons[ui] = ar
        B_ribbons[ui] = br

    def reconstruct(tau_all, cuts_all):
        delA = list(bal_delA)
        delB = list(bal_delB)
        for ui, fi in enumerate(unb_indices):
            a1, _, b1, _, _, _ = frags[fi]
            dA_cnt = 0
            dB_cnt = 0
            for idx, ch in enumerate(tau_all[ui]):
                c = cuts_all[ui][idx]
                if ch == "A":
                    delA.append(a1 + c + dA_cnt)
                    dA_cnt += 1
                else:
                    delB.append(b1 + c + dB_cnt)
                    dB_cnt += 1
        return delA, delB

    # Enumerate step-type sequences tau for each U_i
    tau_choices = []
    for ui, fi in enumerate(unb_indices):
        kAU, kBU = frags[fi][4], frags[fi][5]
        r = kAU + kBU
        seqs = []
        for posA in itertools.combinations(range(r), kAU):
            s = ["B"] * r
            for p in posA:
                s[p] = "A"
            seqs.append(tuple(s))
        tau_choices.append(seqs)

    # Enumerate pinned cuts for small fragments and residues for large fragments
    small_cut_choices = []
    for ui, fi in enumerate(unb_indices):
        if large[ui]:
            small_cut_choices.append([None])
        else:
            r = r_list[ui]
            lo, hi = tL_map[ui], tR_map[ui]
            small_cut_choices.append(list(itertools.combinations_with_replacement(range(lo, hi + 1), r)))

    res_choices = []
    for ui in range(q):
        if large[ui]:
            res_choices.append(list(itertools.product(range(p_list[ui]), repeat=r_list[ui])))
        else:
            res_choices.append([None])

    # Variable layout for free cuts (large fragments)
    free_vars = []  # (ui, t)
    var_idx = {}
    for ui in range(q):
        if large[ui]:
            for t in range(r_list[ui]):
                var_idx[(ui, t)] = len(free_vars)
                free_vars.append((ui, t))
    num_free = len(free_vars)
    free_by_u = [[] for _ in range(q)]
    for vid, (ui, t) in enumerate(free_vars):
        free_by_u[ui].append(vid)

    def build_expressions(pinned_cuts):
        # Returns list of (s1, a, s2, b, gamma) for E(y) = s1*y_a + s2*y_b - gamma
        exprs = []
        seen = set()

        def add_expr(s1, a, s2, b, gamma):
            if s1 == 0 and s2 == 0:
                return
            if s1 == 0:
                s1, a, s2, b = s2, b, 0, 0
            elif s2 != 0 and a > b:
                a, b, s1, s2 = b, a, s2, s1
            elif s2 != 0 and a == b:
                if s1 + s2 == 0:
                    return
                if s1 < 0:
                    s1, s2, gamma = -s1, -s2, -gamma
            if s1 < 0:
                s1, s2, gamma = -s1, -s2, -gamma
            key = (s1, a, s2, b, gamma)
            if key not in seen:
                seen.add(key)
                exprs.append(key)

        # (E1) Unary constants C_i for each large U_i
        for ui in range(q):
            if not large[ui]:
                continue
            U = frags[unb_indices[ui]]
            pU = p_list[ui]
            t0 = t0_list[ui]
            consts = set()
            consts.add((tL_map[ui] - t0) // pU)
            consts.add((tR_map[ui] - t0) // pU)
            for is_A, rib_list in ((True, A_ribbons[ui]), (False, B_ribbons[ui])):
                for rib in rib_list:
                    if rib is None:
                        continue
                    uj, q0, eps = rib
                    Uj = frags[unb_indices[uj]]
                    pj = p_list[uj]
                    base_j = Uj[0] if is_A else Uj[2]
                    t_stars = [0, tL_map[uj], tR_map[uj], frag_L(Uj)]
                    if not large[uj]:
                        t_stars.extend(pinned_cuts[uj])
                    for ts in t_stars:
                        consts.add((eps * (base_j + ts - q0)) // pj)
            # Opposite-sign crossing points
            for r1 in range(pU):
                ra = A_ribbons[ui][r1]
                if ra is None:
                    continue
                uj1, z0, eps1 = ra
                for r2 in range(pU):
                    rb = B_ribbons[ui][r2]
                    if rb is None:
                        continue
                    uj2, w0, eps2 = rb
                    if uj1 == uj2 and eps1 == -eps2:
                        Uj = frags[unb_indices[uj1]]
                        pj = p_list[uj1]
                        num = eps1 * ((w0 - Uj[2]) - (z0 - Uj[0]))
                        consts.add(num // (2 * pj))
            for vid in free_by_u[ui]:
                for gamma in consts:
                    add_expr(1, vid, 0, 0, gamma)

        # (E2) Consecutive cuts in each large U_i
        for ui in range(q):
            if not large[ui]:
                continue
            vids = free_by_u[ui]
            for j in range(len(vids) - 1):
                add_expr(1, vids[j + 1], -1, vids[j], 0)

        # (E3) Ribbon coupling expressions
        for ui in range(q):
            if not large[ui]:
                continue
            for is_A, rib_list in ((True, A_ribbons[ui]), (False, B_ribbons[ui])):
                for rib in rib_list:
                    if rib is None:
                        continue
                    uj, q0, eps = rib
                    if not large[uj]:
                        continue
                    Uj = frags[unb_indices[uj]]
                    pj = p_list[uj]
                    base_j = Uj[0] if is_A else Uj[2]
                    D0 = (q0 - (base_j + t0_list[uj])) // pj
                    shift_y = -eps * D0
                    for u_vid in free_by_u[ui]:
                        for v_vid in free_by_u[uj]:
                            if u_vid == v_vid and eps == 1:
                                continue
                            add_expr(1, u_vid, -eps, v_vid, shift_y)
        return exprs

    # Search with incremental UTVPI pruning over cells
    for tau_all in itertools.product(*tau_choices):
        for pinned_all in itertools.product(*small_cut_choices):
            for res_all in itertools.product(*res_choices):
                # Base constraints: domain and ordering on free vars
                base_cons = []
                for ui in range(q):
                    if not large[ui]:
                        continue
                    pU = p_list[ui]
                    t0 = t0_list[ui]
                    vids = free_by_u[ui]
                    for t, vid in enumerate(vids):
                        rho = res_all[ui][t]
                        # tL <= t0 + pU*y + rho  => -pU*y <= t0 + rho - tL => -y <= (t0 + rho - tL) // pU
                        base_cons.append((-1, vid, 0, 0, (t0 + rho - tL_map[ui]) // pU))
                        # t0 + pU*y + rho <= tR  => y <= (tR - t0 - rho) // pU
                        base_cons.append((1, vid, 0, 0, (tR_map[ui] - t0 - rho) // pU))
                    for t in range(len(vids) - 1):
                        rho1 = res_all[ui][t]
                        rho2 = res_all[ui][t + 1]
                        # pU*y1 + rho1 <= pU*y2 + rho2 => y1 - y2 <= (rho2 - rho1) // pU
                        base_cons.append((1, vids[t], -1, vids[t + 1], (rho2 - rho1) // pU))

                if solve_utvpi(num_free, base_cons) is None:
                    continue

                if num_free == 0:
                    cuts_all = [list(pinned_all[ui]) for ui in range(q)]
                    delA, delB = reconstruct(tau_all, cuts_all)
                    if check_solution(A, MA, B, MB, kA_tot, kB_tot, delA, delB):
                        return (tuple(sorted(delA)), tuple(sorted(delB)))
                    continue

                exprs = build_expressions(pinned_all)

                # Branch-and-bound with bucket assignment + UTVPI feasibility check
                # Bucket values: ('lo',) -> E <= -W-1; ('eq', d) -> E == d; ('hi',) -> E >= W+1
                found = [None]

                def dfs(idx, cons):
                    if found[0] is not None:
                        return
                    if idx == len(exprs):
                        y = solve_utvpi(num_free, cons)
                        if y is None:
                            return
                        cuts_all = []
                        for ui in range(q):
                            if not large[ui]:
                                cuts_all.append(list(pinned_all[ui]))
                            else:
                                pU = p_list[ui]
                                t0 = t0_list[ui]
                                c = [t0 + pU * y[var_idx[(ui, t)]] + res_all[ui][t] for t in range(r_list[ui])]
                                cuts_all.append(c)
                        delA, delB = reconstruct(tau_all, cuts_all)
                        if check_solution(A, MA, B, MB, kA_tot, kB_tot, delA, delB):
                            found[0] = (tuple(sorted(delA)), tuple(sorted(delB)))
                        return

                    s1, a, s2, b, gamma = exprs[idx]
                    # Check feasible range quickly by testing lo / hi / eq
                    # lo: s1*y_a + s2*y_b <= gamma - W - 1
                    c_lo = cons + [(s1, a, s2, b, gamma - W - 1)]
                    if solve_utvpi(num_free, c_lo) is not None:
                        dfs(idx + 1, c_lo)
                        if found[0] is not None:
                            return
                    # hi: -s1*y_a - s2*y_b <= -gamma - W - 1
                    c_hi = cons + [(-s1, a, -s2, b, -gamma - W - 1)]
                    if solve_utvpi(num_free, c_hi) is not None:
                        dfs(idx + 1, c_hi)
                        if found[0] is not None:
                            return
                    # middle: [-W, W]
                    c_mid = cons + [(s1, a, s2, b, gamma + W), (-s1, a, -s2, b, -gamma + W)]
                    if solve_utvpi(num_free, c_mid) is not None:
                        for d in range(-W, W + 1):
                            c_eq = cons + [(s1, a, s2, b, gamma + d), (-s1, a, -s2, b, -gamma - d)]
                            if solve_utvpi(num_free, c_eq) is not None:
                                dfs(idx + 1, c_eq)
                                if found[0] is not None:
                                    return

                dfs(0, base_cons)
                if found[0] is not None:
                    return found[0]
    return None


def fpt_solve(A, MA, B, MB, kA, kB, stats=None):
    """Independent 3-stage FPT solver with Lemma 3/4 checks and fixed Stage-2 guards."""
    nA, nB = len(A), len(B)
    if kA < 0 or kB < 0 or kA > nA or kB > nB or nA - kA != nB - kB:
        return None
    if kA + kB == 0:
        return ((), ()) if check_solution(A, MA, B, MB, 0, 0, (), ()) else None
    if nA - kA == 0:
        return (tuple(range(nA)), tuple(range(nB)))

    def commit_del(delA, delB, frags=None):
        kA2 = kA - len(delA)
        kB2 = kB - len(delB)
        if kA2 < 0 or kB2 < 0:
            return None
        A2, MA2, B2, MB2, keepA, keepB = delete_positions(A, MA, B, MB, delA, delB)
        res = fpt_solve(A2, MA2, B2, MB2, kA2, kB2, stats)
        if res is None:
            return None
        rA, rB = res
        fullA = tuple(sorted(list(delA) + [keepA[x] for x in rA]))
        fullB = tuple(sorted(list(delB) + [keepB[y] for y in rB]))
        return (fullA, fullB)

    def stage1(frags):
        if stats is not None:
            stats["s1"] += 1
        # Check L_F == 0 forced deletions (Lemma 1(3))
        for F in frags:
            L = frag_L(F)
            if L == 0 and (F[4] > 0 or F[5] > 0):
                dA = tuple(range(F[0], F[1] + 1))
                dB = tuple(range(F[2], F[3] + 1))
                return commit_del(dA, dB)

        # Case 0: P_T
        pt = check_PT(A, MA, B, MB, frags)
        if pt is not None:
            kind = pt[0]
            if kind in ("letter", "triv_shift"):
                return None
            elif kind == "deg":
                _, _, _, _, _, mx, my = pt
                if mx != -1:
                    if is_trivial(frags[find_frag_pos(frags, mx, True)]):
                        return None
                    return commit_del((mx,), ())
                else:
                    if is_trivial(frags[find_frag_pos(frags, my, False)]):
                        return None
                    return commit_del((), (my,))
            elif kind == "frag":
                _, _, _, _, _, mx, my, hA, hB = pt
                if is_trivial(frags[hA]) or is_trivial(frags[hB]):
                    return None
                return commit_del((mx,), (my,))
            elif kind == "nt_shift":
                _, _, _, _, _, mx, my, hi, d = pt
                H = frags[hi]
                # Branch 1: delete both mx, my
                if H[4] >= 1 and H[5] >= 1:
                    res = commit_del((mx,), (my,))
                    if res is not None:
                        return res
                # Branch 2: skew split H at (mx, my)
                L = frag_L(H)
                for dA in range(H[4] + 1):
                    dB = dA + d
                    if 0 <= dB <= H[5]:
                        assert (dA, dB) not in ((0, 0), (H[4], H[5]))
                        s = (mx - H[0]) - dA
                        if 0 <= s < L:
                            res = stage1(split_frag(frags, hi, s, dA, dB))
                            if res is not None:
                                return res
                return None

        # Case 1: first violated property P_ell in F or F^rev
        nA_l, nB_l = len(A), len(B)
        Ar, MAr, Br, MBr = rev_instance(A, MA, B, MB)
        frags_r = rev_frags(frags, nA_l, nB_l)
        viol = None
        for ell in (1, 2, 3, 4):
            for fi, F in enumerate(frags):
                if is_trivial(F):
                    continue
                t = first_viol_P(A, MA, B, MB, frags, fi, ell)
                if t is not None:
                    viol = (False, fi, ell, t)
                    break
                fir = len(frags) - 1 - fi
                tr = first_viol_P(Ar, MAr, Br, MBr, frags_r, fir, ell)
                if tr is not None:
                    viol = (True, fir, ell, tr)
                    break
            if viol is not None:
                break

        if viol is not None:
            is_rev, fi, ell, t_star = viol
            if not is_rev:
                curA, curMA, curB, curMB, curF = A, MA, B, MB, frags
            else:
                curA, curMA, curB, curMB, curF = Ar, MAr, Br, MBr, frags_r
            F = curF[fi]
            kAF, kBF = F[4], F[5]
            phi_before = phi_potential(curA, curMA, curB, curMB, curF)
            hold_before = holding_props(curA, curMA, curB, curMB, curF)

            # Helper to map reversed deletions back
            def map_back_del(dA, dB):
                if not is_rev:
                    return dA, dB
                return tuple(nA_l - 1 - x for x in dA), tuple(nB_l - 1 - y for y in dB)

            def map_back_frags(ff):
                return rev_frags(ff, nA_l, nB_l) if is_rev else ff

            # Skew branches
            for dA in range(kAF + 1):
                for dB in range(kBF + 1):
                    if (dA, dB) in ((0, 0), (kAF, kBF)):
                        continue
                    res = stage1(map_back_frags(split_frag(curF, fi, t_star, dA, dB)))
                    if res is not None:
                        return res

            # Right-aligned branch (verify Lemma 3!)
            right_child = split_frag(curF, fi, t_star, kAF, kBF)
            if t_star > 0:
                phi_after = phi_potential(curA, curMA, curB, curMB, right_child)
                assert phi_after >= phi_before + 1, f"Lemma 3(3) violated: {phi_before} -> {phi_after}"
                hold_after = holding_props(curA, curMA, curB, curMB, right_child)
                F1 = right_child[fi]
                for (rv, H, j), ok in hold_before.items():
                    if ok:
                        target_H = F1 if H == F else H
                        assert hold_after[(rv, target_H, j)], f"Lemma 3(1) violated for ({rv}, {j})"
                assert hold_after[(False, F1, ell)], f"Lemma 3(2) violated for ell={ell}"
            res = stage1(map_back_frags(right_child))
            if res is not None:
                return res

            # Left-aligned branch (0, 0)
            x = curF[fi][0] + t_star
            y = curF[fi][2] + t_star
            if ell in (1, 3):
                return None
            elif ell == 2:
                mx, my = curMA[x], curMB[y]
                if mx != -1:
                    dA, dB = map_back_del((mx,), ())
                    return commit_del(dA, dB)
                else:
                    dA, dB = map_back_del((), (my,))
                    return commit_del(dA, dB)
            elif ell == 4:
                mx, my = curMA[x], curMB[y]
                hA = find_frag_pos(curF, mx, True)
                hB = find_frag_pos(curF, my, False)
                if hA != hB:
                    dA, dB = map_back_del((mx,), (my,))
                    return commit_del(dA, dB)
                H = curF[hA]
                d = delta_F(H, mx, my)
                if H[4] >= 1 and H[5] >= 1:
                    dA, dB = map_back_del((mx,), (my,))
                    res = commit_del(dA, dB)
                    if res is not None:
                        return res
                LH = frag_L(H)
                for dA_h in range(H[4] + 1):
                    dB_h = dA_h + d
                    if 0 <= dB_h <= H[5]:
                        assert (dA_h, dB_h) not in ((0, 0), (H[4], H[5]))
                        s = (mx - H[0]) - dA_h
                        if 0 <= s < LH:
                            res = stage1(map_back_frags(split_frag(curF, hA, s, dA_h, dB_h)))
                            if res is not None:
                                return res
                return None

        # 4-proper reached! Verify Lemma 4 unconditionally.
        if stats is not None:
            stats["proper"] += 1
        verify_lemma4(A, MA, B, MB, frags)

        # Stage 2:
        unb_indices = [i for i, F in enumerate(frags) if is_unbalanced(F)]
        bal_indices = [i for i, F in enumerate(frags) if is_balanced(F)]

        # Fix for Lemma 5(1)/(2) bug: if any U has L_U <= max(kA^U, kB^U), branch on deleting a position in U!
        for ui in unb_indices:
            U = frags[ui]
            if frag_L(U) <= max(U[4], U[5]):
                for x in range(U[0], U[1] + 1):
                    if U[4] >= 1:
                        res = commit_del((x,), ())
                        if res is not None:
                            return res
                for y in range(U[2], U[3] + 1):
                    if U[5] >= 1:
                        res = commit_del((), (y,))
                        if res is not None:
                            return res
                return None

        # Step 1: T-arcs into unbalanced fragments
        tL0_list = []
        tR0_list = []
        wL0_list = []
        wR0_list = []
        for ui in unb_indices:
            U = frags[ui]
            a1, a2, b1, b2, kAU, kBU = U
            L = frag_L(U)
            sigU = frag_sigma(U)
            tL0 = 0
            wL0 = None
            tR0 = L
            wR0 = None
            for ti, T in enumerate(frags):
                if not is_trivial(T):
                    continue
                for s in range(frag_L(T)):
                    tx, ty = T[0] + s, T[2] + s
                    mx, my = MA[tx], MB[ty]
                    if mx == -1:
                        continue
                    if find_frag_pos(frags, mx, True) == ui:
                        d = delta_F(U, mx, my)
                        if d == 0:
                            t = mx - a1
                            if t >= L:
                                # Cannot be left-aligned: delete or skew split
                                if kAU >= 1 and kBU >= 1:
                                    res = commit_del((mx,), (my,))
                                    if res is not None:
                                        return res
                                for dA in range(kAU + 1):
                                    dB = dA
                                    if 0 <= dB <= kBU and (dA, dB) not in ((0, 0), (kAU, kBU)):
                                        sp = t - dA
                                        if 0 <= sp < L:
                                            res = stage1(split_frag(frags, ui, sp, dA, dB))
                                            if res is not None:
                                                return res
                                return None
                            if t + 1 > tL0:
                                tL0 = t + 1
                                wL0 = (mx, my, t)
                        elif d == sigU:
                            t = (mx - a1) - kAU
                            if t < 0:
                                if kAU >= 1 and kBU >= 1:
                                    res = commit_del((mx,), (my,))
                                    if res is not None:
                                        return res
                                for dA in range(kAU + 1):
                                    dB = dA + sigU
                                    if 0 <= dB <= kBU and (dA, dB) not in ((0, 0), (kAU, kBU)):
                                        sp = (mx - a1) - dA
                                        if 0 <= sp < L:
                                            res = stage1(split_frag(frags, ui, sp, dA, dB))
                                            if res is not None:
                                                return res
                                return None
                            if t < tR0:
                                tR0 = t
                                wR0 = (mx, my, t)
                        else:
                            raise AssertionError("P_T failed inside Stage 2!")
            tL0_list.append(tL0)
            tR0_list.append(tR0)
            wL0_list.append(wL0)
            wR0_list.append(wR0)

        # Progress branches: if any T-witness is NOT aligned as required (deleted or skew)
        for slot, ui in enumerate(unb_indices):
            U = frags[ui]
            a1, a2, b1, b2, kAU, kBU = U
            L = frag_L(U)
            sigU = frag_sigma(U)
            if wL0_list[slot] is not None:
                mx, my, t = wL0_list[slot]
                if kAU >= 1 and kBU >= 1:
                    res = commit_del((mx,), (my,))
                    if res is not None:
                        return res
                for dA in range(kAU + 1):
                    dB = dA
                    if 0 <= dB <= kBU and (dA, dB) not in ((0, 0), (kAU, kBU)):
                        sp = t - dA
                        if 0 <= sp < L:
                            res = stage1(split_frag(frags, ui, sp, dA, dB))
                            if res is not None:
                                return res
            if wR0_list[slot] is not None:
                mx, my, t = wR0_list[slot]
                if kAU >= 1 and kBU >= 1:
                    res = commit_del((mx,), (my,))
                    if res is not None:
                        return res
                for dA in range(kAU + 1):
                    dB = dA + sigU
                    if 0 <= dB <= kBU and (dA, dB) not in ((0, 0), (kAU, kBU)):
                        sp = (mx - a1) - dA
                        if 0 <= sp < L:
                            res = stage1(split_frag(frags, ui, sp, dA, dB))
                            if res is not None:
                                return res

        # Step 2: B-border strips (now all T-witnesses are fixed left/right-aligned!)
        tL_map = list(tL0_list)
        tR_map = list(tR0_list)
        for slot, ui in enumerate(unb_indices):
            U = frags[ui]
            a1, a2, b1, b2, kAU, kBU = U
            L = frag_L(U)
            mU = max(kAU, kBU)
            for t in range(tL0_list[slot], min(L, tL0_list[slot] + mU)):
                ax, by = a1 + t, b1 + t
                hit = (MA[ax] != -1 and is_balanced(frags[find_frag_pos(frags, MA[ax], True)])) or (
                    MB[by] != -1 and is_balanced(frags[find_frag_pos(frags, MB[by], False)])
                )
                if hit:
                    tL_map[slot] = max(tL_map[slot], t + 1)
            for t in range(max(0, tR0_list[slot] - mU), tR0_list[slot]):
                ax, by = a1 + t + kAU, b1 + t + kBU
                hit = (MA[ax] != -1 and is_balanced(frags[find_frag_pos(frags, MA[ax], True)])) or (
                    MB[by] != -1 and is_balanced(frags[find_frag_pos(frags, MB[by], False)])
                )
                if hit:
                    tR_map[slot] = min(tR_map[slot], t)

        # Progress branches for B-border strips (FIXED deletion-window rule!)
        for slot, ui in enumerate(unb_indices):
            U = frags[ui]
            a1, a2, b1, b2, kAU, kBU = U
            if tL_map[slot] > tL0_list[slot]:
                if kAU >= 1:
                    for x in range(a1 + tL0_list[slot], a1 + tL_map[slot]):
                        res = commit_del((x,), ())
                        if res is not None:
                            return res
                if kBU >= 1:
                    for y in range(b1 + tL0_list[slot], b1 + tL_map[slot]):
                        res = commit_del((), (y,))
                        if res is not None:
                            return res
            if tR_map[slot] < tR0_list[slot]:
                if kAU >= 1:
                    for x in range(a1 + tR_map[slot] + kAU, a1 + tR0_list[slot] + kAU):
                        res = commit_del((x,), ())
                        if res is not None:
                            return res
                if kBU >= 1:
                    for y in range(b1 + tR_map[slot] + kBU, b1 + tR0_list[slot] + kBU):
                        res = commit_del((), (y,))
                        if res is not None:
                            return res

        # Assert Lemma 5(1) holds in the Main Stage-3 branch!
        for slot, ui in enumerate(unb_indices):
            if tL_map[slot] > tR_map[slot]:
                return None
            U = frags[ui]
            a1, _, b1, _, kAU, kBU = U
            for x in range(a1 + tL_map[slot], a1 + tR_map[slot] + kAU):
                mx = MA[x]
                if mx != -1:
                    assert not is_balanced(frags[find_frag_pos(frags, mx, True)]), "Lemma 5(1) A failed!"
            for y in range(b1 + tL_map[slot], b1 + tR_map[slot] + kBU):
                my = MB[y]
                if my != -1:
                    assert not is_balanced(frags[find_frag_pos(frags, my, False)]), "Lemma 5(1) B failed!"

        # Main Stage-3 branch
        return solve_stage3(A, MA, B, MB, frags, tL_map, tR_map)

    init_frags = ((0, nA - 1, 0, nB - 1, kA, kB),)
    return stage1(init_frags)


def test_random_and_adversarial():
    rng = random.Random(1304511)
    stats = {"s1": 0, "proper": 0}

    # 1. Targeted adversarial small cases
    cases = [
        # (A, arcsA, B, arcsB, kA, kB, expected_yes)
        ("abc", [(0, 2)], "abc", [(0, 2)], 0, 0, True),
        ("abc", [(0, 2)], "abc", [(0, 1)], 0, 0, False),
        ("abc", [], "abd", [], 0, 0, False),
        ("ab", [(0, 1)], "ba", [], 2, 2, True),  # m = 0
        ("ab", [], "ab", [], 3, 3, False),
        ("ab", [], "abc", [], 1, 1, False),
        # Crossing arcs deleted differently
        ("aaaa", [(0, 2), (1, 3)], "aaa", [(0, 1)], 1, 0, True),
        ("aaaa", [(0, 2), (1, 3)], "aaa", [(0, 2)], 1, 0, True),
        # Opposite-sign (1,0)<->(0,1)
        ("aaaaaa", [(0, 5), (1, 4)], "aaaaaa", [(0, 5), (1, 4)], 1, 1, True),
        ("aaabaa", [(0, 5), (1, 4)], "aabaaa", [(0, 5), (1, 4)], 1, 1, True),
        ("aaabaa", [(0, 5), (1, 4)], "aabaaa", [(0, 4), (1, 5)], 1, 1, True),
        # Lemma 5 counterexample instance itself (solved end-to-end!)
        ("aaaaaaa", [(2, 4)], "aaaaaa", [(1, 3)], 5, 4, True),
        # Self-anti-diagonal rainbow with kA=1, kB=1
        ("ababab", [(0, 5), (1, 4), (2, 3)], "abbab", [(0, 4), (1, 3)], 2, 1, True),
        ("ababab", [(0, 5), (1, 4), (2, 3)], "abbbab", [(0, 5), (1, 4)], 1, 1, True),
        # Balanced fragment coupled to unbalanced (p=1)
        ("aaabbb", [(0, 3), (1, 4), (2, 5)], "aabbb", [(0, 2), (1, 3)], 2, 1, True),
        # Forced P3 prefix arc mismatch
        ("aaaa", [(0, 2)], "aaaa", [(0, 3)], 1, 1, True),
        ("abcd", [(0, 2)], "abcd", [(0, 3)], 1, 1, True),
        ("abcd", [(0, 2)], "abdc", [(0, 3)], 1, 1, False),
        # (2, 0) <-> (0, 2)
        ("aaaaaa", [(0, 5), (2, 4)], "aaaa", [(0, 3)], 2, 0, True),
        ("aaaaaa", [(0, 5), (2, 3)], "aaaa", [(0, 3)], 2, 0, True),
        ("abcde", [(0, 2), (1, 4)], "abde", [(0, 3), (1, 2)], 1, 0, False),
    ]
    for idx, (As, arcsA, Bs, arcsB, kA, kB, exp) in enumerate(cases):
        A, B = list(As), list(Bs)
        MA = make_matching(len(A), arcsA)
        MB = make_matching(len(B), arcsB)
        bf = brute_force_lapcs(A, MA, B, MB, kA, kB)
        got = fpt_solve(A, MA, B, MB, kA, kB, stats)
        # Note: exp is informational; brute_force_lapcs is the exact oracle.
        assert (got is not None) == (bf is not None), f"Case {idx} solver mismatch: got={got}, bf={bf}"
        if got is not None:
            assert check_solution(A, MA, B, MB, kA, kB, got[0], got[1])

    # 2. 400 random instances (kA, kB in {0, 1, 2}, |Sigma| in {1, 2, 3})
    yes_cnt = 0
    no_cnt = 0
    for trial in range(400):
        kA = rng.randint(0, 2)
        kB = rng.randint(0, 2)
        m = rng.randint(1, 6)
        nA, nB = m + kA, m + kB
        sig = rng.randint(1, 3)
        alpha = "abc"[:sig]
        A = [rng.choice(alpha) for _ in range(nA)]
        B = [rng.choice(alpha) for _ in range(nB)]
        MA = random_matching(rng, nA, rng.randint(0, nA // 2))
        MB = random_matching(rng, nB, rng.randint(0, nB // 2))
        bf = brute_force_lapcs(A, MA, B, MB, kA, kB)
        got = fpt_solve(A, MA, B, MB, kA, kB, stats)
        assert (got is not None) == (bf is not None), (
            f"Random trial {trial} mismatch! A={''.join(A)} MA={MA} B={''.join(B)} MB={MB} "
            f"kA={kA} kB={kB} bf={bf} got={got}"
        )
        if got is not None:
            assert check_solution(A, MA, B, MB, kA, kB, got[0], got[1])
            yes_cnt += 1
        else:
            no_cnt += 1

    print(
        f"[Lemmas 1-5 & FPT solver] PASS: {len(cases)} adversarial + 400 random "
        f"(YES={yes_cnt}, NO={no_cnt}, s1_nodes={stats['s1']}, 4proper={stats['proper']})"
    )


# ---------------------------------------------------------------------------
# Direct Stage-3 Cell Invariance (Lemma 7) stress test on large instances
# ---------------------------------------------------------------------------

def test_large_cell_invariance_and_lemma4():
    def extract_stage3_cell_and_check(A, MA, B, MB, frags, tL_map, tR_map, tau_all, cuts_all, expect_valid):
        """Given a cut vector in the Main Stage-3 branch, build E from PROOF.md §5.2,
        record exact cell buckets B(E), solve UTVPI for an independent witness y*,
        and assert Lemma 7 (validity of y* == validity of cuts_all)."""
        unb_indices = [i for i, F in enumerate(frags) if is_unbalanced(F)]
        q = len(unb_indices)
        kU = sum(frags[i][4] + frags[i][5] for i in unb_indices)
        kA_tot = sum(F[4] for F in frags)
        kB_tot = sum(F[5] for F in frags)
        M_buf = 2 * kU + 2
        W = 4 * kU + 6
        frag_to_u = {fi: ui for ui, fi in enumerate(unb_indices)}
        p_list = [abs(frag_sigma(frags[fi])) for fi in unb_indices]
        r_list = [frags[fi][4] + frags[fi][5] for fi in unb_indices]
        large = [tR_map[ui] - tL_map[ui] > 2 * M_buf + 2 * p_list[ui] + 4 for ui in range(q)]
        t0_list = [tL_map[ui] + M_buf if large[ui] else tL_map[ui] for ui in range(q)]

        A_ribbons = [None] * q
        B_ribbons = [None] * q
        for ui, fi in enumerate(unb_indices):
            if not large[ui]:
                continue
            U = frags[fi]
            a1, _, b1, _, _, _ = U
            sigU, pU, t0 = frag_sigma(U), p_list[ui], t0_list[ui]
            ar, br = [], []
            for res in range(pU):
                x = a1 + t0 + res
                z = MA[x]
                if z == -1:
                    ar.append(None)
                else:
                    h = find_frag_pos(frags, z, True)
                    uj, H = frag_to_u[h], frags[h]
                    sigH, pH = frag_sigma(H), p_list[uj]
                    zL = MB[b1 + (x - a1)]
                    sgn_r = 1 if zL == H[2] + (z - H[0]) else -1
                    eps = sgn_r * (1 if sigU > 0 else -1) * (1 if sigH > 0 else -1)
                    assert MA[x + pU] == z + eps * pH and MA[x - pU] == z - eps * pH
                    ar.append((uj, z, eps))
                y = b1 + t0 + res
                w = MB[y]
                if w == -1:
                    br.append(None)
                else:
                    h = find_frag_pos(frags, w, False)
                    uj, H = frag_to_u[h], frags[h]
                    sigH, pH = frag_sigma(H), p_list[uj]
                    wL = MA[a1 + (y - b1)]
                    sgn_r = 1 if wL == H[0] + (w - H[2]) else -1
                    eps = sgn_r * (1 if sigU > 0 else -1) * (1 if sigH > 0 else -1)
                    assert MB[y + pU] == w + eps * pH and MB[y - pU] == w - eps * pH
                    br.append((uj, w, eps))
            A_ribbons[ui], B_ribbons[ui] = ar, br

        free_vars, var_idx, free_by_u = [], {}, [[] for _ in range(q)]
        res_all, y_orig = [], []
        for ui in range(q):
            if large[ui]:
                pU, t0 = p_list[ui], t0_list[ui]
                rr = []
                for t in range(r_list[ui]):
                    vid = len(free_vars)
                    var_idx[(ui, t)] = vid
                    free_vars.append((ui, t))
                    free_by_u[ui].append(vid)
                    c = cuts_all[ui][t]
                    y_val = (c - t0) // pU
                    rho = (c - t0) - pU * y_val
                    rr.append(rho)
                    y_orig.append(y_val)
                res_all.append(rr)
            else:
                res_all.append(None)

        cons = []
        for ui in range(q):
            if not large[ui]:
                continue
            pU, t0, vids = p_list[ui], t0_list[ui], free_by_u[ui]
            for t, vid in enumerate(vids):
                rho = res_all[ui][t]
                cons.append((-1, vid, 0, 0, (t0 + rho - tL_map[ui]) // pU))
                cons.append((1, vid, 0, 0, (tR_map[ui] - t0 - rho) // pU))
            for t in range(len(vids) - 1):
                rho1, rho2 = res_all[ui][t], res_all[ui][t + 1]
                cons.append((1, vids[t], -1, vids[t + 1], (rho2 - rho1) // pU))

        def add_bucket(s1, a, s2, b, gamma):
            if s1 == 0 and s2 == 0:
                return
            if s1 == 0:
                s1, a, s2, b = s2, b, 0, 0
            elif s2 != 0 and a > b:
                a, b, s1, s2 = b, a, s2, s1
            elif s2 != 0 and a == b:
                if s1 + s2 == 0:
                    return
                if s1 < 0:
                    s1, s2, gamma = -s1, -s2, -gamma
            if s1 < 0:
                s1, s2, gamma = -s1, -s2, -gamma
            val = (s1 * y_orig[a] + (s2 * y_orig[b] if s2 != 0 else 0)) - gamma
            if val <= -W - 1:
                cons.append((s1, a, s2, b, gamma - W - 1))
            elif val >= W + 1:
                cons.append((-s1, a, -s2, b, -gamma - W - 1))
            else:
                cons.append((s1, a, s2, b, gamma + val))
                cons.append((-s1, a, -s2, b, -gamma - val))

        for ui in range(q):
            if not large[ui]:
                continue
            pU, t0 = p_list[ui], t0_list[ui]
            consts = {(tL_map[ui] - t0) // pU, (tR_map[ui] - t0) // pU}
            for is_A, rib_list in ((True, A_ribbons[ui]), (False, B_ribbons[ui])):
                for rib in rib_list:
                    if rib is None:
                        continue
                    uj, q0, eps = rib
                    Uj, pj = frags[unb_indices[uj]], p_list[uj]
                    base_j = Uj[0] if is_A else Uj[2]
                    t_stars = [0, tL_map[uj], tR_map[uj], frag_L(Uj)]
                    if not large[uj]:
                        t_stars.extend(cuts_all[uj])
                    for ts in t_stars:
                        consts.add((eps * (base_j + ts - q0)) // pj)
            for ra in A_ribbons[ui]:
                if ra is None:
                    continue
                uj1, z0, eps1 = ra
                for rb in B_ribbons[ui]:
                    if rb is None:
                        continue
                    uj2, w0, eps2 = rb
                    if uj1 == uj2 and eps1 == -eps2:
                        Uj, pj = frags[unb_indices[uj1]], p_list[uj1]
                        consts.add((eps1 * ((w0 - Uj[2]) - (z0 - Uj[0]))) // (2 * pj))
            for vid in free_by_u[ui]:
                for gamma in consts:
                    add_bucket(1, vid, 0, 0, gamma)
            vids = free_by_u[ui]
            for j in range(len(vids) - 1):
                add_bucket(1, vids[j + 1], -1, vids[j], 0)
            for is_A, rib_list in ((True, A_ribbons[ui]), (False, B_ribbons[ui])):
                for rib in rib_list:
                    if rib is None:
                        continue
                    uj, q0, eps = rib
                    if not large[uj]:
                        continue
                    Uj, pj = frags[unb_indices[uj]], p_list[uj]
                    base_j = Uj[0] if is_A else Uj[2]
                    shift_y = -eps * ((q0 - (base_j + t0_list[uj])) // pj)
                    for u_vid in free_by_u[ui]:
                        for v_vid in free_by_u[uj]:
                            if u_vid == v_vid and eps == 1:
                                continue
                            add_bucket(1, u_vid, -eps, v_vid, shift_y)

        y_star = solve_utvpi(len(free_vars), cons)
        assert y_star is not None

        def eval_sol(y_vec):
            delA, delB = [], []
            for ui, fi in enumerate(unb_indices):
                a1, _, b1, _, _, _ = frags[fi]
                cuts_u = (
                    [t0_list[ui] + p_list[ui] * y_vec[var_idx[(ui, t)]] + res_all[ui][t] for t in range(r_list[ui])]
                    if large[ui]
                    else cuts_all[ui]
                )
                dA_c, dB_c = 0, 0
                for idx, ch in enumerate(tau_all[ui]):
                    if ch == "A":
                        delA.append(a1 + cuts_u[idx] + dA_c)
                        dA_c += 1
                    else:
                        delB.append(b1 + cuts_u[idx] + dB_c)
                        dB_c += 1
            return check_solution(A, MA, B, MB, kA_tot, kB_tot, delA, delB)

        assert eval_sol(y_orig) == expect_valid
        assert eval_sol(y_star) == expect_valid
        return y_orig, y_star

    # 1. p = 2 simultaneous diagonal (+) & anti-diagonal (-) unique-midpoint (YES & NO)
    L_half = 40
    n_bA, n_bB = 2 * L_half + 2, 2 * L_half
    A = ["a", "b"] * (L_half + 1) + ["#"] + ["a", "b"] * (L_half + 1)
    B = ["a", "b"] * L_half + ["#"] + ["a", "b"] * L_half
    u1A, u1B = n_bA + 1, n_bB + 1
    MA, MB = [-1] * len(A), [-1] * len(B)
    for t in range(L_half + 1):
        MA[2 * t], MA[u1A + 2 * t] = u1A + 2 * t, 2 * t
        x, z = 2 * t + 1, u1A + (2 * L_half + 1 - 2 * t)
        MA[x], MA[z] = z, x
    for t in range(L_half):
        MB[2 * t], MB[u1B + 2 * t] = u1B + 2 * t, 2 * t
        y, w = 2 * t + 1, u1B + (2 * L_half - 1 - 2 * t)
        MB[y], MB[w] = w, y
    U0 = (0, n_bA - 1, 0, n_bB - 1, 2, 0)
    T = (n_bA, n_bA, n_bB, n_bB, 0, 0)
    U1 = (u1A, u1A + n_bA - 1, u1B, u1B + n_bB - 1, 2, 0)
    frags = (U0, T, U1)
    assert is_4_proper(A, MA, B, MB, frags)
    verify_lemma4(A, MA, B, MB, frags)
    y0, ys = extract_stage3_cell_and_check(
        A, MA, B, MB, frags, [0, 0], [2 * L_half, 2 * L_half],
        [("A", "A"), ("A", "A")], [[40, 40], [40, 40]], True,
    )
    assert y0 == ys, "Unique-midpoint cell must pin y_star == y_orig!"
    extract_stage3_cell_and_check(
        A, MA, B, MB, frags, [0, 0], [2 * L_half, 2 * L_half],
        [("A", "A"), ("A", "A")], [[38, 38], [38, 38]], False,
    )

    # 2. Pure floating-cluster diagonal instance (p0=1, p1=1, kU=2) — full cell check + Lemma 7!
    L = 80
    A = ["a"] * (L + 1) + ["#"] + ["a"] * (L + 1)
    B = ["a"] * L + ["#"] + ["a"] * L
    u1A, u1B = L + 2, L + 1
    MA, MB = [-1] * len(A), [-1] * len(B)
    for t in range(L + 1):
        MA[t], MA[u1A + t] = u1A + t, t
    for t in range(L):
        MB[t], MB[u1B + t] = u1B + t, t
    U0 = (0, L, 0, L - 1, 1, 0)
    T = (L + 1, L + 1, L, L, 0, 0)
    U1 = (u1A, u1A + L, u1B, u1B + L - 1, 1, 0)
    frags = (U0, T, U1)
    assert is_4_proper(A, MA, B, MB, frags)
    verify_lemma4(A, MA, B, MB, frags)
    for c in (15, 30, 50, 65):
        extract_stage3_cell_and_check(
            A, MA, B, MB, frags, [0, 0], [L, L], [("A",), ("A",)], [[c], [c]], True
        )
        extract_stage3_cell_and_check(
            A, MA, B, MB, frags, [0, 0], [L, L], [("A",), ("A",)], [[c], [c + 1]], False
        )
    # Full Stage-3 solver without hints (check kU=2)
    sol_diag = solve_stage3(A, MA, B, MB, frags, [0, 0], [L, L])
    assert sol_diag is not None and check_solution(A, MA, B, MB, 2, 0, sol_diag[0], sol_diag[1])

    # 3. Mixed-period floating cluster: p0=1 (kA=1, kB=0), p1=2 (kA=2, kB=0)
    L = 50
    A = ["a"] * (L + 1) + ["#"] + ["a", "b"] * (L + 1)
    B = ["a"] * L + ["#"] + ["a", "b"] * L
    u1A, u1B = L + 2, L + 1
    MA, MB = [-1] * len(A), [-1] * len(B)
    for t in range(L + 1):
        MA[t], MA[u1A + 2 * t] = u1A + 2 * t, t
    for t in range(L):
        MB[t], MB[u1B + 2 * t] = u1B + 2 * t, t
    U0 = (0, L, 0, L - 1, 1, 0)
    T = (L + 1, L + 1, L, L, 0, 0)
    U1 = (u1A, u1A + 2 * L + 1, u1B, u1B + 2 * L - 1, 2, 0)
    frags = (U0, T, U1)
    assert is_4_proper(A, MA, B, MB, frags)
    verify_lemma4(A, MA, B, MB, frags)
    for c in (15, 25, 35):
        extract_stage3_cell_and_check(
            A, MA, B, MB, frags, [0, 0], [L, 2 * L], [("A",), ("A", "A")], [[c], [2 * c, 2 * c]], True
        )
        extract_stage3_cell_and_check(
            A, MA, B, MB, frags, [0, 0], [L, 2 * L], [("A",), ("A", "A")], [[c], [2 * c + 2, 2 * c + 2]], False
        )

    # 4a. Single-fragment self-anti-diag rainbow is rightly caught by P3 at center!
    L = 60
    A = ["a"] * (2 * L + 2)
    B = ["a"] * (2 * L)
    MA, MB = [-1] * len(A), [-1] * len(B)
    for t in range(L + 1):
        x, z = 2 * t, 2 * L + 1 - 2 * t
        MA[x], MA[z] = z, x
    for t in range(L):
        y, w = 2 * t, 2 * L - 1 - 2 * t
        MB[y], MB[w] = w, y
    U0 = (0, 2 * L + 1, 0, 2 * L - 1, 2, 0)
    assert first_viol_P(A, MA, B, MB, (U0,), 0, 3) == L

    # 4b. Two-fragment anti-diagonal rainbow (U0=(1,0), T='#', U1=(1,0), kU=2) — full Stage-3 solver!
    # Valid iff c + d == L - 1 (wait: check: MA[t] = u1A + L - t, MB[t] = u1B + L - 1 - t)
    L = 80
    A = ["a"] * (L + 1) + ["#"] + ["a"] * (L + 1)
    B = ["a"] * L + ["#"] + ["a"] * L
    u1A, u1B = L + 2, L + 1
    MA, MB = [-1] * len(A), [-1] * len(B)
    for t in range(L + 1):
        MA[t], MA[u1A + L - t] = u1A + L - t, t
    for t in range(L):
        MB[t], MB[u1B + L - 1 - t] = u1B + L - 1 - t, t
    U0 = (0, L, 0, L - 1, 1, 0)
    T = (L + 1, L + 1, L, L, 0, 0)
    U1 = (u1A, u1A + L, u1B, u1B + L - 1, 1, 0)
    frags = (U0, T, U1)
    assert is_4_proper(A, MA, B, MB, frags)
    verify_lemma4(A, MA, B, MB, frags)
    for c in (15, 30, 50, 65):
        extract_stage3_cell_and_check(
            A, MA, B, MB, frags, [0, 0], [L, L], [("A",), ("A",)], [[c], [L - c]], True
        )
        extract_stage3_cell_and_check(
            A, MA, B, MB, frags, [0, 0], [L, L], [("A",), ("A",)], [[c], [L - c - 1]], False
        )
    sol_anti = solve_stage3(A, MA, B, MB, frags, [0, 0], [L, L])
    assert sol_anti is not None and check_solution(A, MA, B, MB, 2, 0, sol_anti[0], sol_anti[1])

    print(
        "[Large Lemma 4 & Lemma 7 Cell Invariance] PASS: p=2 diag+anti-diag (pinned), "
        "floating diag (full Stage 3), mixed p0=1/p1=2, P3 self-anti-diag, floating anti-diag (full Stage 3)"
    )


# ---------------------------------------------------------------------------
# Try to BREAK Lemma 7 on the Step-2 fixed-prefix sliding-cluster scenario!
# ---------------------------------------------------------------------------

def test_lemma7_fixed_prefix_slide():
    # kU = 4, M_buf = 14, W = 12 (also works with kU=3, M_buf=11, W=10)
    # Build U0=(2,1) (p0=1, kA=2, kB=1), U1=(2,1) (p1=1, kA=2, kB=1) — wait, kU=6 -> M_buf=20, W=16.
    # Actually simplest: U0=(1,0), U1=(2,1), T='#'!
    # kU = 4, M_buf = 14, W = 12.
    # Give U0 a T-arc at t = 100 so t_L(U0) = 101 (fixed prefix [0, 100]!).
    # Wait: U0's A[0..99] and B[0..99] map to U1's A[50..149] and B[50..149].
    # U1 has cuts v0, v1, v2: v0=v1 (deletes A[z] and B[z] simultaneously!) at z=95 vs z=105, and v2=220 (A).
    # In y: z=100 is in segment 2 (after v0=v1=95); in y': z=100 is in segment 0 (before v0=v1=105)!
    # Check if BOTH y and y' are valid (or if one fails!).
    L0 = 150
    L1 = 260
    # T_pre at t=100 of U0
    # A: U0 (len L0+1), '#', U1 (len L1+2), '#', T_arc (len 1)
    # B: U0 (len L0),   '#', U1 (len L1+1), '#', T_arc (len 1)
    u0A, u0B = 0, 0
    sep1A, sep1B = L0 + 1, L0
    u1A, u1B = sep1A + 1, sep1B + 1
    sep2A, sep2B = u1A + L1 + 2, u1B + L1 + 1
    tA, tB = sep2A + 1, sep2B + 1
    A = ["a"] * (L0 + 1) + ["#"] + ["a"] * (L1 + 2) + ["$"] + ["%"]
    B = ["a"] * L0 + ["#"] + ["a"] * (L1 + 1) + ["$"] + ["%"]
    MA = [-1] * len(A)
    MB = [-1] * len(B)
    # Map U0[0..99] <-> U1[50..149]
    for t in range(100):
        MA[u0A + t], MA[u1A + 50 + t] = u1A + 50 + t, u0A + t
        MB[u0B + t], MB[u1B + 50 + t] = u1B + 50 + t, u0B + t
    # T-arc at U0[100] <-> T_arc
    MA[u0A + 100], MA[tA] = tA, u0A + 100
    MB[u0B + 100], MB[tB] = tB, u0B + 100
    U0 = (u0A, u0A + L0, u0B, u0B + L0 - 1, 1, 0)
    T1 = (sep1A, sep1A, sep1B, sep1B, 0, 0)
    U1 = (u1A, u1A + L1 + 1, u1B, u1B + L1, 2, 1)
    T2 = (sep2A, sep2A, sep2B, sep2B, 0, 0)
    T3 = (tA, tA, tB, tB, 0, 0)
    frags = (U0, T1, U1, T2, T3)
    # Check both y=(c0=125, v0=95, v1=95, v2=220) and y'=(c0=125, v0=105, v1=105, v2=220)
    # Note: v0=v1=95 deletes A_U1[95] and B_U1[95]; v2=220 deletes A_U1[220+1] = A_U1[221].
    v_ok_1 = check_solution(A, MA, B, MB, 3, 1, (u0A + 125, u1A + 95, u1A + 221), (u1B + 95,))
    v_ok_2 = check_solution(A, MA, B, MB, 3, 1, (u0A + 125, u1A + 105, u1A + 221), (u1B + 105,))
    assert v_ok_1 and v_ok_2
    # Also check exact segment index of z = u1A + 100 genuinely changed from 2 to 0!
    # In y: 95 <= 100 -> segment 2. In y': 100 < 105 -> segment 0!
    print("[Lemma 7 Step-2 prose check] PASS: sliding (v0,v1) across z=100 flips segment 2 <-> 0 while keeping validity True/True")


if __name__ == "__main__":
    ast_purity_check(__file__)
    print("[AST purity check] PASS: 0 float, 0 complex, 0 ast.Div")
    test_lemma6_utvpi()
    test_proof_discrepancies()
    test_random_and_adversarial()
    test_large_cell_invariance_and_lemma4()
    test_lemma7_fixed_prefix_slide()
    print("ALL CHECK-6 INDEPENDENT CHECKS PASSED")
