"""Independent Gate 1 exact-arithmetic verifier for targets/cavalar-2611.23109-derand-sunflowers/.

Zero floating-point arithmetic: pure int and Fraction only, enforced via
built-in AST self-check (zero float literals, zero float() calls, zero '/').
Written directly from the primary source (arXiv:2611.23109v1) and PROOF.md
without reading verify.py or author scratch notes.
"""

from __future__ import annotations

import ast
import itertools
import math
import os
import re
from fractions import Fraction


REPO_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
SRC_DIR = os.path.join(REPO_ROOT, "tools", ".arxiv_cache", "eprint", "2611.23109")
ABS_HTML = os.path.join(REPO_ROOT, "tools", ".arxiv_cache", "abs", "2611.23109.html")
TARGET_DIR = os.path.join(REPO_ROOT, "targets", "cavalar-2611.23109-derand-sunflowers")


def assert_zero_float_and_zero_div(script_path: str) -> None:
    source = open(script_path, encoding="utf-8").read()
    tree = ast.parse(source, filename=script_path)
    floats = []
    float_calls = []
    divs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
    assert not floats, f"Float literals forbidden: {floats}"
    assert not float_calls, f"float() calls forbidden: {float_calls}"
    assert not divs, f"'/' operators forbidden: {divs}"


def frac_inv(x: Fraction) -> Fraction:
    assert x != 0
    return Fraction(x.denominator, x.numerator)


# ---------------------------------------------------------------------------
# Exact Fraction Sparse Polynomial Algebra & Exact LDL^T / Simplex Helpers
# ---------------------------------------------------------------------------
Poly = dict[tuple[int, ...], Fraction]


def poly_clean(p: Poly) -> Poly:
    return {k: v for k, v in p.items() if v != 0}


def poly_add(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, Fraction(0)) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def poly_sub(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, Fraction(0)) - v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def poly_scale(a: Poly, c: Fraction) -> Poly:
    if c == 0:
        return {}
    return {k: v * c for k, v in a.items()}


def poly_mul(a: Poly, b: Poly) -> Poly:
    if not a or not b:
        return {}
    out: Poly = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            nv = out.get(m, Fraction(0)) + c1 * c2
            if nv == 0:
                out.pop(m, None)
            else:
                out[m] = nv
    return out


def poly_pow(a: Poly, k: int) -> Poly:
    assert k >= 0
    if not a:
        return {}
    nvars = len(next(iter(a)))
    res: Poly = {(0,) * nvars: Fraction(1)}
    base = dict(a)
    exp = k
    while exp > 0:
        if exp & 1:
            res = poly_mul(res, base)
        exp >>= 1
        if exp > 0:
            base = poly_mul(base, base)
    return res


def poly_var(idx: int, nvars: int) -> Poly:
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): Fraction(1)}


def poly_const(c: Fraction, nvars: int) -> Poly:
    if c == 0:
        return {}
    return {(0,) * nvars: c}


def is_psd_exact(mat: list[list[Fraction]]) -> bool:
    """Exact LDL^T PSD check for real symmetric Fraction matrices (tol=0)."""
    n = len(mat)
    for i in range(n):
        for j in range(i + 1, n):
            assert mat[i][j] == mat[j][i], "Matrix must be symmetric"
    L = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    D = [Fraction(0) for _ in range(n)]
    for j in range(n):
        s = mat[j][j] - sum(L[j][k] * L[j][k] * D[k] for k in range(j))
        if s < 0:
            return False
        D[j] = s
        L[j][j] = Fraction(1)
        for i in range(j + 1, n):
            rhs = mat[i][j] - sum(L[i][k] * L[j][k] * D[k] for k in range(j))
            if s == 0:
                if rhs != 0:
                    return False
                L[i][j] = Fraction(0)
            else:
                L[i][j] = rhs * frac_inv(s)
    return True


def _simplex_pivot(T: list[list[Fraction]], basis: list[int], r: int, c: int) -> None:
    inv = frac_inv(T[r][c])
    ncols = len(T[0])
    T[r] = [T[r][j] * inv for j in range(ncols)]
    for i, row in enumerate(T):
        if i != r and row[c] != 0:
            fac = row[c]
            row[:] = [row[j] - fac * T[r][j] for j in range(ncols)]
    basis[r] = c


def _simplex_solve_dict(T: list[list[Fraction]], basis: list[int]) -> str:
    m = len(basis)
    ncols = len(T[0]) - 1
    while True:
        enter = None
        for j in range(ncols):
            if T[m][j] < 0:
                enter = j
                break
        if enter is None:
            return "OPTIMAL"
        leave = None
        best_ratio = None
        for i in range(m):
            ai = T[i][enter]
            if ai > 0:
                ratio = T[i][ncols] * frac_inv(ai)
                if leave is None or ratio < best_ratio or (ratio == best_ratio and basis[i] < basis[leave]):
                    leave = i
                    best_ratio = ratio
        if leave is None:
            return "UNBOUNDED"
        _simplex_pivot(T, basis, leave, enter)


def simplex_max_standard(
    c: list[Fraction],
    A_eq: list[list[Fraction]],
    b_eq: list[Fraction],
) -> tuple[str, Fraction, list[Fraction]]:
    """Exact Fraction Phase-I/II Bland's-rule Simplex: max c^T x s.t. A_eq x = b_eq, x >= 0."""
    n = len(c)
    m = len(A_eq)
    if m == 0:
        for cj in c:
            if cj > 0:
                return "UNBOUNDED", Fraction(0), []
        return "OPTIMAL", Fraction(0), [Fraction(0)] * n

    # Phase I: artificial vars n .. n+m-1, minimize sum(a_i) == maximize -sum(a_i)
    T1 = [[Fraction(0)] * (n + m + 1) for _ in range(m + 1)]
    basis: list[int] = []
    for i in range(m):
        sign = Fraction(1) if b_eq[i] >= 0 else Fraction(-1)
        for j in range(n):
            T1[i][j] = sign * A_eq[i][j]
        T1[i][n + i] = Fraction(1)
        T1[i][n + m] = sign * b_eq[i]
        basis.append(n + i)
    # Initial z1 = -sum a_i, z1 + sum_i a_i = 0 -> subtract all rows i from row m to eliminate basis
    for i in range(m):
        for j in range(n):
            T1[m][j] -= T1[i][j]
        T1[m][n + m] -= T1[i][n + m]

    st1 = _simplex_solve_dict(T1, basis)
    assert st1 == "OPTIMAL"
    if T1[m][n + m] < 0:
        return "INFEASIBLE", Fraction(0), []

    # Eliminate artificial variables from basis (or drop redundant 0-rows)
    active_rows = list(range(m))
    for i in range(m):
        if basis[i] >= n:
            assert T1[i][n + m] == 0
            piv_col = None
            for j in range(n):
                if T1[i][j] != 0:
                    piv_col = j
                    break
            if piv_col is not None:
                _simplex_pivot(T1, basis, i, piv_col)
            else:
                active_rows.remove(i)

    # Phase II tableau over columns 0..n-1
    m2 = len(active_rows)
    T2 = [[Fraction(0)] * (n + 1) for _ in range(m2 + 1)]
    basis2: list[int] = []
    for new_r, old_r in enumerate(active_rows):
        for j in range(n):
            T2[new_r][j] = T1[old_r][j]
        T2[new_r][n] = T1[old_r][n + m]
        basis2.append(basis[old_r])
    for j in range(n):
        T2[m2][j] = -c[j]
    for i in range(m2):
        bi = basis2[i]
        fac = T2[m2][bi]
        if fac != 0:
            for j in range(n + 1):
                T2[m2][j] -= fac * T2[i][j]

    st2 = _simplex_solve_dict(T2, basis2)
    if st2 == "UNBOUNDED":
        return "UNBOUNDED", Fraction(0), []
    sol = [Fraction(0)] * n
    for i, bi in enumerate(basis2):
        sol[bi] = T2[i][n]
    return "OPTIMAL", T2[m2][n], sol


def simplex_max_ineq_nonneg(
    c: list[Fraction],
    A: list[list[Fraction]],
    b: list[Fraction],
) -> tuple[str, Fraction, list[Fraction]]:
    """Exact max c^T x s.t. A x <= b, x >= 0 via slack variables."""
    m = len(A)
    n = len(c)
    c_aug = c + [Fraction(0)] * m
    A_eq = []
    for i in range(m):
        slack = [Fraction(0)] * m
        slack[i] = Fraction(1)
        A_eq.append(list(A[i]) + slack)
    st, val, sol_aug = simplex_max_standard(c_aug, A_eq, b)
    if st != "OPTIMAL":
        return st, val, []
    return st, val, sol_aug[:n]


# ---------------------------------------------------------------------------
# Suite 0: Primary Source Metadata, Verbatim Quotes, and Labels
# ---------------------------------------------------------------------------
def verify_suite0_source() -> None:
    target_md = open(os.path.join(TARGET_DIR, "TARGET.md"), encoding="utf-8").read()
    proof_md = open(os.path.join(TARGET_DIR, "PROOF.md"), encoding="utf-8").read()
    writeup_path = os.path.join(SRC_DIR, "writeup.tex")

    assert "Question 1 remains open and is not claimed" in proof_md
    assert "Section 1.3" in target_md and "Section 1.4" not in target_md
    assert "Section 1.3" in proof_md and "Section 1.4" not in proof_md

    if not (os.path.exists(writeup_path) and os.path.exists(ABS_HTML)):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return

    writeup = open(writeup_path, encoding="utf-8").read()
    abs_html = open(ABS_HTML, encoding="utf-8").read()

    assert "Derandomized Sunflowers and Radical Lower Bounds" in writeup
    assert "Bruno Cavalar" in writeup
    assert "Srikanth Srinivasan" in writeup
    assert "Amir Yehudayoff" in writeup
    assert "Submitted on 17 Nov 2026" in abs_html
    assert "cs.CC" in abs_html and "math.CO" in abs_html

    # Exact verbatim checks of Question 1 and Question 3 in writeup.tex
    q1_norm = " ".join(
        r"\begin{question} Is it possible to show better bounds on the size of width-$w$ monotone DNFs without $(\cald,\delta)$-sunflowers, where $\cald$ is $t$-wise independent with marginal probability $q$? \end{question} Inspired by the optimal robust sunflower bounds~\cite{ALWZ21,Rao2020,BellChueluechaWarnke2021}, we conjecture that the right bound for width-$w$ DNFs is $O(\frac{1}{q} \cdot \log(w/\delta))^w$, for some $t = \widetilde{O}(w + \log(1/\delta))$.".split()
    )
    q3_norm = " ".join(
        r"\begin{question} Can we improve our lower bounds for the radical of monotone arithmetic circuits? In particular, is there a technique for proving such bounds that does not rely on monotone Boolean lower bounds? \end{question}".split()
    )
    writeup_norm = " ".join(writeup.split())
    assert q1_norm in writeup_norm
    assert q3_norm in writeup_norm

    blocks = re.findall(r">\s+(.*?)(?=\n\n|\Z)", target_md, flags=re.S)
    assert len(blocks) >= 2
    t_q1 = " ".join(re.sub(r"^>\s?", "", blocks[0], flags=re.M).split())
    t_q3 = " ".join(re.sub(r"^>\s?", "", blocks[1], flags=re.M).split())
    assert t_q1 == q1_norm
    assert t_q3 == q3_norm

    for lbl in (
        r"\label{thm:sf-intro}",
        r"\label{thm:radical-sep-intro}",
        r"\label{cor:radical-ac0-intro}",
        r"\label{obs:radicaltomonotone}",
        r"\label{thm:robust-sunflower-pseudo}",
        r"\label{cor:robust-sf-main}",
    ):
        assert lbl in writeup, f"Missing label {lbl}"

    # Verify compiled Section 1.3 numbering for Conclusions and Open Problems
    sec1_body = writeup.split(r"\section{Introduction}")[1].split(r"\section{Robust Sunflower Bounds")[0]
    sec1_subs = re.findall(r"\\subsection\{([^}]+)\}", sec1_body)
    assert sec1_subs[:4] == [
        "Background and Results",
        "Challenges and Proof Ideas",
        "Conclusions and Open Problems",
        "Organization of the Paper",
    ]
    assert sec1_subs[2] == "Conclusions and Open Problems"  # Section 1.3

    print("Suite 0 PASS: primary source metadata, verbatim quotes, compiled labels, Section 1.3, and honest scope verified.")


# ---------------------------------------------------------------------------
# Suite 1: P_G, Q_{d, G}, Lemma 1 Sigma-Pi-Sigma Identity, Theorem 2 Substitution
# ---------------------------------------------------------------------------
def induced_edges(edges: list[tuple[int, int]], a: tuple[int, ...]) -> int:
    return sum(1 for u, v in edges if a[u] == 1 and a[v] == 1)


def direct_PG(n: int, edges: list[tuple[int, int]]) -> Poly:
    nvars = 2 * n
    out: Poly = {}
    for a in itertools.product((0, 1), repeat=n):
        coeff = (induced_edges(edges, a) - 1) ** 2
        if coeff != 0:
            exp = [0] * nvars
            for i in range(n):
                exp[2 * i + a[i]] = 1
            out[tuple(exp)] = Fraction(coeff)
    return out


def lemma1_PG(n: int, edges: list[tuple[int, int]]) -> Poly:
    nvars = 2 * n

    def QW(W: set[int]) -> Poly:
        prod: Poly = {(0,) * nvars: Fraction(1)}
        for i in range(n):
            if i in W:
                factor = poly_var(2 * i + 1, nvars)
            else:
                factor = poly_add(poly_var(2 * i, nvars), poly_var(2 * i + 1, nvars))
            prod = poly_mul(prod, factor)
        return prod

    Q0 = QW(set())
    Q1: Poly = {}
    for u, v in edges:
        Q1 = poly_add(Q1, QW({u, v}))
    Q2: Poly = {}
    for u1, v1 in edges:
        for u2, v2 in edges:
            Q2 = poly_add(Q2, QW({u1, v1, u2, v2}))
    return poly_sub(poly_add(Q2, Q0), poly_scale(Q1, Fraction(2)))


def verify_suite1_poly_and_sigma_pi_sigma() -> None:
    test_graphs = [
        (4, []),
        (4, [(0, 1)]),
        (4, [(0, 1), (2, 3)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        (5, [(0, 1), (1, 2), (2, 0), (3, 4)]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 3)]),
    ]
    for n, edges in test_graphs:
        pg = direct_PG(n, edges)
        pg_sps = lemma1_PG(n, edges)
        assert pg == pg_sps, f"Lemma 1(1) mismatch on n={n}"
        assert all(c > 0 for c in pg.values())
        assert len(pg) == sum(1 for a in itertools.product((0, 1), repeat=n) if induced_edges(edges, a) != 1)

    # Lemma 1(2) and Theorem 2 monomial substitution y_{i, b} <- prod_j x_{(i-1)n'+j, b_j}
    n = 6
    edges6 = [(0, 1), (1, 2), (2, 4), (3, 5), (0, 5)]
    pg6 = direct_PG(n, edges6)
    for d, np_val in ((2, 3), (3, 2)):
        assert d * np_val == n
        blk = 1 << np_val
        mvars = d * blk

        # Direct Eq. (3)
        q_direct: Poly = {}
        for a in itertools.product((0, 1), repeat=n):
            coeff = (induced_edges(edges6, a) - 1) ** 2
            if coeff != 0:
                exp = [0] * mvars
                for i in range(d):
                    b_idx = 0
                    for j in range(np_val):
                        b_idx = (b_idx << 1) | a[i * np_val + j]
                    exp[i * blk + b_idx] = 1
                q_direct[tuple(exp)] = Fraction(coeff)

        # Lemma 1(2) Sigma-Pi-Sigma formula
        def QW_d(W: set[int]) -> Poly:
            prod: Poly = {(0,) * mvars: Fraction(1)}
            for i in range(d):
                factor: Poly = {}
                for b_tup in itertools.product((0, 1), repeat=np_val):
                    ok = True
                    for j in range(np_val):
                        if (i * np_val + j) in W and b_tup[j] != 1:
                            ok = False
                            break
                    if ok:
                        b_idx = 0
                        for bit in b_tup:
                            b_idx = (b_idx << 1) | bit
                        factor = poly_add(factor, poly_var(i * blk + b_idx, mvars))
                prod = poly_mul(prod, factor)
            return prod

        Q0 = QW_d(set())
        Q1: Poly = {}
        for u, v in edges6:
            Q1 = poly_add(Q1, QW_d({u, v}))
        Q2: Poly = {}
        for u1, v1 in edges6:
            for u2, v2 in edges6:
                Q2 = poly_add(Q2, QW_d({u1, v1, u2, v2}))
        q_sps = poly_sub(poly_add(Q2, Q0), poly_scale(Q1, Fraction(2)))
        assert q_direct == q_sps

        # Monomial substitution y_{i, b} -> prod_j x_{(i-1)n'+j, b_j}
        sub_polys: list[Poly] = []
        for i in range(d):
            for b_tup in itertools.product((0, 1), repeat=np_val):
                exp = [0] * (2 * n)
                for j in range(np_val):
                    w = i * np_val + j
                    exp[2 * w + b_tup[j]] = 1
                sub_polys.append({tuple(exp): Fraction(1)})

        pg_from_sub: Poly = {}
        for mono, coeff in q_direct.items():
            term: Poly = {(0,) * (2 * n): coeff}
            for var_idx, power in enumerate(mono):
                if power:
                    assert power == 1
                    term = poly_mul(term, sub_polys[var_idx])
            pg_from_sub = poly_add(pg_from_sub, term)
        assert pg_from_sub == pg6

    # Verify preprocessing gate count formula sum_{ell=2}^{n'} 2^ell = 2^{n'+1} - 4 < 2 * 2^{n'}
    for np_val in range(2, 16):
        pref_gates = sum(1 << ell for ell in range(2, np_val + 1))
        assert pref_gates == (1 << (np_val + 1)) - 4
        assert pref_gates < 2 * (1 << np_val)

    print("Suite 1 PASS: P_G, Q_{d,G}, Lemma 1 Sigma-Pi-Sigma identity, and Thm 2 substitution verified.")


# ---------------------------------------------------------------------------
# Suite 2: Lemmas 2, 3, 4 (Pruning, Block-Support, UDISJ^{\neq 1}) & Lemma 5
# ---------------------------------------------------------------------------
def is_induced_matching(edges: list[tuple[int, int]], matching: list[tuple[int, int]]) -> bool:
    verts = set()
    m_set = {tuple(sorted(e)) for e in matching}
    for u, v in matching:
        if u in verts or v in verts:
            return False
        verts.add(u)
        verts.add(v)
    for u, v in edges:
        if u in verts and v in verts:
            if tuple(sorted((u, v))) not in m_set:
                return False
    return True


def verify_suite2_decomposition_and_kw() -> None:
    # Build concrete pruned + unpruned monotone circuits with squaring, fanout, dead branches, 0-gates
    n = 4
    nvars = 2 * n
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]  # C_4: disjoint induced matching M = {(0,1), (2,3)}?!
    # Wait: in C_4, {(0,1), (2,3)} has cross edges (1,2),(3,0), so max induced matching in C_4 is size 1;
    # use P_4 + disjoint edge on n=5: n=5, edges=[(0,1),(1,2),(2,3),(3,4)] -> {(0,1), (3,4)} IS an induced matching of size 2!
    # Also test n=4 on disjoint union {(0,1), (2,3)} where {(0,1), (2,3)} is induced matching of size 2!
    for n_cur, e_cur, matching in (
        (4, [(0, 1), (2, 3)], [(0, 1), (2, 3)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [(0, 1), (3, 4)]),
    ):
        assert is_induced_matching(e_cur, matching)
        nvars = 2 * n_cur
        # Construct explicit monotone circuit for P_G explicitly as sum over valid a of prod x_{i,a_i},
        # then square / cube it (with extra 0-gates and dead gates so Lemma 2 pruning is nontrivial!)
        nodes: list[tuple[str, object]] = []  # ("var", idx), ("const", Fraction), ("+", i, j), ("*", i, j)
        for idx in range(nvars):
            nodes.append(("var", idx))
        zero_id = len(nodes)
        nodes.append(("const", Fraction(0)))
        dead_id = len(nodes)
        nodes.append(("var", 0))  # unreachable dead copy

        pg_terms = []
        for a in itertools.product((0, 1), repeat=n_cur):
            c_val = (induced_edges(e_cur, a) - 1) ** 2
            if c_val == 0:
                continue
            cur = 2 * 0 + a[0]
            for i in range(1, n_cur):
                nxt = len(nodes)
                nodes.append(("*", cur, 2 * i + a[i]))
                cur = nxt
            c_node = len(nodes)
            nodes.append(("const", Fraction(c_val)))
            scaled = len(nodes)
            nodes.append(("*", cur, c_node))
            # Add a zero gate into the first term to exercise zero-elimination
            if not pg_terms:
                with_z = len(nodes)
                nodes.append(("+", scaled, zero_id))
                pg_terms.append(with_z)
            else:
                pg_terms.append(scaled)

        # Balanced binary sum tree for P_G
        acc = pg_terms[0]
        for tid in pg_terms[1:]:
            nid = len(nodes)
            nodes.append(("+", acc, tid))
            acc = nid
        pg_root = acc
        # Dead gate using zero
        _ = len(nodes)
        nodes.append(("*", dead_id, zero_id))

        for k in (2, 3):
            cur_nodes = list(nodes)
            if k == 2:
                out_id = len(cur_nodes)
                cur_nodes.append(("*", pg_root, pg_root))  # explicit squaring gate!
            else:
                sq_id = len(cur_nodes)
                cur_nodes.append(("*", pg_root, pg_root))
                out_id = len(cur_nodes)
                cur_nodes.append(("*", sq_id, pg_root))

            # Evaluate polynomials on raw circuit
            raw_polys: list[Poly] = [{} for _ in cur_nodes]
            for gid, spec in enumerate(cur_nodes):
                if spec[0] == "var":
                    raw_polys[gid] = poly_var(spec[1], nvars)  # type: ignore[arg-type]
                elif spec[0] == "const":
                    raw_polys[gid] = poly_const(spec[1], nvars)  # type: ignore[arg-type]
                elif spec[0] == "+":
                    raw_polys[gid] = poly_add(raw_polys[spec[1]], raw_polys[spec[2]])  # type: ignore[index]
                elif spec[0] == "*":
                    raw_polys[gid] = poly_mul(raw_polys[spec[1]], raw_polys[spec[2]])  # type: ignore[index]
            pg_ref = direct_PG(n_cur, e_cur)
            assert raw_polys[out_id] == poly_pow(pg_ref, k)

            # Lemma 2 pruning: eliminate zero gates, simplify + and *, remove unreachable from out_id
            # Simplify iteratively over topological DAG
            remap: dict[int, int] = {}
            pruned_specs: list[tuple[str, object]] = []
            pruned_polys: list[Poly] = []

            def add_pruned(spec: tuple[str, object], poly: Poly) -> int:
                idx_new = len(pruned_specs)
                pruned_specs.append(spec)
                pruned_polys.append(poly)
                return idx_new

            for gid, spec in enumerate(cur_nodes):
                if not raw_polys[gid]:
                    remap[gid] = -1  # zero
                    continue
                if spec[0] in ("var", "const"):
                    remap[gid] = add_pruned(spec, raw_polys[gid])
                elif spec[0] == "+":
                    c1, c2 = remap[spec[1]], remap[spec[2]]  # type: ignore[index]
                    if c1 == -1:
                        remap[gid] = c2
                    elif c2 == -1:
                        remap[gid] = c1
                    else:
                        remap[gid] = add_pruned(("+", c1, c2), raw_polys[gid])
                elif spec[0] == "*":
                    c1, c2 = remap[spec[1]], remap[spec[2]]  # type: ignore[index]
                    assert c1 != -1 and c2 != -1
                    remap[gid] = add_pruned(("*", c1, c2), raw_polys[gid])

            p_out = remap[out_id]
            # Reachability back from p_out
            reach = {p_out}
            for gid in range(p_out, -1, -1):
                if gid in reach and pruned_specs[gid][0] in ("+", "*"):
                    reach.add(pruned_specs[gid][1])  # type: ignore[arg-type]
                    reach.add(pruned_specs[gid][2])  # type: ignore[arg-type]
            keep_list = sorted(reach)
            assert len(keep_list) <= len(cur_nodes)
            re_id = {old: new for new, old in enumerate(keep_list)}
            C_prime = []
            Q_prime = []
            for old in keep_list:
                sp = pruned_specs[old]
                if sp[0] in ("+", "*"):
                    C_prime.append((sp[0], re_id[sp[1]], re_id[sp[2]]))  # type: ignore[index]
                else:
                    C_prime.append(sp)
                Q_prime.append(pruned_polys[old])
            c_out = re_id[p_out]

            # Check Lemma 2(2)-(3): exact block multi-homogeneity and multi-degree propagation
            d_vecs: list[tuple[int, ...]] = []
            A_sets: list[set[int]] = []
            for gid, spec in enumerate(C_prime):
                Q = Q_prime[gid]
                assert len(Q) > 0
                degs_list = [
                    tuple(m[2 * i] + m[2 * i + 1] for i in range(n_cur))
                    for m in Q
                ]
                d0 = degs_list[0]
                assert all(d_m == d0 for d_m in degs_list)
                assert all(0 <= di <= k for di in d0)
                if spec[0] == "+":
                    assert d0 == d_vecs[spec[1]] == d_vecs[spec[2]]  # type: ignore[index]
                elif spec[0] == "*":
                    d_sum = tuple(x + y for x, y in zip(d_vecs[spec[1]], d_vecs[spec[2]]))  # type: ignore[index]
                    assert d0 == d_sum
                d_vecs.append(d0)
                A_sets.append({i for i, di in enumerate(d0) if di > 0})

            # Lemma 3 Balanced Block-Support Decomposition
            # B = {v : n/3 <= |A(v)| <= 2n/3}, L = {w : |A(w)| > 2n/3}
            B_gates = [v for v in range(len(C_prime)) if n_cur <= 3 * len(A_sets[v]) <= 2 * n_cur]
            L_gates = [w for w in range(len(C_prime)) if 3 * len(A_sets[w]) > 2 * n_cur]
            B_set = set(B_gates)
            assert c_out in L_gates
            R_map: dict[int, dict[int, Poly]] = {}
            for w in L_gates:
                sp = C_prime[w]
                if sp[0] == "+":
                    u1, u2 = sp[1], sp[2]  # type: ignore[misc]
                    R_map[w] = {
                        v: poly_add(R_map[u1].get(v, {}), R_map[u2].get(v, {}))
                        for v in B_gates
                    }
                elif sp[0] == "*":
                    u1, u2 = sp[1], sp[2]  # type: ignore[misc]
                    if 3 * len(A_sets[u1]) > n_cur:
                        u, up = u1, u2
                    else:
                        u, up = u2, u1
                        assert 3 * len(A_sets[u]) > n_cur
                    if u in B_set:
                        R_map[w] = {v: (Q_prime[up] if v == u else {}) for v in B_gates}
                    else:
                        R_map[w] = {
                            v: poly_mul(R_map[u][v], Q_prime[up])
                            for v in B_gates
                        }
                else:
                    assert False, "Leaf cannot be in L"

            R_out = R_map[c_out]
            reconstructed: Poly = {}
            for v in B_gates:
                reconstructed = poly_add(reconstructed, poly_mul(Q_prime[v], R_out[v]))
                if R_out[v]:
                    # Check R_v multi-degree k - d(v)
                    for m in R_out[v]:
                        assert tuple(m[2 * i] + m[2 * i + 1] for i in range(n_cur)) == tuple(
                            k - di for di in d_vecs[v]
                        )
            assert reconstructed == poly_pow(pg_ref, k)

            # Lemma 4 UDISJ^{\neq 1} projection test for every v in B_gates with R_v != 0
            for v in B_gates:
                Rv = R_out[v]
                if not Rv:
                    continue
                QvRv = poly_mul(Q_prime[v], Rv)
                A_v = A_sets[v]
                B_v = set(range(n_cur)) - A_v
                T_v = set()
                for a in itertools.product((0, 1), repeat=n_cur):
                    diag = [0] * nvars
                    for i in range(n_cur):
                        diag[2 * i + a[i]] = k
                    if tuple(diag) in QvRv:
                        T_v.add(a)

                E_AB = []
                M_A = []
                M_B = []
                for u_e, v_e in matching:
                    if (u_e in A_v) and (v_e in B_v):
                        E_AB.append((u_e, v_e))
                    elif (v_e in A_v) and (u_e in B_v):
                        E_AB.append((v_e, u_e))
                    elif (u_e in A_v) and (v_e in A_v):
                        M_A.append((u_e, v_e))
                    else:
                        M_B.append((u_e, v_e))

                s_ab = len(E_AB)
                # Test disjoint (0/1) assignments on M_A and M_B
                zA_choices = [{}]
                for u_a, v_a in M_A:
                    zA_choices = [
                        {**d, u_a: b0, v_a: b1}
                        for d in zA_choices
                        for b0, b1 in ((0, 0), (1, 0), (0, 1))
                    ]
                zB_choices = [{}]
                for u_b, v_b in M_B:
                    zB_choices = [
                        {**d, u_b: b0, v_b: b1}
                        for d in zB_choices
                        for b0, b1 in ((0, 0), (1, 0), (0, 1))
                    ]
                for zA in zA_choices:
                    for zB in zB_choices:
                        T0 = []
                        for x_t in itertools.product((0, 1), repeat=s_ab):
                            for y_t in itertools.product((0, 1), repeat=s_ab):
                                if sum(xi * yi for xi, yi in zip(x_t, y_t)) != 0:
                                    continue
                                a_vec = [0] * n_cur
                                for ell, (u_e, v_e) in enumerate(E_AB):
                                    a_vec[u_e] = x_t[ell]
                                    a_vec[v_e] = y_t[ell]
                                for w, bit in zA.items():
                                    a_vec[w] = bit
                                for w, bit in zB.items():
                                    a_vec[w] = bit
                                if tuple(a_vec) in T_v:
                                    T0.append((x_t, y_t))
                        X_set = {x_t for x_t, _ in T0}
                        Y_set = {y_t for _, y_t in T0}
                        for x_t in X_set:
                            for y_p in Y_set:
                                assert sum(xi * yi for xi, yi in zip(x_t, y_p)) != 1

    # Lemma 5: Exhaustive Kaibel-Weltge corruption bound on all X, Y subsets for s in {0, 1, 2, 3}
    for s in range(4):
        pts = list(range(1 << s))
        disjoint_pairs = [(x, y) for x in pts for y in pts if (x & y) == 0]
        assert len(disjoint_pairs) == (3 ** s)
        # All pairs (X, Y) s.t. for all x in X, y in Y, popcount(x & y) != 1
        # Wait: for s=3, 256*256 = 65536 pairs! Check every single one!
        ok_X_sets: list[int] = []
        # Represent subset X by bitmask over {0..2^s - 1}
        bad_y_for_x = [0] * (1 << s)
        for x in pts:
            mask = 0
            for y in pts:
                if (x & y).bit_count() == 1:
                    mask |= (1 << y)
            bad_y_for_x[x] = mask

        all_mask = (1 << (1 << s)) - 1
        for x_mask in range(all_mask + 1):
            forbidden_y = 0
            for x in pts:
                if (x_mask >> x) & 1:
                    forbidden_y |= bad_y_for_x[x]
            allowed_y = all_mask ^ forbidden_y
            # Maximum disjoint pairs in X x Y is achieved at Y = allowed_y!
            # Count disjoint pairs in X x allowed_y and verify inductive inequality!
            count_xy = sum(1 for x, y in disjoint_pairs if ((x_mask >> x) & 1) and ((allowed_y >> y) & 1))
            assert count_xy <= (1 << s)
            # Also check the exact inductive inequality on s >= 1 against sub-rectangles
            if s >= 1:
                half = 1 << (s - 1)
                x0 = x_mask & ((1 << half) - 1)
                x1 = x_mask >> half
                y0 = allowed_y & ((1 << half) - 1)
                y1 = allowed_y >> half
                lhs_disj = [
                    (u, v) for u in range(half) for v in range(half) if (u & v) == 0
                ]
                c_00 = sum(1 for u, v in lhs_disj if ((x0 >> u) & 1) and ((y0 >> v) & 1))
                c_10 = sum(1 for u, v in lhs_disj if ((x1 >> u) & 1) and ((y0 >> v) & 1))
                c_01 = sum(1 for u, v in lhs_disj if ((x0 >> u) & 1) and ((y1 >> v) & 1))
                c_11 = sum(1 for u, v in lhs_disj if ((x1 >> u) & 1) and ((y1 >> v) & 1))
                assert c_11 == 0
                assert c_00 + c_10 + c_01 == count_xy
                x01 = x0 | x1
                y01 = y0 | y1
                r1 = sum(1 for u, v in lhs_disj if ((x01 >> u) & 1) and ((y0 >> v) & 1))
                r2 = sum(1 for u, v in lhs_disj if ((x0 >> u) & 1) and ((y01 >> v) & 1))
                assert count_xy <= r1 + r2
                assert r1 <= half and r2 <= half

    print("Suite 2 PASS: Lemmas 2-4 on concrete circuits and exhaustive Lemma 5 (s=0..3) verified.")


# ---------------------------------------------------------------------------
# Suite 3: Lemmas 6 & 7 (Margulis-Gabber-Galil Expander) and Theorems 1 & 2 Bounds
# ---------------------------------------------------------------------------
def build_mgg_multigraph(r: int) -> list[list[int]]:
    n = r * r
    A = [[0] * n for _ in range(n)]
    for x in range(r):
        for y in range(r):
            u = x * r + y
            nbrs = [
                ((x + 2 * y) % r, y),
                ((x - 2 * y) % r, y),
                ((x + 2 * y + 1) % r, y),
                ((x - 2 * y - 1) % r, y),
                (x, (y + 2 * x) % r),
                (x, (y - 2 * x) % r),
                (x, (y + 2 * x + 1) % r),
                (x, (y - 2 * x - 1) % r),
            ]
            for nx, ny in nbrs:
                v = nx * r + ny
                A[u][v] += 1
    return A


def verify_suite3_expander_and_constants() -> None:
    # Check Margulis-Gabber-Galil multigraph H_r properties for r = 3..10
    for r in range(3, 11):
        A = build_mgg_multigraph(r)
        n = r * r
        for i in range(n):
            assert sum(A[i]) == 8
            for j in range(n):
                assert A[i][j] == A[j][i]
                if i != j:
                    assert A[i][j] <= 4

        # Exact Fraction LDL^T spectral certification: on 1^\perp, 50 I - A^2 >= 0 (i.e. |lambda| <= 5 sqrt(2))
        if r <= 6:
            A2 = [[sum(A[i][k] * A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
            # On 1: A^2 * 1 = 64 * 1, so (50 I - A^2) + (15 / n) J agrees with (50 I - A^2) on 1^\perp
            # and has eigenvalue +1 on 1 (strictly PSD iff all eigenvalues of A|_{1^\perp} satisfy lambda^2 <= 50)
            shift = Fraction(15, n)
            M_spec = [
                [
                    (Fraction(50) if i == j else Fraction(0)) - Fraction(A2[i][j]) + shift
                    for j in range(n)
                ]
                for i in range(n)
            ]
            assert is_psd_exact(M_spec), f"Spectral bound |lambda| <= 5 sqrt(2) failed at r={r}"

    # Exhaustive cut expansion check on simple underlying G_r for r=3 (n=9) and r=4 (n=16)
    # Wait: Lemma 7 gives |E_{G_r}(A_0, B_0)| > (23/100) * |A_0||B_0| / r^2 for ALL nontrivial cuts!
    for r in (3, 4):
        A = build_mgg_multigraph(r)
        nr = r * r
        G_edges = [(i, j) for i in range(nr) for j in range(i + 1, nr) if A[i][j] > 0]
        # Check every subset A_0 of size 1..nr//2
        for mask in range(1, (1 << nr) // 2 + 1):
            a_sz = mask.bit_count()
            b_sz = nr - a_sz
            cross = sum(1 for u, v in G_edges if ((mask >> u) & 1) != ((mask >> v) & 1))
            assert Fraction(cross) * nr > Fraction(23, 100) * a_sz * b_sz

    # Exact rational arithmetic verification of Lemmas 6 & 7 and Theorems 1 & 2 constants
    # 1. exp(3/4) > 65/32 > 2 -> ln 2 < 3/4 -> (1 - ln 2)/2 > 1/8
    # Truncated Taylor series 1 + 3/4 + (1/2)*(3/4)^2 = 65/32 > 2
    t_34 = Fraction(1) + Fraction(3, 4) + Fraction(1, 2) * Fraction(9, 16)
    assert t_34 == Fraction(65, 32) and t_34 > 2

    # 2. (8 - 92/100)^2 = (708/100)^2 > 50 -> (8 - 5 sqrt(2))/4 > 23/100
    assert (708 * 708) > 50 * 10000
    assert Fraction(92, 400) == Fraction(23, 100)

    # 3. For all n in [400, 5000], check n - r^2 <= n // 10 and (23/100)*(161/900)*(9/10) > 1/28
    for n in range(400, 5001):
        r = math.isqrt(n)
        assert r >= 20
        assert 10 * (n - r * r) <= n
        assert 10 * r * r >= 9 * n
    assert Fraction(23, 100) * Fraction(7, 30) * Fraction(23, 30) * Fraction(9, 10) == Fraction(33327, 900000)
    assert 33327 * 28 == 933156 > 900000

    # 4. Theorem 1 & 2 constants
    d_exp, delta_num, delta_den = 8, 1, 28
    assert 4 * d_exp * d_exp * delta_den == 7168
    assert 8 * d_exp * delta_den == 1792
    K = 1792 * 7168
    assert K == 12845056
    d0 = 2 * K
    assert d0 == 25690112

    # Verify e^{-1/1792} > 1791/1792 > 2/3 and (1/2 - 1/8) * (2/3) = 1/4
    assert 3 * 1791 == 5373 > 3584 == 2 * 1792
    assert (Fraction(1, 2) - Fraction(1, 8)) * Fraction(2, 3) == Fraction(1, 4)
    assert Fraction(4, 3 * K) == Fraction(1, 9633792) > Fraction(1, 10000000)

    # Verify Theorem 2 line 325 inequality:
    # Given d >= d0 and n' >= 1 + ln(16d), using lower bound ln(16d) <= (3/4)*ceil_log2(16d)
    for d in (d0, 2 * d0, 10 * d0):
        c16d = (16 * d - 1).bit_length()
        # With n' >= 1 + ceil((3/4)*c16d), certainly n' >= 1 + ln(16d)
        np_min = 1 + (3 * c16d + 3) // 4
        for np_val in (np_min, np_min + 5, np_min + 50):
            # (d/K)*n' - (3/4)*n' - 1/1792 - ln(16d) >= (5/4)*n' - 1/1792 - ln(16d) > n' - 1 - ln(16d) >= 0
            lhs_gap = Fraction(d, K) * np_val - Fraction(3, 4) * np_val - Fraction(1, 1792)
            rhs_gap = Fraction(np_val - 1)
            assert lhs_gap > rhs_gap
            assert rhs_gap >= Fraction(3 * c16d, 4)  # >= ln(16d)

    print("Suite 3 PASS: Margulis-Gabber-Galil H_r spectral bound, G_r cuts, and Thm 1-2 constants verified.")


# ---------------------------------------------------------------------------
# Suite 4: Propositions 1 & 2, and Theorem 3 (LP Duality Radical Criterion)
# ---------------------------------------------------------------------------
def eval_prop1_circuit(n: int, edges: list[tuple[int, int]], x: tuple[int, ...]) -> tuple[int, int]:
    """Construct and evaluate Proposition 1 fan-in-2 monotone Boolean circuit; returns (out_bit, gate_count)."""
    gates: list[tuple[str, int, int]] = []  # ("VAR", idx, 0), ("OR", a, b), ("AND", a, b)
    for i in range(2 * n):
        gates.append(("VAR", i, 0))
    internal = 0

    def g_or(a: int, b: int) -> int:
        nonlocal internal
        internal += 1
        gates.append(("OR", a, b))
        return len(gates) - 1

    def g_and(a: int, b: int) -> int:
        nonlocal internal
        internal += 1
        gates.append(("AND", a, b))
        return len(gates) - 1

    def tree_and(ids: list[int]) -> int:
        cur = ids[0]
        for nxt in ids[1:]:
            cur = g_and(cur, nxt)
        return cur

    # Phi_valid = AND_i (x_{i,0} OR x_{i,1}) -> 2n - 1 gates
    pair_ors = [g_or(2 * i, 2 * i + 1) for i in range(n)]
    phi_valid = tree_and(pair_ors)

    M = len(edges)
    if M == 0:
        out_gate = phi_valid
        assert internal == 2 * n - 1
    else:
        zero_clauses = [g_or(2 * u, 2 * v) for u, v in edges]
        phi0 = tree_and(zero_clauses)
        if M == 1:
            out_gate = g_and(phi_valid, phi0)
            assert internal == 2 * n + 1
        else:
            y = [g_and(2 * u + 1, 2 * v + 1) for u, v in edges]
            p = [y[0]]
            for r in range(1, M - 1):
                p.append(g_or(p[-1], y[r]))
            q_pairs = [g_and(p[r - 1], y[r]) for r in range(1, M)]
            phi_ge2 = q_pairs[0]
            for qg in q_pairs[1:]:
                phi_ge2 = g_or(phi_ge2, qg)
            out_gate = g_and(phi_valid, g_or(phi0, phi_ge2))
            assert internal == 2 * n + 6 * M - 5

    vals = [0] * len(gates)
    for gid, (op, a, b) in enumerate(gates):
        if op == "VAR":
            vals[gid] = x[a]
        elif op == "OR":
            vals[gid] = vals[a] | vals[b]
        elif op == "AND":
            vals[gid] = vals[a] & vals[b]
    return vals[out_gate], internal


def eval_PG_at_bool(n: int, edges: list[tuple[int, int]], x: tuple[int, ...]) -> int:
    for i in range(n):
        if x[2 * i] == 0 and x[2 * i + 1] == 0:
            return 0
    total = 0
    for a in itertools.product((0, 1), repeat=n):
        if all(x[2 * i + a[i]] == 1 for i in range(n)):
            total += (induced_edges(edges, a) - 1) ** 2
    return 1 if total > 0 else 0


def verify_suite4_nonboolean_and_polyhedral() -> None:
    # 1. Proposition 1 exhaustive truth-table + exact gate counts over 2^{2n} inputs
    prop1_graphs = [
        (3, []),
        (3, [(0, 1)]),
        (3, [(0, 1), (1, 2)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
        (5, [(0, 1), (1, 2), (2, 0), (3, 4)]),
    ]
    for n, edges in prop1_graphs:
        for x in itertools.product((0, 1), repeat=2 * n):
            out_bit, g_cnt = eval_prop1_circuit(n, edges, x)
            assert g_cnt <= 2 * n + 6 * len(edges)
            assert out_bit == eval_PG_at_bool(n, edges, x)

    # 2. Proposition 2 exact Fraction LP verification of pi(Q_G) == K_G
    prop2_graphs = [
        (4, [(0, 1), (2, 3)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)]),
        (5, [(0, 1), (1, 2), (2, 0), (3, 4)]),
    ]
    for n, edges in prop2_graphs:
        edge_set = {tuple(sorted(e)) for e in edges}
        K_verts = [a for a in itertools.product((0, 1), repeat=n) if induced_edges(edges, a) != 1]
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)

        # Build explicit Q_G constraints A z <= b, z = (x_0..x_{n-1}, lam_0..lam_{L-1}) >= 0
        lam_vars: list[tuple[int, int, int, int]] = []  # (e_idx, u', v', lam_col)
        e_to_lams: list[list[tuple[int, int, int]]] = [[] for _ in edges]
        V_prime: list[set[int]] = []
        N_e: list[set[int]] = []
        for e_idx, (u, v) in enumerate(edges):
            ne = (adj[u] | adj[v]) - {u, v}
            closed_ne = ne | {u, v}
            vp = set(range(n)) - closed_ne
            N_e.append(ne)
            V_prime.append(vp)
            for u2, v2 in edges:
                if u2 in vp and v2 in vp:
                    col = n + len(lam_vars)
                    lam_vars.append((e_idx, u2, v2, col))
                    e_to_lams[e_idx].append((u2, v2, col))

        tot_vars = n + len(lam_vars)
        A_Q: list[list[Fraction]] = []
        b_Q: list[Fraction] = []
        # 1. x_i <= 1 (x_i >= 0 implicit in standard nonneg vars)
        for i in range(n):
            row = [Fraction(0)] * tot_vars
            row[i] = Fraction(1)
            A_Q.append(row)
            b_Q.append(Fraction(1))
        # 3. sum_{e' in E'_e: z in e'} lam_{e,e'} - x_z <= 0 for all e, z in V'_e
        for e_idx in range(len(edges)):
            for z in sorted(V_prime[e_idx]):
                row = [Fraction(0)] * tot_vars
                row[z] = Fraction(-1)
                for u2, v2, col in e_to_lams[e_idx]:
                    if z == u2 or z == v2:
                        row[col] = Fraction(1)
                A_Q.append(row)
                b_Q.append(Fraction(0))
        # 4. x_u + x_v - sum_{w in N_e} x_w - sum_{e'} lam_{e,e'} <= 1
        for e_idx, (u, v) in enumerate(edges):
            row = [Fraction(0)] * tot_vars
            row[u] = Fraction(1)
            row[v] = Fraction(1)
            for w in N_e[e_idx]:
                row[w] = Fraction(-1)
            for _, _, col in e_to_lams[e_idx]:
                row[col] = Fraction(-1)
            A_Q.append(row)
            b_Q.append(Fraction(1))

        # Check inequality count bound (counting both x >= 0 and lam >= 0 explicitly)
        ineq_total = 2 * n + len(lam_vars) + sum(len(vp) for vp in V_prime) + len(edges)
        M_edges = len(edges)
        assert ineq_total <= 2 * n + M_edges * M_edges + n * M_edges + M_edges

        # (a) Explicit witness check: K_G subseteq pi(Q_G)
        for a in K_verts:
            z = [Fraction(bit) for bit in a] + [Fraction(0)] * len(lam_vars)
            for e_idx, (u, v) in enumerate(edges):
                if a[u] == 1 and a[v] == 1 and all(a[w] == 0 for w in N_e[e_idx]):
                    chosen = [col for u2, v2, col in e_to_lams[e_idx] if a[u2] == 1 and a[v2] == 1]
                    assert len(chosen) >= 1
                    z[chosen[0]] = Fraction(1)
            for row, rhs in zip(A_Q, b_Q):
                assert sum(rj * zj for rj, zj in zip(row, z)) <= rhs

        # (b) Exact support function equivalence max_{(x,lam) in Q_G} <w, x> == max_{a in K_G} <w, a>
        # Test all {-1, 0, +1}^n normal directions (3^n <= 243) plus integer skewed normals!
        test_dirs = list(itertools.product((-1, 0, 1), repeat=n))
        test_dirs.extend([
            tuple(i + 1 if a[i] == 1 else -(i + 2) for i in range(n))
            for a in itertools.product((0, 1), repeat=n)
            if induced_edges(edges, a) == 1
        ])
        for w in test_dirs:
            w_frac = [Fraction(wi) for wi in w]
            k_max = max(sum(wi * ai for wi, ai in zip(w_frac, a)) for a in K_verts)
            c_obj = w_frac + [Fraction(0)] * len(lam_vars)
            st, q_max, _ = simplex_max_ineq_nonneg(c_obj, A_Q, b_Q)
            assert st == "OPTIMAL"
            assert q_max == k_max

    # 3. Theorem 3: Exact LP duality S^+(P^k) >= 1/2 xc(Newt(P)) on concrete non-homogeneous circuits
    # Build concrete pruned circuit for P(x0, x1) = x0*(x1 + 2) + x1*x1 + 1, and raise to power k = 2 via squaring gate!
    # Also test P2(x0, x1, x2) = (x0 + x1) * (x1 + x2 + 1) at k = 2 and k = 3!
    def check_thm3_circuit(nvars_p: int, P_poly: Poly, k_pow: int, gates_spec: list[tuple[str, object]], out_g: int) -> None:
        # gates_spec: ("VAR", i), ("CONST", Fraction), ("+", i, j), ("*", i, j)
        polys = [{} for _ in gates_spec]
        for gid, sp in enumerate(gates_spec):
            if sp[0] == "VAR":
                polys[gid] = poly_var(sp[1], nvars_p)  # type: ignore[arg-type]
            elif sp[0] == "CONST":
                polys[gid] = poly_const(sp[1], nvars_p)  # type: ignore[arg-type]
            elif sp[0] == "+":
                polys[gid] = poly_add(polys[sp[1]], polys[sp[2]])  # type: ignore[index]
            elif sp[0] == "*":
                polys[gid] = poly_mul(polys[sp[1]], polys[sp[2]])  # type: ignore[index]
        assert polys[out_g] == poly_pow(P_poly, k_pow)
        newt_verts = list(P_poly.keys())

        # Count s_plus, s_mul and index dual variables (u_{g,1}, u_{g,2}) for + and w_g for *
        dual_var_map: dict[tuple[int, int], int] = {}
        num_dual = 0
        s_plus = 0
        s_mul = 0
        for gid, sp in enumerate(gates_spec):
            if sp[0] == "+":
                s_plus += 1
                dual_var_map[(gid, 0)] = num_dual
                dual_var_map[(gid, 1)] = num_dual + 1
                num_dual += 2
            elif sp[0] == "*":
                s_mul += 1
                dual_var_map[(gid, 0)] = num_dual
                num_dual += 1
        assert num_dual == 2 * s_plus + s_mul

        # Build flow conservation constraints A_eq y = b_eq on y >= 0:
        # outflow(out) = 1; outflow(g) - inflow(g) = 0 for all internal g != out
        A_eq: list[list[Fraction]] = []
        b_eq: list[Fraction] = []

        def outflow_row(g: int) -> list[Fraction]:
            row = [Fraction(0)] * num_dual
            sp = gates_spec[g]
            if sp[0] == "+":
                row[dual_var_map[(g, 0)]] += Fraction(1)
                row[dual_var_map[(g, 1)]] += Fraction(1)
            elif sp[0] == "*":
                row[dual_var_map[(g, 0)]] += Fraction(1)
            return row

        def inflow_row(g: int) -> list[Fraction]:
            row = [Fraction(0)] * num_dual
            for p, sp in enumerate(gates_spec):
                if sp[0] == "+":
                    if sp[1] == g:
                        row[dual_var_map[(p, 0)]] += Fraction(1)
                    if sp[2] == g:
                        row[dual_var_map[(p, 1)]] += Fraction(1)
                elif sp[0] == "*":
                    if sp[1] == g:
                        row[dual_var_map[(p, 0)]] += Fraction(1)
                    if sp[2] == g:
                        row[dual_var_map[(p, 0)]] += Fraction(1)
            return row

        A_eq.append(outflow_row(out_g))
        b_eq.append(Fraction(1))
        for gid, sp in enumerate(gates_spec):
            if sp[0] in ("+", "*") and gid != out_g:
                of = outflow_row(gid)
                inf = inflow_row(gid)
                A_eq.append([of[j] - inf[j] for j in range(num_dual)])
                b_eq.append(Fraction(0))

        # Linear projection pi(u, w) = (alpha_0, ..., alpha_{nvars_p - 1}) where alpha_i = sum_{var_i} inflow(g)
        alpha_rows = []
        for var_i in range(nvars_p):
            row = [Fraction(0)] * num_dual
            for gid, sp in enumerate(gates_spec):
                if sp[0] == "VAR" and sp[1] == var_i:
                    inf = inflow_row(gid)
                    row = [row[j] + inf[j] for j in range(num_dual)]
            alpha_rows.append(row)

        # Verify max_{z in (1/k) Q} <pi(z), v> == max_{a in Newt(P)} <a, v> for diverse directions v
        dirs = list(itertools.product((-2, -1, 0, 1, 2), repeat=nvars_p))
        for v in dirs:
            v_frac = [Fraction(vi) for vi in v]
            # c_dual[j] = sum_i v_i * alpha_rows[i][j]
            c_dual = [
                sum(v_frac[i] * alpha_rows[i][j] for i in range(nvars_p))
                for j in range(num_dual)
            ]
            st, opt_Q, _ = simplex_max_standard(c_dual, A_eq, b_eq)
            assert st == "OPTIMAL"
            newt_max = max(sum(v_frac[i] * Fraction(a[i]) for i in range(nvars_p)) for a in newt_verts)
            assert opt_Q * Fraction(1, k_pow) == newt_max

    # Circuit A: P(x0, x1) = x0*(x1 + 2) + x1*x1 + 1, k = 2 (squaring gate)
    # 0: x0, 1: x1, 2: const 2, 3: const 1, 4: x1+2, 5: x0*(x1+2), 6: x1*x1, 7: 5+6, 8: 7+3 (= P), 9: 8*8 (= P^2)
    P_A = {
        (1, 1): Fraction(1),
        (1, 0): Fraction(2),
        (0, 2): Fraction(1),
        (0, 0): Fraction(1),
    }
    gates_A = [
        ("VAR", 0), ("VAR", 1), ("CONST", Fraction(2)), ("CONST", Fraction(1)),
        ("+", 1, 2), ("*", 0, 4), ("*", 1, 1), ("+", 5, 6), ("+", 7, 3), ("*", 8, 8),
    ]
    check_thm3_circuit(2, P_A, 2, gates_A, 9)

    # Circuit B: P2(x0, x1, x2) = (x0 + x1) * (x1 + x2 + 1), k = 3
    # 0: x0, 1: x1, 2: x2, 3: const 1, 4: x0+x1, 5: x1+x2, 6: 5+3, 7: 4*6 (=P2), 8: 7*7, 9: 8*7 (=P2^3)
    P_B = {
        (1, 1, 0): Fraction(1), (1, 0, 1): Fraction(1), (1, 0, 0): Fraction(1),
        (0, 2, 0): Fraction(1), (0, 1, 1): Fraction(1), (0, 1, 0): Fraction(1),
    }
    gates_B = [
        ("VAR", 0), ("VAR", 1), ("VAR", 2), ("CONST", Fraction(1)),
        ("+", 0, 1), ("+", 1, 2), ("+", 5, 3), ("*", 4, 6), ("*", 7, 7), ("*", 8, 7),
    ]
    check_thm3_circuit(3, P_B, 3, gates_B, 9)

    print("Suite 4 PASS: Prop 1 circuit, Prop 2 exact LP Q_G = K_G, and Thm 3 LP duality verified.")


def main() -> None:
    this_file = os.path.abspath(__file__)
    assert_zero_float_and_zero_div(this_file)
    verify_suite0_source()
    verify_suite1_poly_and_sigma_pi_sigma()
    verify_suite2_decomposition_and_kw()
    verify_suite3_expander_and_constants()
    verify_suite4_nonboolean_and_polyhedral()
    print("PASS")


if __name__ == "__main__":
    main()
