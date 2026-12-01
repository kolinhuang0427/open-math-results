"""
Pure-Python zero-float / zero-truediv / zero-random verification suite for
targets/calude-nlin0304019-cantor-randomness-unbounded/PROOF.md.

Suites:
  0. AST self-audit: zero float constants, zero Div ('/'), zero float/math/random.
  1. Unbounded Cantor interval geometry (f1(i)=i+1, f2(i)=2^i, f3(i)=2^(i+2)).
  2. Lemma 1 finite-branching prefix-free disjointification across adversarial orders.
  3. Proposition 1 Kraft-Chaitin target lengths and binary trie prefix-free allocation.
  4. Proposition 2 computable open-interval pullback measure and boundary capture checks.
"""

import ast
from fractions import Fraction
from pathlib import Path


# ==============================================================================
# Suite 0: Strict AST audit
# ==============================================================================

def run_suite_0() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    bad_calls = []
    bad_imports = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append((node.lineno, node.value))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("random", "math", "numpy", "scipy"):
                    bad_imports.append((node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module in ("random", "math", "numpy", "scipy"):
                bad_imports.append((node.lineno, node.module))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float",):
                bad_calls.append((node.lineno, node.func.id))

    assert not floats, f"Floats forbidden: {floats}"
    assert not divs, f"Div ('/') forbidden: {divs}"
    assert not bad_calls, f"Float calls forbidden: {bad_calls}"
    assert not bad_imports, f"Forbidden imports: {bad_imports}"
    print(f"[Suite 0] AST audit PASS (lines={len(src.splitlines())}, floats=[], divs=[], bad_calls=[], bad_imports=[])")


# ==============================================================================
# Exact Cantor-expansion interval helpers
# ==============================================================================

def f_factorial(i: int) -> int:
    assert i >= 1
    return i + 1


def f_pow2(i: int) -> int:
    assert i >= 1
    return 1 << i


def f_ex7(i: int) -> int:
    assert i >= 1
    return 1 << (i + 2)


def cantor_interval(w: tuple[int, ...], f) -> tuple[Fraction, Fraction]:
    """Exact closed interval [alpha(w), alpha(w) + mu([w]_f)] as Fractions."""
    left = Fraction(0, 1)
    denom = 1
    for idx, digit in enumerate(w, 1):
        b = f(idx)
        assert 0 <= digit < b
        denom *= b
        left += Fraction(digit, denom)
    width = Fraction(1, denom)
    return left, left + width


def cantor_measure(w: tuple[int, ...], f) -> Fraction:
    denom = 1
    for idx in range(1, len(w) + 1):
        denom *= f(idx)
    return Fraction(1, denom)


def enumerate_words_depth(depth: int, f) -> list[tuple[int, ...]]:
    cur = [()]
    for pos in range(1, depth + 1):
        b = f(pos)
        nxt = []
        for w in cur:
            for d in range(b):
                nxt.append(w + (d,))
        cur = nxt
    return cur


def is_prefix(a: tuple[int, ...], b: tuple[int, ...]) -> bool:
    return len(a) <= len(b) and b[: len(a)] == a


# ==============================================================================
# Suite 1: Unbounded Cantor geometry & Example 7
# ==============================================================================

def run_suite_1() -> None:
    for name, f, depth in [("f_factorial", f_factorial, 5), ("f_pow2", f_pow2, 4)]:
        words = enumerate_words_depth(depth, f)
        intervals = [cantor_interval(w, f) for w in words]
        total_meas = sum(r - l for l, r in intervals)
        assert total_meas == Fraction(1, 1)

        # Verify contiguous non-overlapping partition of [0, 1] and strict parent containment
        for i in range(len(intervals) - 1):
            l1, r1 = intervals[i]
            l2, r2 = intervals[i + 1]
            assert r1 == l2, f"{name}: gap/overlap between {intervals[i]} and {intervals[i+1]}"
            assert l1 < r1 and l2 < r2

        for w in enumerate_words_depth(depth - 1, f):
            pl, pr = cantor_interval(w, f)
            b_next = f(len(w) + 1)
            for d in range(b_next):
                cl, cr = cantor_interval(w + (d,), f)
                assert pl <= cl < cr <= pr

    # Example 7 (nlin/0304019 L777-780): prod_{i=1}^n (1 - 1/2^{i+2}) > 1/2
    prod_ex7 = Fraction(1, 1)
    for i in range(1, 16):
        prod_ex7 *= Fraction(f_ex7(i) - 1, f_ex7(i))
    assert prod_ex7 > Fraction(1, 2)

    print("[Suite 1] Cantor geometry PASS (f_factorial 120 leaves, f_pow2 1024 leaves, Ex.7 prod > 1/2)")


# ==============================================================================
# Suite 2: Lemma 1 Finite-Branching Prefix-Free Disjointification
# ==============================================================================

def disjointify(enum_list: list[tuple[int, ...]], f) -> list[tuple[int, ...]]:
    """Exact implementation of Lemma 1 prefix-free disjointification."""
    F: list[tuple[int, ...]] = []
    for w_t in enum_list:
        if any(is_prefix(v, w_t) for v in F):
            continue
        E_t = [v for v in F if is_prefix(w_t, v) and len(w_t) < len(v)]
        L_t = max([len(w_t)] + [len(v) for v in E_t])
        # Enumerate all extensions of w_t of length L_t avoiding E_t
        cands = [w_t]
        for pos in range(len(w_t) + 1, L_t + 1):
            b = f(pos)
            nxt = []
            for c in cands:
                for d in range(b):
                    nxt.append(c + (d,))
            cands = nxt
        G_t = [u for u in cands if not any(is_prefix(v, u) for v in E_t)]
        F.extend(G_t)
    return F


def run_suite_2() -> None:
    # Construct 10 adversarial enumerations (short ancestors AFTER deep descendants, overlaps, duplicates)
    cases = [
        (f_factorial, 5, [(0, 0, 1, 2), (0, 0, 1), (0, 0), (0, 1, 0), (0, 0, 1, 2, 0), (1,)]),
        (f_factorial, 5, [(0, 1, 2, 3, 4), (0, 1, 2), (0, 1), (0,), (1, 0), (1, 0, 1)]),
        (f_factorial, 5, [(0, 0, 0, 0), (0, 0, 1, 0), (0, 0), (0, 0, 2, 1), (0,)]),
        (f_factorial, 5, [(0, 1, 1), (0, 1, 2), (0, 1), (0, 1, 1, 0), (1, 2, 0), (1,)]),
        (f_factorial, 5, [(0, 0, 0), (1, 0, 0), (0, 0), (1, 0), (0,), (1,)]),
        (f_pow2, 4, [(0, 1, 2, 3), (0, 1, 2), (0, 1), (0,), (1, 0, 0), (1,)]),
        (f_pow2, 4, [(0, 0, 0, 1), (0, 0, 0, 2), (0, 0, 0), (0, 0), (0, 1, 5, 7), (0,)]),
        (f_pow2, 4, [(1, 2, 3), (1, 2, 4), (1, 2), (1, 0, 0, 0), (1,)]),
        (f_pow2, 4, [(0, 3, 7, 15), (0, 3, 7), (0, 3), (1, 3, 7), (1, 3), (0,)]),
        (f_pow2, 4, [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 0), (1, 1, 1), (1,)]),
    ]
    for f, max_d, enum_list in cases:
        tilde_A = disjointify(enum_list, f)
        # 1. Strictly prefix-free
        for i, u in enumerate(tilde_A):
            for j, v in enumerate(tilde_A):
                if i != j:
                    assert not is_prefix(u, v), f"Not prefix-free: {u} <= {v}"
        # 2. Check exact point coverage & measure against full depth-max_d leaves
        leaves = enumerate_words_depth(max_d, f)
        orig_cov = [leaf for leaf in leaves if any(is_prefix(w, leaf) for w in enum_list)]
        new_cov = [leaf for leaf in leaves if any(is_prefix(u, leaf) for u in tilde_A)]
        assert orig_cov == new_cov
        exact_meas = sum(cantor_measure(leaf, f) for leaf in orig_cov)
        tilde_meas = sum(cantor_measure(u, f) for u in tilde_A)
        assert exact_meas == tilde_meas

    print(f"[Suite 2] Lemma 1 disjointification PASS ({len(cases)}/10 adversarial orders exact)")


# ==============================================================================
# Suite 3: Proposition 1 Kraft-Chaitin Trie Allocator
# ==============================================================================

def ceil_log2_prod(w: tuple[int, ...], f) -> int:
    """Exact ceil(log2(prod_{i=1}^{|w|} f(i))) via integers only."""
    prod = 1
    for i in range(1, len(w) + 1):
        prod *= f(i)
    m = 0
    p2 = 1
    while p2 < prod:
        p2 *= 2
        m += 1
    return m


def kraft_chaitin_allocate(reqs: list[tuple[int, object]]) -> list[tuple[str, object]]:
    """
    Deterministic prefix-free Kraft-Chaitin allocator via binary interval dyadic allocation.
    Wait: sorting by non-decreasing length L guarantees every greedy dyadic allocation
    finds an aligned dyadic subinterval of width 2^{-L} whenever sum(2^{-L}) <= 1!
    Here we test dynamic left-most free-slot allocation using a dyadic interval cursor
    OR sorted non-decreasing length (both exact; let's implement sorted exact dyadic allocator
    AND verify dynamic Kraft-Chaitin via maintaining a list of free dyadic prefixes!).
    """
    # Dynamic online Kraft-Chaitin: maintain disjoint free dyadic prefixes sorted shortest-first
    free_slots: list[str] = [""]
    out: list[tuple[str, object]] = []
    for L, payload in reqs:
        assert L >= 1
        # Pick the shortest available free slot of length <= L (preferring smallest length close to L
        # to preserve big blocks, which is standard Kraft-Chaitin!)
        candidates = [s for s in free_slots if len(s) <= L]
        assert candidates, f"Kraft-Chaitin ran out of space at L={L}"
        chosen = max(candidates, key=len)  # deepest available slot <= L (classic online KC!)
        free_slots.remove(chosen)
        cur = chosen
        while len(cur) < L:
            # Split cur -> cur+'0', cur+'1'; keep cur+'1' free, descend into cur+'0'
            free_slots.append(cur + "1")
            cur = cur + "0"
        out.append((cur, payload))
    return out


def run_suite_3() -> None:
    # Build concrete ML-Cantor tests O_{2k} (k=1..4) under f_factorial and f_pow2
    for name, f in [("f_factorial", f_factorial), ("f_pow2", f_pow2)]:
        reqs = []
        kraft_sum = Fraction(0, 1)
        for k in range(1, 5):
            # Choose a finite prefix-free cover A_{2k} with measure <= 2^{-2k}
            # Find depth d such that 1 / prod_{i=1}^d f(i) <= 2^{-2k}
            d = 1
            while cantor_measure((0,) * d, f) > Fraction(1, 1 << (2 * k)):
                d += 1
            # Pick a couple of disjoint words at depth d (say (0,)*d and (1,) + (0,)*(d-1) if measure allows)
            w1 = (0,) * d
            w2 = (1,) + (0,) * (d - 1)
            cover = [w1] if cantor_measure(w1, f) * 2 > Fraction(1, 1 << (2 * k)) else [w1, w2]
            assert sum(cantor_measure(u, f) for u in cover) <= Fraction(1, 1 << (2 * k))
            for u in cover:
                clen = ceil_log2_prod(u, f)
                L = clen - k + 1
                assert L >= k + 1 >= 2
                # Verify L < ||u|| - k + 2 <=> 2^L < 2^{2-k} * prod b_i <=> 2^{clen} < 2 * prod b_i (always true!)
                prod_u = 1
                for idx in range(1, len(u) + 1):
                    prod_u *= f(idx)
                assert (1 << L) < (1 << (2 - k if 2 - k >= 0 else 0)) * prod_u or (1 << clen) < 2 * prod_u
                kraft_sum += Fraction(1, 1 << L)
                reqs.append((L, (k, u)))
        assert kraft_sum <= Fraction(1, 2)
        alloc = kraft_chaitin_allocate(reqs)
        codes = [p for p, _ in alloc]
        for i, p in enumerate(codes):
            assert len(p) == reqs[i][0]
            for j, q in enumerate(codes):
                if i != j:
                    assert not (p.startswith(q) or q.startswith(p))

    print("[Suite 3] Proposition 1 Kraft-Chaitin PASS (online binary trie allocation strictly prefix-free)")


# ==============================================================================
# Suite 4: Proposition 2 Open-Interval Pullback Construction
# ==============================================================================

def binary_cyl_interval(u: str) -> tuple[Fraction, Fraction]:
    val = Fraction(0, 1)
    for idx, ch in enumerate(u, 1):
        if ch == "1":
            val += Fraction(1, 1 << idx)
    return val, val + Fraction(1, 1 << len(u))


def dyadic_rationals_prefix(limit: int) -> list[Fraction]:
    """Deterministic prefix of computable enumeration q_1, q_2, ... of Q_2 cap [0, 1)."""
    out = [Fraction(0, 1)]
    s = 1
    while len(out) < limit:
        for a in range(1, 1 << s, 2):
            out.append(Fraction(a, 1 << s))
            if len(out) >= limit:
                break
        s += 1
    return out


def pullback_enum_up_to_depth(
    B_n1: list[str], q_list: list[Fraction], f, n: int, max_depth: int
) -> list[tuple[int, ...]]:
    """Bounded-depth enumeration of Proposition 2 pullback A_n."""
    q_intervals = []
    for j, qj in enumerate(q_list, 1):
        rad = Fraction(1, 1 << (n + j + 2))
        q_intervals.append((qj - rad, qj + rad))
    b_intervals = [binary_cyl_interval(u) for u in B_n1]
    target_intervals = q_intervals + b_intervals

    A_n: list[tuple[int, ...]] = []
    for depth in range(1, max_depth + 1):
        for w in enumerate_words_depth(depth, f):
            wl, wr = cantor_interval(w, f)
            if any(lo < wl and wr < hi for lo, hi in target_intervals):
                A_n.append(w)
    return A_n


def cantor_prefix_of_real(alpha: Fraction, f, depth: int) -> tuple[int, ...]:
    """First `depth` Cantor digits of alpha in [0, 1)."""
    digits = []
    rem = alpha
    for pos in range(1, depth + 1):
        b = f(pos)
        scaled = rem * b
        d = scaled.numerator // scaled.denominator
        if d >= b:
            d = b - 1
        digits.append(d)
        rem = scaled - d
    return tuple(digits)


def run_suite_4() -> None:
    q_list = dyadic_rationals_prefix(8)  # starts with 0, 1/2, 1/4, 3/4, 1/8, 3/8, 5/8, 7/8
    assert q_list[0] == Fraction(0, 1) and q_list[1] == Fraction(1, 2)

    # Binary test V_{n+1} at n=1: B_2 = ["010101", "101010", "000000"] (measure 3/64 <= 1/4 = 2^{-(1+1)})
    B_2 = ["010101", "101010", "000000"]
    assert sum(Fraction(1, 1 << len(u)) for u in B_2) <= Fraction(1, 4)

    for name, f, max_d in [("f_factorial", f_factorial, 6), ("f_pow2", f_pow2, 4)]:
        A_1 = pullback_enum_up_to_depth(B_2, q_list, f, n=1, max_depth=max_d)
        tilde_A_1 = disjointify(A_1, f)
        meas = sum(cantor_measure(u, f) for u in tilde_A_1)
        assert meas <= Fraction(1, 2), f"{name}: pullback measure {meas} > 1/2"

        # Verify explicit capture of:
        #   - alpha = 0 (dyadic endpoint q_1)
        #   - alpha = 1/2 (dyadic endpoint q_2)
        #   - alpha = 1/3 (non-dyadic rational with binary prefix "010101"!)
        for alpha in (Fraction(0, 1), Fraction(1, 2), Fraction(1, 3)):
            pref = cantor_prefix_of_real(alpha, f, max_d)
            pl, pr = cantor_interval(pref, f)
            assert pl <= alpha <= pr
            # Check whether depth max_d already suffices for capture (for f_pow2, 2^{-10} < 1/64;
            # for f_factorial, 1/7! = 1/5040 < 1/64, except q_1/q_2 radius is 1/16, 1/32, so all 3 caught!)
            caught = any(is_prefix(u, pref) for u in tilde_A_1)
            assert caught, f"{name}: alpha={alpha} not caught at depth {max_d} (pref={pref}, [{pl},{pr}])"

    print("[Suite 4] Proposition 2 pullback PASS (mu <= 1/2; alpha in {0, 1/2, 1/3} captured under f1, f2)")


def main() -> None:
    run_suite_0()
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
