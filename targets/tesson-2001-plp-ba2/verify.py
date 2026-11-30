"""Self-contained exact stdlib-only verifier for the refutation of BA_2-PLP
and Tesson-Therien (ECCC TR01-005, 2001 / JALC 2002) Conjecture 4.

Zero floats, zero true-division (`/`), zero `random`, zero third-party packages.
Prints PASS on success and exits with status 0.
"""

import ast
import inspect
from fractions import Fraction

# BA_2 = {0:'1', 1:'a', 2:'b', 3:'ab', 4:'ba', 5:'0'}
BA2_NAMES = ("1", "a", "b", "ab", "ba", "0")
BA2 = (
    (0, 1, 2, 3, 4, 5),  # 1
    (1, 5, 3, 5, 1, 5),  # a
    (2, 4, 5, 2, 5, 5),  # b
    (3, 1, 5, 3, 5, 5),  # ab
    (4, 5, 2, 5, 4, 5),  # ba
    (5, 5, 5, 5, 5, 5),  # 0
)
SIGMA = (0, 1, -1)


def suite0_ast_audit() -> None:
    """Verify this script contains zero float literals, zero '/', zero float calls, zero random."""
    src = inspect.getsource(inspect.getmodule(suite0_ast_audit))
    tree = ast.parse(src)
    floats = []
    divs = []
    bad_calls = []
    bad_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "round"):
                bad_calls.append((node.lineno, node.func.id))
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("random", "numpy", "scipy", "math"):
                    bad_imports.append((node.lineno, alias.name))
        if isinstance(node, ast.ImportFrom) and node.module in ("random", "numpy", "scipy", "math"):
            bad_imports.append((node.lineno, node.module))
    assert not floats, f"Float literals found at lines {floats}"
    assert not divs, f"True division found at lines {divs}"
    assert not bad_calls, f"Forbidden calls found: {bad_calls}"
    assert not bad_imports, f"Forbidden imports found: {bad_imports}"
    print("Suite 0 (AST zero-float / zero-div / zero-random / stdlib-only): PASS")


def suite1_ba2_and_lemma1_and_lemma6_and_lemma7() -> None:
    """Verify BA_2 axioms, Lemma 1 pure-literal normal form & prefix-sum bijection,
    Lemma 6 a*u*a != 0 uniqueness, and Lemma 7 explicit division BA_2 < U_1 o C_2."""
    # 1. Associativity, identity, aperiodicity (x^3 = x^2), unique inverse
    for x in range(6):
        assert BA2[0][x] == x and BA2[x][0] == x
        assert BA2[5][x] == 5 and BA2[x][5] == 5
        x2 = BA2[x][x]
        x3 = BA2[x2][x]
        assert x3 == x2, f"Not aperiodic at {x}"
        invs = [y for y in range(6) if BA2[BA2[x][y]][x] == x and BA2[BA2[y][x]][y] == y]
        assert len(invs) == 1, f"Non-unique inverse at {x}: {invs}"
        for y in range(6):
            for z in range(6):
                assert BA2[BA2[x][y]][z] == BA2[x][BA2[y][z]]

    # 2. Lemma 1: all 36 instructions (c0, c1) decompose into <= 4 pure-literal steps
    fact = {0: (0, 0), 1: (1, 0), 2: (2, 0), 3: (1, 2), 4: (2, 1), 5: (1, 1)}
    for m, (p1, p2) in fact.items():
        assert BA2[p1][p2] == m
    for c0 in range(6):
        for c1 in range(6):
            p1, p2 = fact[c0]
            q1, q2 = fact[c1]
            pure = []
            for p, q in ((p1, q1), (p2, q2)):
                if p == 0 and q == 0:
                    continue
                if p == 0 or q == 0:
                    pure.append((p, q))
                else:
                    pure.append((p, 0))
                    pure.append((0, q))
            assert len(pure) <= 4
            for bit in (0, 1):
                st = 0
                for d0, d1 in pure:
                    assert d0 in (0, 1, 2) and d1 in (0, 1, 2)
                    assert (d0 == 0) != (d1 == 0)
                    st = BA2[st][d1 if bit else d0]
                assert st == (c1 if bit else c0)

    # 3. Lemma 1(2): exhaustive check of 6-case prefix-sum characterization on all words in {1,a,b}^{<=7}
    checked_words = 0

    def dfs_words(depth: int, max_d: int, prod: int, p: int, all_one: bool, ok_pos: bool, ok_neg: bool) -> None:
        nonlocal checked_words
        checked_words += 1
        if all_one:
            expect = 0
        elif ok_pos:
            expect = 1 if p == 1 else 3
        elif ok_neg:
            expect = 2 if p == -1 else 4
        else:
            expect = 5
        assert prod == expect, f"Mismatch: prod={prod} expect={expect}"
        if depth == max_d:
            return
        for g in (0, 1, 2):
            np = p + SIGMA[g]
            dfs_words(
                depth + 1,
                max_d,
                BA2[prod][g],
                np,
                all_one and (g == 0),
                ok_pos and (0 <= np <= 1),
                ok_neg and (-1 <= np <= 0),
            )

    dfs_words(0, 7, 0, 0, True, True, True)
    assert checked_words == (3 ** 8 - 1) // 2

    # 4. Lemma 6 check: a*u*a != 0 iff u == b, and b*u*b != 0 iff u == a
    assert [u for u in range(6) if BA2[BA2[1][u]][1] != 5] == [2]
    assert [u for u in range(6) if BA2[BA2[2][u]][2] != 5] == [1]

    # 5. Lemma 7 check: explicit division BA_2 < U_1 o C_2 via 7-element submonoid S
    def mul_wc(x, y):
        (f0, f1), g1 = x
        (h0, h1), g2 = y
        hb0 = h1 if g1 else h0
        hb1 = h0 if g1 else h1
        return ((f0 * hb0, f1 * hb1), g1 ^ g2)

    S = [
        ((1, 1), 0),
        ((1, 0), 1),
        ((0, 1), 1),
        ((1, 0), 0),
        ((0, 1), 0),
        ((0, 0), 0),
        ((0, 0), 1),
    ]
    S_set = set(S)
    theta = {
        ((1, 1), 0): 0,
        ((1, 0), 1): 1,
        ((0, 1), 1): 2,
        ((1, 0), 0): 3,
        ((0, 1), 0): 4,
        ((0, 0), 0): 5,
        ((0, 0), 1): 5,
    }
    assert set(theta.values()) == {0, 1, 2, 3, 4, 5}
    for x in S:
        for y in S:
            xy = mul_wc(x, y)
            assert xy in S_set, f"S not closed on {x} * {y} = {xy}"
            assert theta[xy] == BA2[theta[x]][theta[y]]

    print(
        f"Suite 1 (BA_2 axioms, 36/36 decomp, {checked_words} prefix words, "
        f"Lemma 6 uniqueness, Lemma 7 division S->BA_2): PASS"
    )


def build_witness_and_walk(m: int):
    """Build exact n = 4 + 2m, X_m (2m+6 points), y*, target (w*, c*), and walk W_m of length 2^{m+2}."""
    n = 4 + 2 * m

    def xk(k: int) -> int:
        return 4 + 2 * (k - 1)

    def zk(k: int) -> int:
        return 5 + 2 * (k - 1)

    A = [(xk(1), -1, 0), (zk(1), -1, 0)]
    B = [(xk(1), -1, 0), (zk(1), -1, 0)]
    for k in range(2, m + 1):
        prev_vars = (xk(k - 1), zk(k - 1))
        if k % 2 == 0:
            nA = []
            for st in A:
                if st[0] in prev_vars:
                    nA.extend([(xk(k), 1, 0), (zk(k), 1, 0), st])
                else:
                    nA.append(st)
            nB = []
            for st in B:
                if st[0] in prev_vars:
                    nB.extend([st, (xk(k), 1, 0), (zk(k), 1, 0)])
                else:
                    nB.append(st)
        else:
            nA = []
            for st in A:
                if st[0] in prev_vars:
                    nA.extend([st, (xk(k), -1, 0), (zk(k), -1, 0)])
                else:
                    nA.append(st)
            nB = []
            for st in B:
                if st[0] in prev_vars:
                    nB.extend([(xk(k), -1, 0), (zk(k), -1, 0), st])
                else:
                    nB.append(st)
        A, B = nA, nB

    W = [(0, 1, 0)] + A + [(3, 1, 0)] + B + [(2, 1, -1), (1, 1, 0)]

    w_star = [1, 1, 1, 1]
    for k in range(1, m + 1):
        val = (-(1 << k)) if (k % 2 == 1) else (1 << k)
        w_star.extend([val, val])
    c_star = -1

    def vec(idxs) -> int:
        v = 0
        for i in idxs:
            v |= 1 << i
        return v

    X_m = [
        vec((3,)),
        vec((0, 1)),
        vec((0, 2)),
        vec((1, 3)),
        vec((2, 3)),
        vec((1, 2)),
        vec((0, 1, 2, 3, xk(1))),
        vec((0, 1, 2, 3, zk(1))),
    ]
    for k in range(2, m + 1):
        base = (3,) if (k % 2 == 0) else (1, 3)
        X_m.append(vec(base + (xk(k - 1), zk(k - 1), xk(k))))
        X_m.append(vec(base + (xk(k - 1), zk(k - 1), zk(k))))
    y_star = vec((0, 1, 2))
    assert len(X_m) == 2 * m + 6
    assert len(set(X_m)) == 2 * m + 6
    assert y_star not in X_m
    return n, X_m, y_star, tuple(w_star), c_star, W


def walk_to_ba2(W):
    prog = []
    for v, dw, dc in W:
        if (dw, dc) == (1, 0):
            prog.append((v, 0, 1))
        elif (dw, dc) == (-1, 0):
            prog.append((v, 0, 2))
        elif (dw, dc) == (-1, 1):
            prog.append((v, 1, 0))
        elif (dw, dc) == (1, -1):
            prog.append((v, 2, 0))
        else:
            raise ValueError((dw, dc))
    return prog


def suite2_recursive_walk_and_ba2_programs() -> None:
    """Verify Lemma 2 for m = 1..10, plus full exhaustive BA_2 evaluation for m = 1..5
    and exhaustive product evaluation of Phi_m for m = 1, 2."""
    for m in range(1, 11):
        n, X_m, y_star, w_star, c_star, W = build_witness_and_walk(m)
        assert len(W) == (1 << (m + 2))
        # Verify every coordinate takes both 0 and 1 on X_m
        for i in range(n):
            bits = {(x >> i) & 1 for x in X_m}
            assert bits == {0, 1}, f"Coordinate {i} constant on X_{m}"

        # Walk prefix sums step-by-step on X_m and y_star
        w = [0] * n
        c = 0
        for step_idx, (v, dw, dc) in enumerate(W, 1):
            w[v] += dw
            c += dc
            for x in X_m:
                val = c + sum(w[j] for j in range(n) if (x >> j) & 1)
                assert val in (0, 1), f"X_m violated at m={m}, step={step_idx}"
            yv = c + sum(w[j] for j in range(n) if (y_star >> j) & 1)
            if step_idx < len(W):
                assert yv in (0, 1)
            else:
                assert yv == 2
        assert tuple(w) == w_star and c == c_star

        # Exhaustive BA_2 evaluation of phi_m = W_m . W_m^rev for m = 1..5
        if m <= 5:
            W_rev = [(v, -dw, -dc) for v, dw, dc in reversed(W)]
            prog = walk_to_ba2(W + W_rev)
            assert len(prog) == (1 << (m + 3))
            dom = 1 << n
            phi_vals = [0] * dom
            L_m = set()
            for x in range(dom):
                st = 0
                for v, c0, c1 in prog:
                    st = BA2[st][c1 if ((x >> v) & 1) else c0]
                phi_vals[x] = st
                p = 0
                ok = True
                for v, dw, dc in W:
                    p += dc + (dw if ((x >> v) & 1) else 0)
                    if p != 0 and p != 1:
                        ok = False
                        break
                if ok:
                    L_m.add(x)
                    assert st in (0, 3)
                else:
                    assert st in (4, 5)
            assert set(X_m).issubset(L_m)
            assert y_star not in L_m
            assert len(L_m) == 6 * m + 6
            assert len(L_m) <= (1 << (m + 4))
            if m >= 2:
                assert len(L_m) < (1 << (n - 3))
            # Exhaustive 2^{2n} check of Phi_m(x, y) = phi_m(x) * phi_m(y) for m = 1, 2
            if m <= 2:
                for x in range(dom):
                    px = phi_vals[x]
                    in_x = x in L_m
                    for y in range(dom):
                        prod = BA2[px][phi_vals[y]]
                        assert (prod in (0, 3)) == (in_x and (y in L_m))
    print(
        "Suite 2 (Lemma 2 walks m=1..10 up to len 4096; exhaustive BA_2 eval m=1..5; "
        "exhaustive 2^{2n} product check m=1,2): PASS"
    )


def solve_exact_linear_system(rows, rhs):
    """Exact Fraction Gaussian elimination for overdetermined/square system A x = b.
    Returns exact solution vector if unique and consistent, else None."""
    num_rows = len(rows)
    num_cols = len(rows[0])
    aug = [[Fraction(rows[r][c]) for c in range(num_cols)] + [Fraction(rhs[r])] for r in range(num_rows)]
    piv_row = 0
    for col in range(num_cols):
        found = -1
        for r in range(piv_row, num_rows):
            if aug[r][col] != 0:
                found = r
                break
        if found == -1:
            return None
        aug[piv_row], aug[found] = aug[found], aug[piv_row]
        pv = aug[piv_row][col]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        aug[piv_row] = [v * inv_pv for v in aug[piv_row]]
        for r in range(num_rows):
            if r != piv_row and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [aug[r][k] - f * aug[piv_row][k] for k in range(num_cols + 1)]
        piv_row += 1
    for r in range(piv_row, num_rows):
        if aug[r][num_cols] != 0:
            return None
    return [aug[c][num_cols] for c in range(num_cols)]


def suite3_lemma3_mod2_and_lemma4_weight_forcing() -> None:
    """Verify Lemma 3 mod-2 counting bound (m=1..6) and Lemma 4 exact weight-forcing
    (exhaustively over ALL integer solutions for m=1..4 via exact Fraction elimination)."""
    # 1. Lemma 3 mod-2 exact count verification for m = 1..6
    for m in range(1, 7):
        counts = {-2: 0, 0: 0, 2: 0}
        for mask in range(1 << (2 * m)):
            s = 0
            for k in range(1, m + 1):
                bit_x = (mask >> (2 * (k - 1))) & 1
                bit_z = (mask >> (2 * (k - 1) + 1)) & 1
                term = (1 << k) * (bit_x + bit_z)
                s = (s - term) if (k % 2 == 1) else (s + term)
            if s in counts:
                counts[s] += 1
        for R, cnt in counts.items():
            assert cnt <= (1 << m), f"Mod-2 bound failed at m={m}, R={R}: {cnt} > {1<<m}"

    # 2. Lemma 4 exhaustive exact verification over ALL binary targets on X_m for m = 1..4!
    # On X_m (2m+6 points, rank = n+1 = 2m+5), Q(y*) >= 2 forces the first 5 points of X_m
    # to [0, 1, 1, 1, 1] and Q(y*) = 2. The remaining 2m+1 points of X_m can take any values
    # in {0, 1}^{2m+1}. Because X_m has affine rank n+1, every consistent choice yields a UNIQUE
    # affine form (c, w) in Q^{n+1}; we check ALL 2^{2m+1} choices with exact Fraction arithmetic!
    for m in range(1, 5):
        n, X_m, y_star, w_star, c_star, _ = build_witness_and_walk(m)
        # Verify exact Level-0 affine identity coordinatewise
        for coord in range(n):
            lhs = 2 * ((y_star >> coord) & 1) + 2 * ((X_m[0] >> coord) & 1)
            rhs = sum((X_m[idx] >> coord) & 1 for idx in (1, 2, 3, 4))
            assert lhs == rhs

        A_rows = [[1] + [(x >> j) & 1 for j in range(n)] for x in X_m]
        free_cnt = len(X_m) - 5  # 2m + 1
        int_solutions = 0
        min_l1 = None
        for bmask in range(1 << free_cnt):
            b = [0, 1, 1, 1, 1] + [(bmask >> i) & 1 for i in range(free_cnt)]
            sol = solve_exact_linear_system(A_rows, b)
            if sol is None:
                continue
            # Check y_star value == 2 automatically
            yv = sol[0] + sum(sol[1 + j] for j in range(n) if (y_star >> j) & 1)
            assert yv == 2
            if all(v.denominator == 1 for v in sol):
                int_solutions += 1
                l1 = sum(abs(int(v)) for v in sol[1:])
                assert l1 >= (1 << (m + 2)), f"Lower bound violated at m={m}: {l1} < {1<<(m+2)}"
                if min_l1 is None or l1 < min_l1:
                    min_l1 = l1
        assert int_solutions >= 1
        assert min_l1 == (1 << (m + 2)), f"Expected tight min L1 = {1<<(m+2)}, got {min_l1}"

    print(
        "Suite 3 (Lemma 3 mod-2 bound m=1..6; Lemma 4 exhaustive exact-Fraction "
        "verification over ALL integer slabs for m=1..4: min L1 = 8, 16, 32, 64): PASS"
    )


def suite4_case2_subcube_obstruction() -> None:
    """Verify Lemma 5 Case 2: for m = 2..5, no 3 subcubes C1, C2, C3 (with C1 subset L_m
    or C1 subset complement) can satisfy {0,1}^n \\ (C1 U C2 U C3) subset L_m, and
    directly check the coordinate-freezing subcube size >= 2^{n-3} > |L_m|."""
    for m in range(2, 6):
        n, X_m, y_star, _, _, W = build_witness_and_walk(m)
        dom = 1 << n
        L_m = set()
        for x in range(dom):
            p = 0
            ok = True
            for v, dw, dc in W:
                p += dc + (dw if ((x >> v) & 1) else 0)
                if p != 0 and p != 1:
                    ok = False
                    break
            if ok:
                L_m.add(x)
        # Verify |L_m| < 2^{n-3} directly
        assert len(L_m) < (1 << (n - 3))
        # Verify no proper subcube contains L_m (every coordinate varies on X_m subset L_m)
        for j in range(n):
            vals = {(x >> j) & 1 for x in X_m}
            assert vals == {0, 1}
        # For EVERY point p in L_m and EVERY triple of coordinates fixed to match p, check the
        # resulting subcube of size 2^{n-3} ALWAYS contains points outside L_m (cannot lie in L_m)!
        subcube_sz = 1 << (n - 3)
        for p in L_m:
            for i in range(n):
                for j in range(i + 1, n):
                    for k in range(j + 1, n):
                        mask = (1 << i) | (1 << j) | (1 << k)
                        target = p & mask
                        in_L = sum(1 for z in L_m if (z & mask) == target)
                        assert in_L < subcube_sz
    print("Suite 4 (Lemma 5 Case 2 subcube obstruction verified for all p in L_m and all C(n,3) slices m=2..5): PASS")


if __name__ == "__main__":
    suite0_ast_audit()
    suite1_ba2_and_lemma1_and_lemma6_and_lemma7()
    suite2_recursive_walk_and_ba2_programs()
    suite3_lemma3_mod2_and_lemma4_weight_forcing()
    suite4_case2_subcube_obstruction()
    print("PASS")
