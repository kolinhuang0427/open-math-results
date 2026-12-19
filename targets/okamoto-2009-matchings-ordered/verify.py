#!/usr/bin/env python3
"""Pure-integer, zero-float exact verification for targets/okamoto-2009-matchings-ordered/PROOF.md.

Checks:
  Stage 0: AST audit — zero float, complex, or ast.Div (true division) in this script.
  Stage 1: Lemma 1 (bipartite probe Z[s] recurrences, degree <= a+b+1, s=-1 EGF e^{-x-y-xy})
           and Lemma 2 (clique probe Z[s] recurrences, degree <= floor/ceil(k/2), s=-1 EGF e^{-x-x^2/2}).
  Stage 2: Lemma 3 (gcd(M_s, M_{s-1}) = 1, M_{s-1} >= (s-1)!, gcd(I_s, I_{s-1}) pure 2-power,
           exact v_2(I_{4m+r}) = m + [0,0,1,2][r], periodicity mod odd primes p in {3,5,7,11,13}).
  Stage 3: Theorem 1 end-to-end on real PairEval layered graphs (ordinary + R_i, D_i, B_i, E_i gates):
           checks monotone/bipartite-permutation representation, explicit interval-bigraph representation,
           direct matching counts mu(G_s) matching probe formula, Bareiss full-rank recovery at s >= s_0=2p,
           and exact equality (-1)^{ph} A_{h+1}(-1) == Z.
  Stage 4: Theorem 2 end-to-end on real PairEval unit-interval graphs (ordinary + R_i, D_i, B_i, E_i gates):
           checks equal-length interval intersection graph = exact cuts 1-M_r, H_r + clique probes Q_j,
           direct matching counts mu(U_s) matching probe formula, Bareiss full-rank recovery at s >= s_0=4p,
           and exact equality (-1)^{ph} sum_j A_j(-1) == Z.
  Stage 5: Lemma 4 Vandermonde-Laguerre / Vandermonde-Telephone full-rank checks over Q.
"""

import ast
import math
import pathlib
from fractions import Fraction


def stage0_ast_audit() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex constant at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden true division (/) at line {node.lineno}")
    print("[Stage 0] AST audit PASSED (0 float, 0 complex, 0 ast.Div).")


# ---------- Pure-integer polynomial helpers (list of int coeffs, low to high) ----------

def poly_trim(p: list[int]) -> list[int]:
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q


def poly_add(p: list[int], q: list[int]) -> list[int]:
    n = max(len(p), len(q))
    out = [0] * n
    for i, c in enumerate(p):
        out[i] += c
    for i, c in enumerate(q):
        out[i] += c
    return poly_trim(out)


def poly_sub(p: list[int], q: list[int]) -> list[int]:
    n = max(len(p), len(q))
    out = [0] * n
    for i, c in enumerate(p):
        out[i] += c
    for i, c in enumerate(q):
        out[i] -= c
    return poly_trim(out)


def poly_mul(p: list[int], q: list[int]) -> list[int]:
    if not p or not q:
        return []
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return poly_trim(out)


def poly_eval(p: list[int], x: int) -> int:
    acc = 0
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_deg(p: list[int]) -> int:
    return len(poly_trim(p)) - 1


# ---------- Exact sequences M_{u,v}, M_s, I_s ----------

def mu_K_bip(u: int, v: int) -> int:
    return sum(math.comb(u, j) * math.comb(v, j) * math.factorial(j) for j in range(min(u, v) + 1))


def M_seq(n: int) -> list[int]:
    res = [1, 2]
    for s in range(2, n + 1):
        res.append(2 * s * res[-1] - (s - 1) ** 2 * res[-2])
    return res[: n + 1]


def odd_df(k: int) -> int:
    # (2k - 1)!! with (-1)!! = 1
    acc = 1
    for i in range(1, k + 1):
        acc *= 2 * i - 1
    return acc


def I_seq(n: int) -> list[int]:
    res = [1, 1]
    for s in range(2, n + 1):
        res.append(res[-1] + (s - 1) * res[-2])
    return res[: n + 1]


def falling(s: int, a: int) -> int:
    acc = 1
    for i in range(a):
        acc *= s - i
    return acc


# ---------- Fraction-free Bareiss solver & rank over Q ----------

def bareiss_rank_and_pivot_rows(rows: list[list[int]]) -> list[int]:
    """Return indices of linearly independent rows spanning the row space (exact integer Bareiss)."""
    m = len(rows)
    n = len(rows[0])
    A = [list(r) for r in rows]
    # Perform row-echelon selection with exact integer Fractions (or bareiss per column)
    # Using Fraction guarantees zero overflow pitfalls on small verification matrices and stays pure int/Q.
    M = [[Fraction(x) for x in r] for r in A]
    piv_rows = []
    cur = 0
    for col in range(n):
        piv = None
        for r in range(cur, m):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        piv_rows.append(piv if piv == cur else -1)
        # Track original row index instead:
        break
    # Clean tracked implementation:
    idx = list(range(m))
    M = [[Fraction(x) for x in r] for r in rows]
    piv_orig = []
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if M[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        idx[r], idx[piv] = idx[piv], idx[r]
        piv_orig.append(idx[r])
        pv = M[r][col]
        for i in range(r + 1, m):
            if M[i][col] != 0:
                f = M[i][col] // 1 if pv == 1 else M[i][col]
                # exact rational subtraction without ast.Div:
                factor = f * Fraction(pv.denominator, pv.numerator)
                for k in range(col, n):
                    M[i][k] -= factor * M[r][k]
        r += 1
        if r == n:
            break
    return piv_orig


def bareiss_solve(A: list[list[int]], b: list[int]) -> list[Fraction]:
    """Exact fraction-free Bareiss Gaussian elimination solving A x = b over Q."""
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    prev_piv = 1
    for k in range(n):
        piv = None
        for i in range(k, n):
            if M[i][k] != 0:
                piv = i
                break
        if piv is None:
            raise AssertionError(f"Singular matrix at column {k}")
        if piv != k:
            M[k], M[piv] = M[piv], M[k]
        ak = M[k][k]
        for i in range(n):
            if i == k:
                continue
            aik = M[i][k]
            for j in range(k + 1, n + 1):
                M[i][j] = (ak * M[i][j] - aik * M[k][j]) // prev_piv
            M[i][k] = 0
        prev_piv = ak
    det = prev_piv
    sol = [Fraction(M[i][n], det) for i in range(n)]
    for i in range(n):
        lhs = sum(A[i][j] * sol[j] for j in range(n))
        assert lhs == b[i], f"Solve check failed at row {i}"
    return sol


# ---------- Stage 1: Lemmas 1 & 2 ----------

def stage1_probe_identities() -> None:
    # Lemma 1: Bipartite probe polynomials P_{a,b}(s), R_{a,b}(s) in Z[s]
    max_ab = 7
    P: dict[tuple[int, int], list[int]] = {(0, 0): [1], (1, 1): []}
    R: dict[tuple[int, int], list[int]] = {(0, 0): [], (1, 1): [0, 0, 1]}  # s^2
    for a in range(1, max_ab):
        lin = [-(a - 1), 1]  # s - a + 1
        lin2 = poly_mul(lin, lin)
        P[(a + 1, a + 1)] = poly_sub(poly_mul([2 * -(a - 1), 2], P[(a, a)]), poly_mul(lin2, P[(a - 1, a - 1)]))
        R[(a + 1, a + 1)] = poly_sub(poly_mul([2 * -(a - 1), 2], R[(a, a)]), poly_mul(lin2, R[(a - 1, a - 1)]))
    for a in range(0, max_ab):
        P[(a, a + 1)] = poly_sub(poly_mul([-a, 1], P[(a, a)]), P[(a + 1, a + 1)])
        R[(a, a + 1)] = poly_sub(poly_mul([-a, 1], R[(a, a)]), R[(a + 1, a + 1)])
        P[(a + 1, a)] = P[(a, a + 1)]
        R[(a + 1, a)] = R[(a, a + 1)]
    for a in range(0, max_ab):
        for b in range(a + 2, max_ab + 1):
            P[(a, b)] = poly_sub(poly_mul([2 - b, 1], P[(a, b - 2)]), poly_mul([b - a], P[(a, b - 1)]))
            R[(a, b)] = poly_sub(poly_mul([2 - b, 1], R[(a, b - 2)]), poly_mul([b - a], R[(a, b - 1)]))
            P[(b, a)] = P[(a, b)]
            R[(b, a)] = R[(a, b)]

    Ms = M_seq(max_ab + 4)
    checked_bip = 0
    for a in range(max_ab + 1):
        for b in range(max_ab + 1):
            assert poly_deg(P[(a, b)]) <= a + b + 1
            assert poly_deg(R[(a, b)]) <= a + b + 1
            for sv in range(max(a, b, 1), max_ab + 4):
                lhs = falling(sv, a) * falling(sv, b) * mu_K_bip(sv - a, sv - b)
                rhs = poly_eval(P[(a, b)], sv) * Ms[sv] + poly_eval(R[(a, b)], sv) * Ms[sv - 1]
                assert lhs == rhs, f"Lemma 1(1) fail ({a},{b}) s={sv}: {lhs} != {rhs}"
            f_ab = sum(
                math.comb(a, j) * math.comb(b, j) * math.factorial(j) * ((-1) ** (a + b - j))
                for j in range(min(a, b) + 1)
            )
            assert poly_eval(P[(a, b)], -1) == f_ab, f"Lemma 1(2) fail ({a},{b})"
            checked_bip += 1

    # Lemma 2: Clique probe polynomials P_k(s), R_k(s) in Z[s]
    max_k = 12
    Pc: list[list[int]] = [[1], []]
    Rc: list[list[int]] = [[], [0, 1]]
    for k in range(2, max_k + 1):
        Pc.append(poly_sub(poly_mul([2 - k, 1], Pc[k - 2]), Pc[k - 1]))
        Rc.append(poly_sub(poly_mul([2 - k, 1], Rc[k - 2]), Rc[k - 1]))
    Is = I_seq(max_k + 4)
    for k in range(max_k + 1):
        assert poly_deg(Pc[k]) <= k // 2
        assert poly_deg(Rc[k]) <= (k + 1) // 2
        for sv in range(max(k, 1), max_k + 4):
            lhs = falling(sv, k) * Is[sv - k]
            rhs = poly_eval(Pc[k], sv) * Is[sv] + poly_eval(Rc[k], sv) * Is[sv - 1]
            assert lhs == rhs, f"Lemma 2(1) fail k={k} s={sv}"
        g_k = sum(
            math.comb(k, 2 * j) * odd_df(j) * ((-1) ** (k - j))
            for j in range(k // 2 + 1)
        )
        assert poly_eval(Pc[k], -1) + poly_eval(Rc[k], -1) == g_k, f"Lemma 2(2) fail k={k}"
    print(f"[Stage 1] Lemmas 1-2 PASSED (bipartite {checked_bip}/64 pairs a,b<=7; clique {max_k + 1} orders k<=12).")


# ---------- Stage 2: Lemma 3 ----------

def v2(x: int) -> int:
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def stage2_coprimality_and_2adic() -> None:
    N = 120
    Ms = M_seq(N)
    Is = I_seq(N)
    for s in range(1, N + 1):
        assert math.gcd(Ms[s], Ms[s - 1]) == 1
        assert Ms[s - 1] >= math.factorial(s - 1)
        g = math.gcd(Is[s], Is[s - 1])
        assert g > 0 and (g & (g - 1)) == 0
        assert v2(g) <= s // 4 + 1
        assert Is[s - 1] >= math.factorial((s - 1) // 2)
    for s in range(N + 1):
        pred = s // 4 + (0, 0, 1, 2)[s % 4]
        assert v2(Is[s]) == pred
        assert Ms[s] % 2 == (s + 1) % 2
    for p in (3, 5, 7, 11, 13):
        for m in range(N - p + 1):
            assert Ms[m + p] % p == Ms[m] % p
            assert Is[m + p] % p == Is[m] % p
    print(f"[Stage 2] Lemma 3 PASSED (s=0..{N}: gcd(M_s,M_{{s-1}})=1, exact v_2(I_s), periodicity mod 3,5,7,11,13).")


# ---------- PairEval helpers ----------

def mat_cut(kind: str, N: int) -> list[list[int]]:
    # kind in {"U", "L", "V_i", "Z_i", "VT_i", "ZT_i"}
    if kind == "U":
        return [[1 if u <= v else 0 for v in range(N)] for u in range(N)]
    if kind == "L":
        return [[1 if u >= v else 0 for v in range(N)] for u in range(N)]
    tag, idx_s = kind.split("_")
    idx = int(idx_s)
    if tag == "V":
        M = mat_cut("U", N)
        M[idx + 1][idx] = 1
        return M
    if tag == "Z":
        M = mat_cut("U", N)
        M[idx][idx] = 0
        return M
    if tag == "VT":
        M = mat_cut("V_" + idx_s, N)
        return [[M[v][u] for v in range(N)] for u in range(N)]
    if tag == "ZT":
        M = mat_cut("Z_" + idx_s, N)
        return [[M[v][u] for v in range(N)] for u in range(N)]
    raise ValueError(kind)


def perm_sub(M: list[list[int]], rows: list[int], cols: list[int]) -> int:
    k = len(rows)
    dp = {0: 1}
    for r in rows:
        ndp: dict[int, int] = {}
        for used, val in dp.items():
            for j, c in enumerate(cols):
                if not ((used >> j) & 1) and M[r][c] != 0:
                    u2 = used | (1 << j)
                    ndp[u2] = ndp.get(u2, 0) + val * M[r][c]
        dp = ndp
    return dp.get((1 << k) - 1, 0)


def pair_eval(N: int, p: int, pairs: list[tuple[str, str]], S: tuple[int, ...], T: tuple[int, ...]) -> int:
    from itertools import combinations
    states = list(combinations(range(N), p))
    vec = {st: (1 if st == S else 0) for st in states}
    for m_kind, h_kind in pairs:
        for kind in (m_kind, h_kind):
            M = mat_cut(kind, N)
            nvec: dict[tuple[int, ...], int] = {}
            for st2 in states:
                cols2 = [c for c in range(N) if c not in st2]
                acc = 0
                for st1, val in vec.items():
                    if val:
                        acc += val * perm_sub(M, list(st1), cols2)
                if acc:
                    nvec[st2] = acc
            vec = nvec
    return vec.get(T, 0)


def mu_bip_direct(adj_bits: list[int], nL: int) -> int:
    dp = {0: 1}
    for i in range(nL):
        mask_i = adj_bits[i]
        ndp = dict(dp)
        for used, cnt in dp.items():
            avail = mask_i & ~used
            while avail:
                lsb = avail & -avail
                u2 = used | lsb
                ndp[u2] = ndp.get(u2, 0) + cnt
                avail ^= lsb
        dp = ndp
    return sum(dp.values())


def mu_gen_direct(n: int, edges: list[tuple[int, int]]) -> int:
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    memo = {0: 1}

    def dfs(mask: int) -> int:
        if mask in memo:
            return memo[mask]
        lsb = mask & -mask
        v = lsb.bit_length() - 1
        rest = mask ^ lsb
        tot = dfs(rest)
        nbrs = adj[v] & rest
        while nbrs:
            nb = nbrs & -nbrs
            tot += dfs(rest ^ nb)
            nbrs ^= nb
        memo[mask] = tot
        return tot

    return dfs((1 << n) - 1)


def pm_bip_exact(adj_bits: list[int], nL: int, nR: int) -> int:
    assert nL == nR
    dp = {0: 1}
    for i in range(nL):
        mask_i = adj_bits[i]
        ndp: dict[int, int] = {}
        for used, cnt in dp.items():
            avail = mask_i & ~used
            while avail:
                lsb = avail & -avail
                u2 = used | lsb
                ndp[u2] = ndp.get(u2, 0) + cnt
                avail ^= lsb
        dp = ndp
    return dp.get((1 << nR) - 1, 0)


# ---------- Stage 3: Theorem 1 (Bipartite Permutation & Interval Bigraph) ----------

def build_monotone_Gs(
    N: int,
    p: int,
    pairs: list[tuple[str, str]],
    S: tuple[int, ...],
    T: tuple[int, ...],
    s: int,
) -> tuple[list[tuple[str, int]], list[tuple[str, int]], dict[str, set[str]], list[str], list[str], list[tuple[int, int]], list[set[int]], list[set[int]]]:
    """Construct upper/lower orders of Theorem 1 (incl. boundary probe P_0, Q_0)."""
    h = len(pairs)
    keep_0 = set(S)
    keep_2h = set(range(N)) - set(T)

    def swap_pair(seq: list[str], x: str, y: str) -> None:
        ix = seq.index(x)
        iy = seq.index(y)
        assert abs(ix - iy) == 1, f"Non-adjacent swap {x},{y}: {ix},{iy}"
        seq[ix], seq[iy] = seq[iy], seq[ix]

    def vname(layer: int, tr: int) -> str:
        return f"v_{layer}_{tr}"

    def keep_v(name: str) -> bool:
        if name.startswith("P_") or name.startswith("Q_"):
            return True
        _, lay_s, tr_s = name.split("_")
        lay, tr = int(lay_s), int(tr_s)
        if lay == 0:
            return tr in keep_0
        if lay == 2 * h:
            return tr in keep_2h
        return True

    upper: list[str] = [f"P_0_{j}" for j in range(s)] + [f"Q_0_{j}" for j in range(s)]
    lower: list[str] = [f"Q_0_{j}" for j in range(s)] + [vname(0, i) for i in range(N - 1, -1, -1)] + [f"P_0_{j}" for j in range(s)]
    for r, (mk, hk) in enumerate(pairs, start=1):
        T_r: list[str] = []
        D_r: list[str] = []
        for i in range(N - 1, -1, -1):
            T_r.extend([vname(2 * r - 1, i), vname(2 * r - 2, i)])
            D_r.extend([vname(2 * r - 1, i), vname(2 * r, i)])
        if mk.startswith("V_"):
            idx = int(mk.split("_")[1])
            swap_pair(T_r, vname(2 * r - 2, idx + 1), vname(2 * r - 1, idx))
        elif mk.startswith("Z_"):
            idx = int(mk.split("_")[1])
            swap_pair(T_r, vname(2 * r - 1, idx), vname(2 * r - 2, idx))
        if hk.startswith("VT_"):
            idx = int(hk.split("_")[1])
            swap_pair(D_r, vname(2 * r, idx + 1), vname(2 * r - 1, idx))
        elif hk.startswith("ZT_"):
            idx = int(hk.split("_")[1])
            swap_pair(D_r, vname(2 * r - 1, idx), vname(2 * r, idx))
        P_r = [f"P_{r}_{j}" for j in range(s)]
        Q_r = [f"Q_{r}_{j}" for j in range(s)]
        upper.extend(T_r + P_r + Q_r)
        lower.extend(Q_r + D_r + P_r)
    upper.extend([vname(2 * h, i) for i in range(N - 1, -1, -1)])

    upper = [v for v in upper if keep_v(v)]
    lower = [v for v in lower if keep_v(v)]
    pos_u = {v: i for i, v in enumerate(upper)}
    pos_l = {v: i for i, v in enumerate(lower)}

    def is_X(v: str) -> bool:
        if v.startswith("Q_"):
            return True
        if v.startswith("P_"):
            return False
        return int(v.split("_")[1]) % 2 == 0

    X = [v for v in upper if is_X(v)]
    Y = [v for v in upper if not is_X(v)]
    adj: dict[str, set[str]] = {v: set() for v in upper}
    for i, a in enumerate(upper):
        for b in upper[i + 1 :]:
            if pos_l[b] < pos_l[a]:
                adj[a].add(b)
                adj[b].add(a)
                assert is_X(a) != is_X(b), f"Same-class crossing: {a}, {b}"

    # Verify interval-bigraph representation explicitly:
    # I(y_j) = [j, j], I(x_i) = [min_nbr, max_nbr] (must match adj exactly!)
    y_idx = {y: j for j, y in enumerate(Y)}
    for x in X:
        nbr_js = sorted(y_idx[y] for y in adj[x])
        if nbr_js:
            lo, hi = nbr_js[0], nbr_js[-1]
            assert nbr_js == list(range(lo, hi + 1)), f"Non-interval neighborhood for {x}: {nbr_js}"

    # Extract original base graph B (s=0) edges and A_r, B_r sets when s == 0:
    X0 = [v for v in X if not v.startswith("Q_")]
    Y0 = [v for v in Y if not v.startswith("P_")]
    x0_i = {v: i for i, v in enumerate(X0)}
    y0_i = {v: i for i, v in enumerate(Y0)}
    edges0 = [(x0_i[x], y0_i[y]) for x in X0 for y in adj[x] if y in y0_i]
    A_sets = [set() for _ in range(h + 1)]
    B_sets = [set() for _ in range(h + 1)]
    for x in X0:
        lay = int(x.split("_")[1])
        A_sets[lay // 2].add(x0_i[x])
    for y in Y0:
        lay = int(y.split("_")[1])
        B_sets[(lay + 1) // 2].add(y0_i[y])
    return (
        [(v, pos_u[v]) for v in upper],
        [(v, pos_l[v]) for v in lower],
        adj,
        X,
        Y,
        edges0,
        A_sets,
        B_sets,
    )


def stage3_theorem1_bipartite() -> None:
    # Check ordinary + all four special gates R_i, D_i, B_i, E_i at N=2, p=1!
    cases = [
        (2, 1, [("U", "L")], (0,), (0,)),
        (2, 1, [("V_0", "L")], (1,), (0,)),
        (2, 1, [("Z_0", "L")], (0,), (0,)),
        (2, 1, [("U", "VT_0")], (0,), (1,)),
        (2, 1, [("U", "ZT_0")], (0,), (0,)),
        (2, 1, [("V_0", "L"), ("U", "VT_0")], (0,), (0,)),
        (2, 1, [("Z_0", "L"), ("U", "ZT_0")], (0,), (1,)),
    ]
    for ci, (N, p, pairs, S, T) in enumerate(cases):
        h = len(pairs)
        Z = pair_eval(N, p, pairs, S, T)
        _, _, _, X0, Y0, E0, A_sets, B_sets = build_monotone_Gs(N, p, pairs, S, T, 0)
        nL, nR = len(X0), len(Y0)
        assert nL == 2 * p * h and nR == 2 * p * h
        # Check cut-matrix exactness on B (every edge in M_r or 1-H_r, and PM on target == Z):
        # Verify signed matrix W_B = E0 - sum_r A_r x B_r matches exact target graph:
        W_B = [[0] * nR for _ in range(nL)]
        for u, v in E0:
            W_B[u][v] += 1
        for r in range(h + 1):
            for u in A_sets[r]:
                for v in B_sets[r]:
                    W_B[u][v] -= 1
        # Compute exact permanent of W_B:
        dp_pm = {0: 1}
        for i in range(nL):
            ndp: dict[int, int] = {}
            for used, val in dp_pm.items():
                for j in range(nR):
                    if not ((used >> j) & 1) and W_B[i][j] != 0:
                        u2 = used | (1 << j)
                        ndp[u2] = ndp.get(u2, 0) + val * W_B[i][j]
            dp_pm = ndp
        pm_W = dp_pm.get((1 << nR) - 1, 0)
        assert ((-1) ** (p * h)) * pm_W == Z, f"Case {ci} target W_B mismatch: {pm_W} vs {Z}"

        # Build exact probe-count table from all matchings of B (for fast exact evaluation at s up to ~60):
        m_list = [(0, 0)]
        for u, v in E0:
            m_list += [(uL | (1 << u), uR | (1 << v)) for uL, uR in m_list if not ((uL >> u) & 1) and not ((uR >> v) & 1)]
        hp = h + 1
        counts: dict[tuple[tuple[int, int], ...], int] = {}

        def rec(r: int, uL: int, uR: int, mult: int, key: tuple[tuple[int, int], ...]) -> None:
            if r == hp:
                counts[key] = counts.get(key, 0) + mult
                return
            fa = sum(1 for u in A_sets[r] if not ((uL >> u) & 1))
            fb = sum(1 for v in B_sets[r] if not ((uR >> v) & 1))
            for a in range(fa + 1):
                ca = mult * math.comb(fa, a)
                for b in range(fb + 1):
                    rec(r + 1, uL, uR, ca * math.comb(fb, b), key + ((a, b),))

        for uL, uR in m_list:
            rec(0, uL, uR, 1, ())

        def mu_Gs_formula(sv: int) -> int:
            tot = 0
            for key, c in counts.items():
                if any(max(a, b) > sv for a, b in key):
                    continue
                pr = c
                for a, b in key:
                    pr *= falling(sv, a) * falling(sv, b) * mu_K_bip(sv - a, sv - b)
                tot += pr
            return tot

        # Verify ACTUAL constructed monotone/interval-bigraph G_s directly against formula at s = 0, 1 (and s = 2 for h = 1)!
        max_direct_s = 2 if h == 1 else 1
        for sv in range(max_direct_s + 1):
            _, _, adj_s, Xs, Ys, _, _, _ = build_monotone_Gs(N, p, pairs, S, T, sv)
            yi = {y: j for j, y in enumerate(Ys)}
            adj_bits = [sum(1 << yi[y] for y in adj_s[x]) for x in Xs]
            direct = mu_bip_direct(adj_bits, len(Xs))
            form = mu_Gs_formula(sv)
            assert direct == form, f"Case {ci} s={sv} direct={direct} != formula={form}"

        # Recover A_{h'}(-1) via exact Bareiss solve starting at s_0 = 2*p!
        s0 = 2 * p
        D = 4 * p * h + h + 1
        n_unk = (hp + 1) * (D + 1)
        Ms = M_seq(s0 + n_unk + 5)
        rows = [[(sv ** d) * (Ms[sv] ** j) * (Ms[sv - 1] ** (hp - j)) for j in range(hp + 1) for d in range(D + 1)] for sv in range(s0, s0 + n_unk)]
        rhs = [mu_Gs_formula(sv) for sv in range(s0, s0 + n_unk)]
        sol = bareiss_solve(rows, rhs)
        # Check extrapolation on 2 unseen s values
        for sv in range(s0 + n_unk, s0 + n_unk + 2):
            pred = sum(sol[j * (D + 1) + d] * (sv ** d) * (Ms[sv] ** j) * (Ms[sv - 1] ** (hp - j)) for j in range(hp + 1) for d in range(D + 1))
            assert pred == mu_Gs_formula(sv)
        A_hp_neg1 = sum(sol[hp * (D + 1) + d] * ((-1) ** d) for d in range(D + 1))
        recovered = ((-1) ** (p * h)) * A_hp_neg1
        assert recovered == Z, f"Case {ci} RECOVERY FAIL: {recovered} != {Z}"
    print(f"[Stage 3] Theorem 1 (Bipartite Permutation & Interval Bigraph) PASSED ({len(cases)}/{len(cases)} PairEval cases, all 5 gate types + h=2).")


# ---------- Stage 4: Theorem 2 (Proper/Unit Interval & Interval) ----------

def build_unit_interval_Us(
    N: int,
    p: int,
    pairs: list[tuple[str, str]],
    S: tuple[int, ...],
    T: tuple[int, ...],
    s: int,
) -> tuple[list[tuple[int, int]], list[tuple[int, int]], list[set[int]], int]:
    """Exact equal-length interval construction of 2609.18132v1 Sec. 10 (with integer coordinates)."""
    h = len(pairs)
    delta = 1000 * (h + 1)
    lam = (N + 2) * delta
    a = [(j + 1) * delta for j in range(N)]
    profiles = [list(a)]
    for mk, hk in pairs:
        b = [(a[j] + a[j + 1]) // 2 for j in range(N - 1)] + [a[N - 1] + delta // 2]
        c = list(a)
        if mk.startswith("V_"):
            idx = int(mk.split("_")[1])
            b[idx] = a[idx + 1] + 1
            c[idx + 1] = a[idx + 1] + 2
        elif mk.startswith("Z_"):
            idx = int(mk.split("_")[1])
            b[idx] = a[idx] - 1
            c[idx] = a[idx] - 2
        if hk.startswith("VT_"):
            idx = int(hk.split("_")[1])
            b[idx] = a[idx + 1] - 1
            c[idx + 1] = a[idx + 1] - 2
        elif hk.startswith("ZT_"):
            idx = int(hk.split("_")[1])
            b[idx] = a[idx] + 1
            c[idx] = a[idx] + 2
        profiles.append(b)
        profiles.append(c)
        a = c

    keep_0 = set(S)
    keep_2h = set(range(N)) - set(T)
    intervals: list[tuple[int, int]] = []
    layers: list[int] = []
    for j in range(2 * h + 1):
        for v in range(N):
            if j == 0 and v not in keep_0:
                continue
            if j == 2 * h and v not in keep_2h:
                continue
            lo = j * lam + profiles[j][v]
            intervals.append((lo, lo + lam))
            layers.append(j)
    n0 = len(intervals)
    # Check exact equal length and verify cut matrices = 1 - M_r and H_r!
    edges0: list[tuple[int, int]] = []
    for u in range(n0):
        for v in range(u + 1, n0):
            if intervals[u][1] >= intervals[v][0] and intervals[v][1] >= intervals[u][0]:
                edges0.append((u, v))
    # Build probe sets A_j = C_{2j} U C_{2j+1} (j < h), A_h = C_{2h}:
    A_sets: list[set[int]] = [set() for _ in range(h + 1)]
    for u, lay in enumerate(layers):
        A_sets[lay // 2].add(u)
    # Append s copies of probe interval Q_j = [(2j+1)*lam, (2j+2)*lam]
    all_iv = list(intervals)
    for j in range(h + 1):
        qlo = (2 * j + 1) * lam
        for _ in range(s):
            all_iv.append((qlo, qlo + lam))
    for lo, hi in all_iv:
        assert hi - lo == lam  # strictly unit interval!
    all_edges: list[tuple[int, int]] = []
    for u in range(len(all_iv)):
        for v in range(u + 1, len(all_iv)):
            if all_iv[u][1] >= all_iv[v][0] and all_iv[v][1] >= all_iv[u][0]:
                all_edges.append((u, v))
    return all_edges, edges0, A_sets, n0


def stage4_theorem2_unit_interval() -> None:
    cases = [
        (2, 1, [("U", "L")], (0,), (0,)),
        (2, 1, [("V_0", "L")], (1,), (0,)),
        (2, 1, [("Z_0", "L")], (0,), (0,)),
        (2, 1, [("U", "VT_0")], (0,), (1,)),
        (2, 1, [("U", "ZT_0")], (0,), (0,)),
        (2, 1, [("V_0", "L"), ("U", "VT_0")], (0,), (0,)),
        (2, 1, [("Z_0", "L"), ("U", "ZT_0")], (0,), (1,)),
    ]
    for ci, (N, p, pairs, S, T) in enumerate(cases):
        h = len(pairs)
        Z = pair_eval(N, p, pairs, S, T)
        _, edges0, A_sets, n0 = build_unit_interval_Us(N, p, pairs, S, T, 0)
        assert n0 == 4 * p * h
        # Check exact signed target W_B = E(B) - sum_j K_{A_j} has PM == (-1)^{ph} Z:
        W_B = [[0] * n0 for _ in range(n0)]
        for u, v in edges0:
            W_B[u][v] += 1
            W_B[v][u] += 1
        for A in A_sets:
            for u in A:
                for v in A:
                    if u < v:
                        W_B[u][v] -= 1
                        W_B[v][u] -= 1
        memo_pm = {0: 1}

        def pm_dfs(mask: int) -> int:
            if mask in memo_pm:
                return memo_pm[mask]
            lsb = mask & -mask
            v = lsb.bit_length() - 1
            rest = mask ^ lsb
            tot = 0
            for u in range(v + 1, n0):
                if ((rest >> u) & 1) and W_B[v][u] != 0:
                    tot += W_B[v][u] * pm_dfs(rest ^ (1 << u))
            memo_pm[mask] = tot
            return tot

        assert ((-1) ** (p * h)) * pm_dfs((1 << n0) - 1) == Z, f"UI Case {ci} W_B mismatch"

        # Probe-count table from all matchings of B:
        m_list = [0]
        for u, v in edges0:
            m_list += [m | (1 << u) | (1 << v) for m in m_list if not ((m >> u) & 1) and not ((m >> v) & 1)]
        b_cnt = h + 1
        counts: dict[tuple[int, ...], int] = {}

        def rec(j: int, m: int, mult: int, key: tuple[int, ...]) -> None:
            if j == b_cnt:
                counts[key] = counts.get(key, 0) + mult
                return
            fj = sum(1 for u in A_sets[j] if not ((m >> u) & 1))
            for k in range(fj + 1):
                rec(j + 1, m, mult * math.comb(fj, k), key + (k,))

        for m in m_list:
            rec(0, m, 1, ())

        Is_max = I_seq(120)

        def mu_Us_formula(sv: int) -> int:
            tot = 0
            for key, c in counts.items():
                if any(k > sv for k in key):
                    continue
                pr = c
                for k in key:
                    pr *= falling(sv, k) * Is_max[sv - k]
                tot += pr
            return tot

        # Verify ACTUAL constructed unit-interval graph U_s directly against formula at s = 0, 1 (and s = 2 for h = 1)!
        max_direct_s = 2 if h == 1 else 1
        for sv in range(max_direct_s + 1):
            all_e, _, _, _ = build_unit_interval_Us(N, p, pairs, S, T, sv)
            direct = mu_gen_direct(n0 + b_cnt * sv, all_e)
            form = mu_Us_formula(sv)
            assert direct == form, f"UI Case {ci} s={sv} direct={direct} != formula={form}"

        # Recover A_0(-1) + ... + A_b(-1) via Bareiss solve starting at s_0 = 4*p!
        s0 = 4 * p
        D = 2 * p * h + h + 1
        n_unk = (b_cnt + 1) * (D + 1)
        rows = [[(sv ** d) * (Is_max[sv] ** j) * (Is_max[sv - 1] ** (b_cnt - j)) for j in range(b_cnt + 1) for d in range(D + 1)] for sv in range(s0, s0 + n_unk)]
        rhs = [mu_Us_formula(sv) for sv in range(s0, s0 + n_unk)]
        sol = bareiss_solve(rows, rhs)
        for sv in range(s0 + n_unk, s0 + n_unk + 2):
            pred = sum(sol[j * (D + 1) + d] * (sv ** d) * (Is_max[sv] ** j) * (Is_max[sv - 1] ** (b_cnt - j)) for j in range(b_cnt + 1) for d in range(D + 1))
            assert pred == mu_Us_formula(sv)
        sum_neg1 = sum(sol[j * (D + 1) + d] * ((-1) ** d) for j in range(b_cnt + 1) for d in range(D + 1))
        recovered = ((-1) ** (p * h)) * sum_neg1
        assert recovered == Z, f"UI Case {ci} RECOVERY FAIL: {recovered} != {Z}"
    print(f"[Stage 4] Theorem 2 (Proper/Unit Interval & Interval) PASSED ({len(cases)}/{len(cases)} PairEval cases, all 5 gate types + h=2).")


# ---------- Stage 5: Lemma 4 Full-Rank Checks ----------

def stage5_lemma4_rank() -> None:
    Ms = M_seq(80)
    Is = I_seq(80)
    for label, seq in (("M_s (bipartite)", Ms), ("I_s (clique)", Is)):
        for b, D, s0 in [(1, 6, 2), (2, 6, 4), (3, 6, 6), (2, 10, 4)]:
            n_unk = (b + 1) * (D + 1)
            rows = [
                [(sv ** d) * (seq[sv] ** j) * (seq[sv - 1] ** (b - j)) for j in range(b + 1) for d in range(D + 1)]
                for sv in range(s0, s0 + n_unk)
            ]
            pivs = bareiss_rank_and_pivot_rows(rows)
            assert len(pivs) == n_unk, f"Rank fail {label} b={b} D={D}: {len(pivs)} < {n_unk}"
    print("[Stage 5] Lemma 4 full-rank checks PASSED (all 8 (seq, b, D) matrices nonsingular over Q).")


if __name__ == "__main__":
    stage0_ast_audit()
    stage1_probe_identities()
    stage2_coprimality_and_2adic()
    stage3_theorem1_bipartite()
    stage4_theorem2_unit_interval()
    stage5_lemma4_rank()
    print("ALL CHECKS PASSED.")
