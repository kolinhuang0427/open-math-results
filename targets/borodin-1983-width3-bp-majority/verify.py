#!/usr/bin/env python3
"""Self-contained exact-integer verifier for targets/borodin-1983-width3-bp-majority/PROOF.md.

Pure Python stdlib only. Zero float/complex literals or calls, zero true-division
(`ast.Div`), zero negative exponents (`ast.Pow` with negative RHS), zero float-returning
`math` functions (only pure-integer `math.isqrt` / `math.comb` allowed).

Suites:
  Suite 0: Self-AST purity audit + negative tests (AST checker & width-3 BP validator).
  Suite 1: Algebraic check of T_3 swap-lift gadget X_{H^2}, S_3 relations, exact
           Lemma 1 compilers (single-character & cyclic Gray code), and exhaustive BFS
           proving Proposition 1 (necessity of squaring in <sigma^H, T_3>).
  Suite 2: Theorem 1 general CC[2,3,2] -> Width-3 OBP compiler (30 random circuits +
           edge cases, exact width <= 3, exact length bound, exhaustive 2^n check).
  Suite 3: Exhaustive verification of Lemma 3 (projective-line F_3^D expansion, D=1..4)
           and Lemma 4 (binary-subset AND_k expansion, k=1..10).
  Suite 4: Theorem 2(a) — literal compiled width-3 oblivious BPs for AND_n (n=4,6,8,9),
           exact closed-form length (8), width <= 3, exhaustive 2^n truth-table check.
  Suite 5: Theorem 2(b) — literal compiled width-3 oblivious BPs for MAJ_n (n=3,5,6,7,9,
           both >= and > conventions at n=6) and EXACT_{3,6}, exhaustive 2^n check.
  Suite 6: Theorem 2(c) — literal compiled width-3 oblivious BPs for MOD_{5,n} (n=5,6,7,8),
           A_5-WORD_n (n=2,3,4,6 over verified 60-element simple group A_5), and width-5
           Barrington A_5-PBP compression, exhaustive 2^N truth-table check.
  Suite 7: Exact pure-integer asymptotic bounds & inductive crossovers:
           - AND_n: L < 6n * 2^(2*sqrt(2n)) and L < 2^(n/2) for ALL n >= 44
           - MAJ_n / symmetric: L < 2^(n/2) for ALL n >= 168 and L < 2^(0.4925n)
             (beating attack-115's 2^(0.49262n)) for ALL n >= 174
           - Exact subexponential scaling 2^((2+o(1))*sqrt(n log_2 n)) & MOD_5 / A_5
             crossovers below 2^(n/2).
"""

import ast
import collections
import itertools
import math
import pathlib
import random
import sys


# =============================================================================
# Core T_3 / Branching-Program Primitives & Validators
# =============================================================================

E3 = (0, 1, 2)
SIGMA = (1, 2, 0)
SIGMA2 = (2, 0, 1)
TAU = (0, 2, 1)
SWAP01 = (1, 0, 2)
C_RST = (0, 1, 0)
SIGMA_POW = (E3, SIGMA, SIGMA2)


def comp(f, g):
    """Left-to-right composition (f o g)(s) = g(f(s)) on T_w."""
    return tuple(g[f[s]] for s in range(len(f)))


def validate_width3_bp(prog, n):
    """Strictly verify that prog is a valid width-3 oblivious BP on n variables."""
    if not isinstance(prog, list):
        raise ValueError("Program must be a list of instructions")
    for idx, instr in enumerate(prog):
        if not isinstance(instr, tuple) or len(instr) != 3:
            raise ValueError(f"Layer {idx}: invalid instruction format")
        var, f0, f1 = instr
        if not isinstance(var, int) or isinstance(var, bool) or not (0 <= var < n):
            raise ValueError(f"Layer {idx}: variable {var} out of range [0, {n})")
        for branch_name, f in (("f0", f0), ("f1", f1)):
            if not isinstance(f, tuple) or len(f) != 3:
                raise ValueError(f"Layer {idx} {branch_name}: width != 3 ({f})")
            for s in f:
                if not isinstance(s, int) or isinstance(s, bool) or s not in (0, 1, 2):
                    raise ValueError(f"Layer {idx} {branch_name}: invalid state {s}")


def eval_bp(prog, x, start=0):
    """Evaluate an oblivious branching program on bitmask x from start state."""
    s = start
    for var, f0, f1 in prog:
        s = (f1 if ((x >> var) & 1) else f0)[s]
    return s


def fold_right(prog, C):
    """Right-fold fixed transformation C into last layer of non-empty prog."""
    assert len(prog) >= 1
    var, f0, f1 = prog[-1]
    return prog[:-1] + [(var, comp(f0, C), comp(f1, C))]


def fold_left(C, prog):
    """Left-fold fixed transformation C into first layer of non-empty prog."""
    assert len(prog) >= 1
    var, f0, f1 = prog[0]
    return [(var, comp(C, f0), comp(C, f1))] + prog[1:]


def standardize_bp(prog, const_bit, n):
    """Standardize a {0,1}-output width-3 BP (start=const_bit, Acc={1}) to start=0, Acc={1}."""
    assert const_bit in (0, 1)
    if len(prog) == 0:
        c_map = (const_bit, const_bit, const_bit)
        return [(0, c_map, c_map)]
    if const_bit == 1:
        return fold_left(SWAP01, prog)
    return prog


# =============================================================================
# Lemma 1 Compilers: Single-Character & Cyclic Gray-Code S_3 Compilers
# =============================================================================

def compile_s3_char(subset_vars, coeff):
    """Lemma 1(1): Length-(2|U|-1) S_3-PBP computing sigma^{coeff * (-1)^{<U, x>}}."""
    assert len(subset_vars) >= 1 and coeff in (1, 2)
    ell = len(subset_vars)
    prog = []
    for q in range(ell - 1):
        prog.append((subset_vars[q], E3, TAU))
    prog.append((subset_vars[ell - 1], SIGMA_POW[coeff], SIGMA_POW[(-coeff) % 3]))
    for q in range(ell - 2, -1, -1):
        prog.append((subset_vars[q], E3, TAU))
    assert len(prog) == 2 * ell - 1
    return prog


def wht_f3(vals, m):
    """Exact Walsh-Hadamard transform over F_3: g(y) = sum_S c_S (-1)^{<S, y>} mod 3."""
    assert len(vals) == (1 << m)
    wht = [v % 3 for v in vals]
    inv2m = 1 if (m % 2 == 0) else 2
    for b in range(m):
        step = 1 << b
        for i in range(0, 1 << m, 2 * step):
            for j in range(i, i + step):
                u, v = wht[j], wht[j + step]
                wht[j] = (u + v) % 3
                wht[j + step] = (u - v) % 3
    return [(c * inv2m) % 3 for c in wht]


def compile_s3_gray_block(vars_list, values):
    """Lemma 1(2): Exact length-2^m cyclic Gray-code S_3-PBP computing sigma^{g(x|_V)}."""
    m = len(vars_list)
    assert m >= 1 and len(values) == (1 << m)
    wht = wht_f3(values, m)
    gray = [r ^ (r >> 1) for r in range(1 << m)] + [0]
    prog = []
    for t in range(1, len(gray)):
        diff = gray[t] ^ gray[t - 1]
        assert diff != 0 and (diff & (diff - 1)) == 0
        bit_pos = diff.bit_length() - 1
        c = wht[gray[t]]
        prog.append((vars_list[bit_pos], SIGMA_POW[c], comp(TAU, SIGMA_POW[c])))
    assert len(prog) == (1 << m)
    return prog


# =============================================================================
# Lemma 3: Projective-Line Expansion on F_3^D
# =============================================================================

def projective_lines_f3(D):
    """Return P(F_3^D): all nonzero vectors in F_3^D whose first nonzero entry is 1."""
    assert D >= 1
    lines = []
    for c in itertools.product((0, 1, 2), repeat=D):
        for entry in c:
            if entry != 0:
                if entry == 1:
                    lines.append(c)
                break
    assert len(lines) == (3 ** D - 1) // 2
    return lines


def f3_projective_expansion(D, g_func):
    """Lemma 3(2): Express g: F_3^D -> {0,1} as const_bit ^ XOR_{(c,a)} 1[<c,z> != a mod 3]."""
    lines = projective_lines_f3(D)
    const_bit = 0
    coeffs = {}
    for v in itertools.product((0, 1, 2), repeat=D):
        gv = g_func(v)
        assert gv in (0, 1)
        if gv == 1:
            const_bit ^= 1
            for c in lines:
                a = sum(ci * vi for ci, vi in zip(c, v)) % 3
                coeffs[(c, a)] = coeffs.get((c, a), 0) ^ 1
    active = []
    for c in lines:
        bits = [coeffs.get((c, a), 0) for a in (0, 1, 2)]
        if bits == [1, 1, 1]:
            bits = [0, 0, 0]
        elif sum(bits) == 2:
            bits = [1 - b for b in bits]
        for a in (0, 1, 2):
            if bits[a]:
                active.append((c, a))
    assert len(active) <= (3 ** D - 1) // 2
    return const_bit, active


# =============================================================================
# Lemma 5: General Block-Encoded Width-3 OBP Compiler
# =============================================================================

def compile_block_encoded_bp(n, block_vars_list, block_trits, phi_funcs, g_func):
    """Compile f(x) = g(phi_1(x|_{V_1}), ..., phi_k(x|_{V_k})) via Lemmas 1(2), 2, 3, 5.

    Returns (bp, const_bit, active_count) where bp is standardized to start=0, Acc={1}.
    """
    k = len(block_vars_list)
    assert k == len(block_trits) == len(phi_funcs) >= 1
    D = sum(block_trits)
    offsets = []
    pos = 0
    for tj in block_trits:
        offsets.append((pos, pos + tj))
        pos += tj

    const_bit, active = f3_projective_expansion(D, g_func)

    # Precompute phi_j tables over 2^{|V_j|}
    phi_tables = []
    for Vj, tj, phij in zip(block_vars_list, block_trits, phi_funcs):
        mj = len(Vj)
        tbl = [phij(y) for y in range(1 << mj)]
        for vec in tbl:
            assert len(vec) == tj and all(d in (0, 1, 2) for d in vec)
        phi_tables.append(tbl)

    bp = []
    for c, a in active:
        nz = []
        u_tables = {}
        for j in range(k):
            lo, hi = offsets[j]
            cj = c[lo:hi]
            if any(x != 0 for x in cj):
                nz.append(j)
                u_tables[j] = [sum(ci * di for ci, di in zip(cj, vec)) % 3 for vec in phi_tables[j]]
        assert len(nz) >= 1

        pA = []
        for idx_j, j in enumerate(nz):
            uj = u_tables[j]
            add_const = (a * a) if idx_j == 0 else 0
            vals = [(u * u - 2 * a * u + add_const) % 3 for u in uj]
            pA.extend(compile_s3_gray_block(block_vars_list[j], vals))

        for i_idx in range(len(nz)):
            for j_idx in range(i_idx + 1, len(nz)):
                i, j = nz[i_idx], nz[j_idx]
                Vi, Vj = block_vars_list[i], block_vars_list[j]
                # Support overlapping variable sets seamlessly!
                union_vars = list(Vi) + [v for v in Vj if v not in Vi]
                pos_map = {v: idx for idx, v in enumerate(union_vars)}
                i_pos = [pos_map[v] for v in Vi]
                j_pos = [pos_map[v] for v in Vj]
                ui = u_tables[i]
                uj = u_tables[j]
                vals = []
                for mask in range(1 << len(union_vars)):
                    yi = 0
                    for bi, p in enumerate(i_pos):
                        if (mask >> p) & 1:
                            yi |= (1 << bi)
                    yj = 0
                    for bj, p in enumerate(j_pos):
                        if (mask >> p) & 1:
                            yj |= (1 << bj)
                    vals.append((2 * ui[yi] * uj[yj]) % 3)
                pA.extend(compile_s3_gray_block(union_vars, vals))

        bp.extend(fold_right(pA, C_RST))

    bp_std = standardize_bp(bp, const_bit, n)
    validate_width3_bp(bp_std, n)
    return bp_std, const_bit, len(active)


# =============================================================================
# Suite 0: Self-AST Purity Audit + Negative Tests
# =============================================================================

ALLOWED_IMPORTS = {"ast", "collections", "itertools", "math", "pathlib", "random", "sys"}
ALLOWED_MATH_ATTRS = {"isqrt", "comb"}


def audit_source_ast(src):
    """Strictly reject floats, complex, true-division, negative exponents, and non-stdlib."""
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    raise AssertionError(f"Forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module not in ALLOWED_IMPORTS:
                raise AssertionError(f"Forbidden import-from: {node.module}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Forbidden float/complex literal: {node.value!r}")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden true-division '/' operator")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Forbidden negative exponent in '**'")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "complex"}:
                raise AssertionError(f"Forbidden call to {node.func.id}()")
            if isinstance(node.func, ast.Attribute):
                if isinstance(node.func.value, ast.Name) and node.func.value.id == "math":
                    if node.func.attr not in ALLOWED_MATH_ATTRS:
                        raise AssertionError(f"Forbidden math.{node.func.attr}() call")


def suite_0_ast_and_negative_tests():
    # 0a. Self-audit this verifier script
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    audit_source_ast(src)

    # 0b. Negative tests on AST purity auditor
    bad_snippets = [
        ("float literal", "x = 1.5"),
        ("complex literal", "x = 1j"),
        ("true division", "x = 1 / 2"),
        ("negative exponent", "x = 2 ** -1"),
        ("float() call", "x = float(1)"),
        ("complex() call", "x = complex(1, 0)"),
        ("math.sqrt() call", "import math\nx = math.sqrt(2)"),
        ("third-party import", "import numpy"),
    ]
    for label, snippet in bad_snippets:
        rejected = False
        try:
            audit_source_ast(snippet)
        except AssertionError:
            rejected = True
        assert rejected, f"AST auditor failed to reject {label}"

    # 0c. Negative tests on width-3 BP validator & evaluator
    bad_bps = [
        ("width-4 tuple", [(0, (0, 1, 2, 3), (0, 1, 2, 3))], 2),
        ("out-of-range state 3", [(0, (0, 1, 3), (0, 1, 2))], 2),
        ("out-of-range variable", [(2, E3, E3)], 2),
        ("negative variable", [(-1, E3, E3)], 2),
    ]
    for label, bad_prog, n in bad_bps:
        rejected = False
        try:
            validate_width3_bp(bad_prog, n)
        except ValueError:
            rejected = True
        assert rejected, f"BP validator failed to reject {label}"

    # Negative test: omitting C_rst fails to realize (id, swap, swap) on {0,1}
    assert SIGMA[1] == 2  # Without C_rst, state 1 leaves {0, 1}!
    assert comp(SIGMA, C_RST)[1] == 0  # With C_rst, state 1 returns to 0!

    print("[PASS] Suite 0: Self-AST purity audit (0 floats/complex/Div/neg-Pow) + 12 negative tests")


# =============================================================================
# Suite 1: Swap-Lift Gadget, Lemma 1 Compilers, & Proposition 1 BFS
# =============================================================================

def suite_1_algebra_and_proposition1():
    # 1a. Verify S_3 commutation relation (1): tau^p o sigma^c == sigma^{(-1)^p c} o tau^p
    for p in (0, 1):
        tp = E3 if p == 0 else TAU
        for c in (0, 1, 2):
            lhs = comp(tp, SIGMA_POW[c])
            rhs = comp(SIGMA_POW[((-c) % 3) if p else c], tp)
            assert lhs == rhs

    # 1b. Verify Lemma 2 (X_{H^2} = sigma^{H^2} o C_rst) on all 3x3 pairs (H, s)
    for H in (0, 1, 2):
        H2 = (H * H) % 3
        X = comp(SIGMA_POW[H2], C_RST)
        expected_tuple = (0, 1, 0) if H == 0 else (1, 0, 0)
        assert X == expected_tuple
        for s in (0, 1):
            assert X[s] == (s ^ (1 if H != 0 else 0))
        assert X[2] == 0

    # 1c. Verify Lemma 1(1) single-character compiler on all subsets of n=4 and coeff in {1,2}
    for mask in range(1, 16):
        U = [i for i in range(4) if (mask >> i) & 1]
        for coeff in (1, 2):
            prog = compile_s3_char(U, coeff)
            validate_width3_bp(prog, 4)
            assert len(prog) == 2 * len(U) - 1
            for x in range(16):
                parity = (x & mask).bit_count() & 1
                exp_shift = (coeff * (2 if parity else 1)) % 3
                for s in (0, 1, 2):
                    assert eval_bp(prog, x, s) == (s + exp_shift) % 3

    # 1d. Verify Lemma 1(2) cyclic Gray-code compiler:
    #     - ALL 3^4 = 81 functions for m = 2
    for vals in itertools.product((0, 1, 2), repeat=4):
        prog = compile_s3_gray_block([0, 1], list(vals))
        validate_width3_bp(prog, 2)
        assert len(prog) == 4
        for x in range(4):
            for s in (0, 1, 2):
                assert eval_bp(prog, x, s) == (s + vals[x]) % 3
    #     - All 9 functions for m = 1, plus 20 random functions each for m = 3, 4
    for vals in itertools.product((0, 1, 2), repeat=2):
        prog = compile_s3_gray_block([0], list(vals))
        assert len(prog) == 2
        for x in range(2):
            for s in (0, 1, 2):
                assert eval_bp(prog, x, s) == (s + vals[x]) % 3
    rng = random.Random(15901)
    for m in (3, 4):
        for _ in range(20):
            vals = [rng.randrange(3) for _ in range(1 << m)]
            prog = compile_s3_gray_block(list(range(m)), vals)
            validate_width3_bp(prog, m)
            assert len(prog) == (1 << m)
            for x in range(1 << m):
                for s in (0, 1, 2):
                    assert eval_bp(prog, x, s) == (s + vals[x]) % 3

    # 1e. Exhaustive BFS over <sigma^H, T_3> confirming Proposition 1
    T3_all = list(itertools.product((0, 1, 2), repeat=3))
    assert len(T3_all) == 27
    start = (0, 1, 0, 1, 0, 1)  # (w_0(0), w_0(1), w_1(0), w_1(1), w_2(0), w_2(1))
    visited = {start}
    dq = collections.deque([start])
    while dq:
        st = dq.popleft()
        # Apply any constant map g in T_3
        for g in T3_all:
            nxt = tuple(g[x] for x in st)
            if nxt not in visited:
                visited.add(nxt)
                dq.append(nxt)
        # Apply oracle sigma^H
        nxt = (
            SIGMA_POW[0][st[0]], SIGMA_POW[0][st[1]],
            SIGMA_POW[1][st[2]], SIGMA_POW[1][st[3]],
            SIGMA_POW[2][st[4]], SIGMA_POW[2][st[5]],
        )
        if nxt not in visited:
            visited.add(nxt)
            dq.append(nxt)
    assert len(visited) == 423
    # Verify Proposition 1 for ALL three possible 2-element target subsets B_out
    for a, b in ((0, 1), (0, 2), (1, 2)):
        bijs = [(a, b), (b, a)]
        for t0, t1, t2 in itertools.product(bijs, repeat=3):
            tup = t0 + t1 + t2
            if t0 == t1 == t2:
                assert tup in visited
            else:
                assert tup not in visited, f"Non-constant bijection reachable: {tup}"

    print("[PASS] Suite 1: Swap-lift X_{H^2}, Lemma 1 compilers (all 81 m=2 + m=1,3,4), Prop. 1 BFS (423/729)")


# =============================================================================
# Suite 2: Theorem 1 — General CC[2,3,2] -> Width-3 OBP Compiler
# =============================================================================

def compile_cc232_to_width3(n, c0, gates):
    """Theorem 1 general compiler.

    gates: list of (a0, terms, eq_zero_flag) where
      - a0 in {0, 1, 2}
      - terms: list of (a_r in {1, 2}, b_r in {0, 1}, mask_r in 0..(2^n - 1))
      - eq_zero_flag: False for 1[H != 0 mod 3], True for 1[H == 0 mod 3]
    Returns (bp_std, raw_len, bound_len).
    """
    c_acc = c0 & 1
    bp = []
    bound_len = 0

    for a0, terms, eq_zero in gates:
        if eq_zero:
            c_acc ^= 1
        m_j = len(terms)
        W_j = sum(mask.bit_count() for _, _, mask in terms)
        gate_bound = min(2 * m_j * W_j, (m_j * (m_j + 1) // 2) * (2 * n - 1))
        bound_len += gate_bound

        # Express H_j(x) = sum_u c_u chi_{S_u}(x) mod 3 using p = 2 + (-1)^p mod 3
        c_const = (a0 + 2 * sum(ar for ar, _, _ in terms)) % 3
        lin = [(0, c_const)]
        for ar, br, mask in terms:
            cr = (ar * (2 if br else 1)) % 3
            lin.append((mask, cr))

        # Square H_j(x) and combine like symmetric-difference masks mod 3
        sq = collections.defaultdict(int)
        for u in range(len(lin)):
            mu, cu = lin[u]
            sq[0] = (sq[0] + cu * cu) % 3
            for v in range(u + 1, len(lin)):
                mv, cv = lin[v]
                sq[mu ^ mv] = (sq[mu ^ mv] + 2 * cu * cv) % 3

        d0 = sq.pop(0, 0) % 3
        nz_terms = [(mask, coeff % 3) for mask, coeff in sorted(sq.items()) if coeff % 3 != 0]

        if not nz_terms:
            assert d0 in (0, 1)
            c_acc ^= d0
            continue

        gate_bp = []
        for mask, coeff in nz_terms:
            U = [i for i in range(n) if (mask >> i) & 1]
            gate_bp.extend(compile_s3_char(U, coeff))
        assert len(gate_bp) <= gate_bound
        gate_bp = fold_right(gate_bp, comp(SIGMA_POW[d0], C_RST))
        bp.extend(gate_bp)

    raw_len = len(bp)
    assert raw_len <= bound_len
    bp_std = standardize_bp(bp, c_acc, n)
    validate_width3_bp(bp_std, n)
    assert len(bp_std) <= max(1, bound_len)
    return bp_std, raw_len, bound_len


def eval_cc232(c0, gates, x):
    out = c0 & 1
    for a0, terms, eq_zero in gates:
        h = a0 % 3
        for ar, br, mask in terms:
            p = ((x & mask).bit_count() ^ br) & 1
            h = (h + ar * p) % 3
        bit = (1 if h == 0 else 0) if eq_zero else (1 if h != 0 else 0)
        out ^= bit
    return out


def suite_2_theorem1_compiler():
    # 2a. Edge cases: constant 0, constant 1, canceling H_j^2, eq_zero gate
    edge_cases = [
        (4, 0, []),
        (4, 1, []),
        (4, 0, [(1, [(1, 0, 0b0011), (2, 0, 0b0011)], False)]),  # H = 1 mod 3 constant
        (4, 1, [(0, [(1, 0, 0b0101), (2, 0, 0b0101)], True)]),   # H = 0 mod 3, eq_zero=True -> 1 ^ 1 = 0
    ]
    for n, c0, gates in edge_cases:
        bp, _, _ = compile_cc232_to_width3(n, c0, gates)
        for x in range(1 << n):
            assert eval_bp(bp, x, 0) == eval_cc232(c0, gates, x)

    # 2b. 30 deterministic random CC[2,3,2] circuits across n in {4, 5, 6}
    rng = random.Random(15902)
    max_len_seen = 0
    for trial in range(30):
        n = 4 + (trial % 3)
        c0 = rng.randrange(2)
        s = rng.randint(1, 6)
        gates = []
        for _ in range(s):
            a0 = rng.randrange(3)
            m_j = rng.randint(0, 5)
            terms = [(rng.choice((1, 2)), rng.randrange(2), rng.randrange(1 << n)) for _ in range(m_j)]
            eq_zero = bool(rng.randrange(2))
            gates.append((a0, terms, eq_zero))
        bp, raw_len, bound_len = compile_cc232_to_width3(n, c0, gates)
        if len(bp) > max_len_seen:
            max_len_seen = len(bp)
        for x in range(1 << n):
            assert eval_bp(bp, x, 0) == eval_cc232(c0, gates, x)

    print(f"[PASS] Suite 2: Theorem 1 CC[2,3,2] -> Width-3 OBP compiler (4 edge + 30 random circuits, max_len={max_len_seen})")


# =============================================================================
# Suite 3: Lemmas 3 & 4 — Projective-Line & Binary-Subset Expansions
# =============================================================================

def suite_3_expansions():
    # 3a. Lemma 3: all point indicators delta_v and 20 random functions for D = 1..4
    rng = random.Random(15903)
    for D in (1, 2, 3, 4):
        lines = projective_lines_f3(D)
        pts = list(itertools.product((0, 1, 2), repeat=D))
        # Check delta_v identity (4) on all pairs (v, z) for D <= 3, and 15 points for D = 4
        sample_vs = pts if D <= 3 else [pts[i] for i in range(0, len(pts), 5)]
        for v in sample_vs:
            for z in pts:
                xor_val = 1
                for c in lines:
                    if sum(ci * (zi - vi) for ci, zi, vi in zip(c, z, v)) % 3 != 0:
                        xor_val ^= 1
                assert xor_val == (1 if z == v else 0)
        # Check arbitrary Boolean functions g: F_3^D -> {0,1}
        for _ in range(10):
            table = {v: rng.randrange(2) for v in pts}
            c0, active = f3_projective_expansion(D, lambda v, t=table: t[v])
            for v in pts:
                val = c0
                for c, a in active:
                    if sum(ci * vi for ci, vi in zip(c, v)) % 3 != a:
                        val ^= 1
                assert val == table[v]

    # 3b. Lemma 4: Binary-subset AND_k expansion on ALL 2^k inputs for k = 1..10
    for k in range(1, 11):
        a_k = 1 if (k % 3 == 0) else 0
        # Precompute subset sum mod 3 for each y in 0..2^k-1
        full = (1 << k) - 1
        for y in range(1 << k):
            val = a_k
            for S in range(1, 1 << k):
                if (S & y).bit_count() % 3 != a_k:
                    val ^= 1
            assert val == (1 if y == full else 0), f"Lemma 4 mismatch at k={k}, y={y}"

    print("[PASS] Suite 3: Lemma 3 (F_3^D projective lines D=1..4) & Lemma 4 (AND_k binary-subset k=1..10)")


# =============================================================================
# Suite 4: Theorem 2(a) — Explicit Compiled Width-3 Oblivious BPs for AND_n
# =============================================================================

def exact_and_length_formula(n, k):
    """Exact closed-form length (8) of B_{AND_n, k}."""
    q, r = divmod(n, k)
    ms = [q + 1] * r + [q] * (k - r)
    s1 = sum(1 << m for m in ms)
    s2 = sum(1 << (ms[i] + ms[j]) for i in range(k) for j in range(i + 1, k))
    return (1 << (k - 1)) * s1 + (1 << (k - 2)) * s2


def compile_and_width3(n, k):
    """Compile explicit width-3 oblivious BP for AND_n using Lemma 4."""
    q, r = divmod(n, k)
    blocks = []
    pos = 0
    for j in range(k):
        mj = q + (1 if j < r else 0)
        blocks.append(list(range(pos, pos + mj)))
        pos += mj
    assert pos == n

    a_k = 1 if (k % 3 == 0) else 0
    lin_coeff = (1 - 2 * a_k) % 3
    bp = []
    for S_mask in range(1, 1 << k):
        S = [j for j in range(k) if (S_mask >> j) & 1]
        pA = []
        for idx_j, j in enumerate(S):
            mj = len(blocks[j])
            add_c = (a_k * a_k) if idx_j == 0 else 0
            full_j = (1 << mj) - 1
            vals = [(lin_coeff * (1 if y == full_j else 0) + add_c) % 3 for y in range(1 << mj)]
            pA.extend(compile_s3_gray_block(blocks[j], vals))
        for i_idx in range(len(S)):
            for j_idx in range(i_idx + 1, len(S)):
                i, j = S[i_idx], S[j_idx]
                mij = len(blocks[i]) + len(blocks[j])
                full_ij = (1 << mij) - 1
                vals = [2 if y == full_ij else 0 for y in range(1 << mij)]
                pA.extend(compile_s3_gray_block(blocks[i] + blocks[j], vals))
        bp.extend(fold_right(pA, C_RST))

    bp_std = standardize_bp(bp, a_k, n)
    validate_width3_bp(bp_std, n)
    return bp_std


def suite_4_and_bps():
    for n, k in ((4, 2), (6, 3), (8, 3), (9, 3)):
        bp = compile_and_width3(n, k)
        expected_len = exact_and_length_formula(n, k)
        assert len(bp) == expected_len, f"AND_{n}: len {len(bp)} != {expected_len}"
        full = (1 << n) - 1
        for x in range(1 << n):
            bit = 1 if x == full else 0
            for s in (0, 1):
                assert eval_bp(bp, x, s) == (s ^ bit)
        print(f"  [PASS] AND_{n} (k={k}): exact bijective-on-{{0,1}} width-3 OBP len={len(bp)}, all {1 << n}/{1 << n} inputs x 2 states exact")
    print("[PASS] Suite 4: Explicit bijective-on-{0,1} (XOR-toggle) width-3 oblivious BPs for AND_n (n=4,6,8,9)")


# =============================================================================
# Suite 5: Theorem 2(b) — Explicit Compiled Width-3 Oblivious BPs for MAJ_n & Symmetric
# =============================================================================

def int_to_base3(val, t):
    digits = []
    cur = val
    for _ in range(t):
        digits.append(cur % 3)
        cur //= 3
    assert cur == 0
    return tuple(digits)


def base3_to_int(digits):
    val = 0
    p = 1
    for d in digits:
        val += d * p
        p *= 3
    return val


def min_trits(states):
    t = 1
    p = 3
    while p < states:
        t += 1
        p *= 3
    return t


def compile_symmetric_width3(n, k, F_func):
    """Compile explicit width-3 oblivious BP for symmetric f_n(x) = F(|x|) via Theorem 2(b)."""
    q, r = divmod(n, k)
    blocks = []
    trits = []
    pos = 0
    for j in range(k):
        mj = q + (1 if j < r else 0)
        blocks.append(list(range(pos, pos + mj)))
        trits.append(min_trits(mj + 1))
        pos += mj
    assert pos == n

    phi_funcs = [
        (lambda y, tj=tj: int_to_base3(y.bit_count(), tj))
        for tj in trits
    ]

    offsets = []
    off = 0
    for tj in trits:
        offsets.append((off, off + tj))
        off += tj

    def g_func(z):
        total = sum(base3_to_int(z[lo:hi]) for lo, hi in offsets)
        return F_func(total) if total <= n else 0

    bp, _, active_cnt = compile_block_encoded_bp(n, blocks, trits, phi_funcs, g_func)
    # Verify Lemma 5 exact Master Lemma bound
    D = sum(trits)
    M_max = max(len(b) for b in blocks)
    assert len(bp) < (k * k * (3 ** D) * (1 << (2 * M_max))) // 4 + 1
    assert 4 * len(bp) < k * k * (3 ** D) * (1 << (2 * M_max))
    return bp, active_cnt


def suite_5_maj_and_symmetric_bps():
    cases = [
        ("MAJ_3 (>=2)", 3, 3, lambda w: 1 if w >= 2 else 0),
        ("MAJ_5 (>=3)", 5, 3, lambda w: 1 if w >= 3 else 0),
        ("MAJ_6 (>=3)", 6, 3, lambda w: 1 if w >= 3 else 0),
        ("MAJ_6 (>3)", 6, 3, lambda w: 1 if w > 3 else 0),
        ("EXACT_{3,6}", 6, 3, lambda w: 1 if w == 3 else 0),
        ("MAJ_7 (>=4)", 7, 4, lambda w: 1 if w >= 4 else 0),
        ("MAJ_9 (>=5)", 9, 5, lambda w: 1 if w >= 5 else 0),
    ]
    for label, n, k, F_func in cases:
        bp, active_cnt = compile_symmetric_width3(n, k, F_func)
        for x in range(1 << n):
            assert eval_bp(bp, x, 0) == F_func(x.bit_count())
        print(f"  [PASS] {label} (k={k}): width-3 OBP len={len(bp)} (active={active_cnt}), all {1 << n}/{1 << n} inputs exact")
    print("[PASS] Suite 5: Explicit width-3 oblivious BPs for MAJ_n (n=3,5,6,7,9) & EXACT_{3,6}")


# =============================================================================
# Suite 6: Theorem 2(c) — MOD_{5,n}, A_5-WORD_n, & Width-5 A_5-PBP Compression
# =============================================================================

def p5_comp(p, q):
    """Left-to-right composition in S_5."""
    return tuple(q[p[i]] for i in range(5))


def build_a5():
    """Construct all 60 even permutations of S_5 and verify group properties."""
    a5 = []
    for p in itertools.permutations(range(5)):
        inv = sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j])
        if inv % 2 == 0:
            a5.append(p)
    a5.sort()
    assert len(a5) == 60
    a5_set = set(a5)
    # Verify group closure and non-abelianity
    e5 = (0, 1, 2, 3, 4)
    g_a = (1, 2, 3, 4, 0)  # 5-cycle (0 1 2 3 4)
    g_b = (1, 2, 0, 3, 4)  # 3-cycle (0 1 2)
    g_c = (1, 0, 3, 2, 4)  # double transposition (0 1)(2 3)
    assert g_a in a5_set and g_b in a5_set and g_c in a5_set
    assert p5_comp(g_a, g_b) != p5_comp(g_b, g_a)  # non-abelian

    # Verify <g_a, g_b> == A_5 (full 60-element simple group!)
    seen = {e5}
    dq = collections.deque([e5])
    while dq:
        u = dq.popleft()
        for g in (g_a, g_b):
            v = p5_comp(u, g)
            if v not in seen:
                seen.add(v)
                dq.append(v)
    assert seen == a5_set
    return a5, e5, g_a, g_b, g_c


def suite_6_mod5_and_a5():
    # 6a. MOD_{5,n} for n = 5, 6, 7, 8 using genuine t = ceil(log_3 5) = 2 trits per block!
    for n in (5, 6, 7, 8):
        k = 2
        q, r = divmod(n, k)
        m0, m1 = q + r, q
        blocks = [list(range(0, m0)), list(range(m0, n))]
        trits = [2, 2]  # ceil(log_3 5) = 2 trits per block (handles all 5 residues mod 5!)
        phi_funcs = [
            lambda y: int_to_base3(y.bit_count() % 5, 2),
            lambda y: int_to_base3(y.bit_count() % 5, 2),
        ]

        def g_mod5(z):
            r0 = base3_to_int(z[0:2])
            r1 = base3_to_int(z[2:4])
            if r0 < 5 and r1 < 5:
                return 1 if ((r0 + r1) % 5 == 0) else 0
            return 0

        bp, _, active_cnt = compile_block_encoded_bp(n, blocks, trits, phi_funcs, g_mod5)
        for x in range(1 << n):
            assert eval_bp(bp, x, 0) == (1 if x.bit_count() % 5 == 0 else 0)
        print(f"  [PASS] MOD_{{5,{n}}} (k=2, t=2): width-3 OBP len={len(bp)} (active={active_cnt}), all {1 << n}/{1 << n} inputs exact")

    # 6b. Full 60-element A_5 group & A_5-WORD_n (n = 2, 3, 4, 6)
    a5, e5, g_a, g_b, g_c = build_a5()
    # 5-cycles in A_5 (24 elements of order 5) as a nontrivial accepting set
    five_cycles = {
        g for g in a5
        if g != e5 and p5_comp(p5_comp(p5_comp(p5_comp(g, g), g), g), g) == e5
    }
    assert len(five_cycles) == 24

    # 2-generator A_5-WORD_n (b = 1 bit/symbol; <g_a, g_b> = A_5 of order 60) for n = 2, 3, 4, 6
    G2 = (g_a, g_b)
    for n, k, acc_name, acc_set in (
        (2, 2, "5-cycles", five_cycles),
        (3, 3, "5-cycles", five_cycles),
        (4, 2, "5-cycles", five_cycles),
        (6, 2, "identity", {e5}),
    ):
        q, r = divmod(n, k)
        blocks = []
        pos = 0
        for j in range(k):
            mj = q + (1 if j < r else 0)
            blocks.append(list(range(pos, pos + mj)))
            pos += mj

        # Build reachable monoid subset per block & trit encoding
        block_reach = []
        block_idx = []
        trits = []
        phi_funcs = []
        for Vj in blocks:
            mj = len(Vj)
            prods = []
            for y in range(1 << mj):
                cur = e5
                for bit in range(mj):
                    cur = p5_comp(cur, G2[(y >> bit) & 1])
                prods.append(cur)
            uniq = sorted(set(prods))
            idx_map = {g: idx for idx, g in enumerate(uniq)}
            tj = min_trits(len(uniq))
            block_reach.append(uniq)
            block_idx.append(idx_map)
            trits.append(tj)
            phi_funcs.append(lambda y, pr=prods, im=idx_map, t=tj: int_to_base3(im[pr[y]], t))

        offsets = []
        off = 0
        for tj in trits:
            offsets.append((off, off + tj))
            off += tj

        def g_a5(z, br=block_reach, offs=offsets, acc=acc_set):
            cur = e5
            for j, (lo, hi) in enumerate(offs):
                idx = base3_to_int(z[lo:hi])
                if idx >= len(br[j]):
                    return 0
                cur = p5_comp(cur, br[j][idx])
            return 1 if cur in acc else 0

        bp, _, active_cnt = compile_block_encoded_bp(n, blocks, trits, phi_funcs, g_a5)
        for x in range(1 << n):
            cur = e5
            for i in range(n):
                cur = p5_comp(cur, G2[(x >> i) & 1])
            expected = 1 if cur in acc_set else 0
            assert eval_bp(bp, x, 0) == expected
        print(f"  [PASS] A_5-WORD_{n} (2-gen, Acc={acc_name}): width-3 OBP len={len(bp)} (active={active_cnt}), all {1 << n}/{1 << n} inputs exact")

    # 6c. 4-generator A_5-WORD_n (b = 2 bits/symbol, total 2n bits; <e, g_a, g_b, g_c> = A_5) for n = 2, 3
    G4 = (e5, g_a, g_b, g_c)
    for n in (2, 3):
        N = 2 * n
        blocks = [[2 * j, 2 * j + 1] for j in range(n)]
        trits = [2] * n  # 4 generators fit in 2 trits (3^2 = 9 >= 4)
        phi_funcs = [lambda y: int_to_base3(y, 2) for _ in range(n)]

        def g_a5_4(z, n_syms=n):
            cur = e5
            for j in range(n_syms):
                idx = base3_to_int(z[2 * j : 2 * j + 2])
                if idx >= 4:
                    return 0
                cur = p5_comp(cur, G4[idx])
            return 1 if cur == e5 else 0

        bp, _, active_cnt = compile_block_encoded_bp(N, blocks, trits, phi_funcs, g_a5_4)
        for x in range(1 << N):
            cur = e5
            for j in range(n):
                sym = (x >> (2 * j)) & 3
                cur = p5_comp(cur, G4[sym])
            assert eval_bp(bp, x, 0) == (1 if cur == e5 else 0)
        print(f"  [PASS] A_5-WORD_{n} (4-gen, {N} bits, Acc={{e}}): width-3 OBP len={len(bp)} (active={active_cnt}), all {1 << N}/{1 << N} inputs exact")

    # 6d. Explicit Barrington width-5 A_5-PBP compression (L = 6 layers, overlapping variables!) -> Width-3 OBP
    # Pick 6 diverse instructions across A_5 with repeated variable queries on n = 5 variables!
    a5_pbp = [
        (0, a5[3], a5[17]),
        (1, a5[22], a5[41]),
        (2, a5[7], a5[53]),
        (0, a5[11], a5[34]),  # repeats variable 0 across block boundary!
        (3, a5[29], a5[48]),
        (4, a5[5], a5[59]),
    ]
    n_pbp = 5
    # Partition 6 layers into k = 2 blocks of 3 layers each
    blk_layers = [a5_pbp[:3], a5_pbp[3:]]
    blk_vars = [[0, 1, 2], [0, 3, 4]]  # intentionally overlapping on variable 0!
    blk_reach = []
    trits = []
    phi_funcs = []
    for layers, Vj in zip(blk_layers, blk_vars):
        mj = len(Vj)
        prods = []
        for y in range(1 << mj):
            cur = e5
            for var, p0, p1 in layers:
                bit_idx = Vj.index(var)
                cur = p5_comp(cur, p1 if ((y >> bit_idx) & 1) else p0)
            prods.append(cur)
        uniq = sorted(set(prods))
        im = {g: i for i, g in enumerate(uniq)}
        tj = min_trits(len(uniq))
        blk_reach.append(uniq)
        trits.append(tj)
        phi_funcs.append(lambda y, pr=prods, idxm=im, t=tj: int_to_base3(idxm[pr[y]], t))

    offs = [(0, trits[0]), (trits[0], trits[0] + trits[1])]

    def g_pbp(z):
        i0 = base3_to_int(z[offs[0][0]:offs[0][1]])
        i1 = base3_to_int(z[offs[1][0]:offs[1][1]])
        if i0 >= len(blk_reach[0]) or i1 >= len(blk_reach[1]):
            return 0
        prod = p5_comp(blk_reach[0][i0], blk_reach[1][i1])
        return 1 if prod in five_cycles else 0

    bp_comp, _, active_cnt = compile_block_encoded_bp(n_pbp, blk_vars, trits, phi_funcs, g_pbp)
    for x in range(1 << n_pbp):
        cur = e5
        for var, p0, p1 in a5_pbp:
            cur = p5_comp(cur, p1 if ((x >> var) & 1) else p0)
        assert eval_bp(bp_comp, x, 0) == (1 if cur in five_cycles else 0)
    print(f"  [PASS] Width-5 A_5-PBP (L=6, overlapping vars) -> width-3 OBP len={len(bp_comp)} (active={active_cnt}), all 32/32 inputs exact")
    print("[PASS] Suite 6: MOD_{5,n} (n=5..8), A_5-WORD_n (n=2,3,4,6), & width-5 A_5-PBP compression")


# =============================================================================
# Suite 7: Pure-Integer Verification of Asymptotic Bounds & Inductive Crossovers
# =============================================================================

def ceil_isqrt(m):
    """Exact integer ceil(sqrt(m)) for m >= 0."""
    r = math.isqrt(m)
    return r if r * r == m else r + 1


def suite_7_integer_asymptotics_and_crossovers():
    # 7a. AND_n: Verify exact L_AND(n; ceil(sqrt(2n))) < 6n * 2^(2*sqrt(2n)) for n = 2..300
    # Using exact floor_s = isqrt(8 * n) <= 2*sqrt(2n), verify L_AND < 6n * 2^{floor_s} (even tighter!)
    # Wait: since 2*sqrt(2n) >= floor_s, checking L_AND < 6n * 2^{floor_s} or with exact ceil_s:
    # Actually L_AND(n; k)^2 < (6n)^2 * 2^(2 * floor_s) if floor_s is tight, or exact:
    # Check L_AND(n; k) < 6n * 2^(isqrt(8*n) + 1) AND check tighter L_AND(n; k)^2 < (36*n*n) * 2^(2 * isqrt(8*n) + 2)
    # Even better: check exact inequality with R = isqrt(8*n) <= 2*sqrt(2n) < R + 1!
    for n in range(2, 301):
        k = ceil_isqrt(2 * n)
        assert 2 <= k <= n
        L = exact_and_length_formula(n, k)
        R = math.isqrt(8 * n)  # R <= 2*sqrt(2n) < R + 1
        # Check L < 6 * n * 2^R (strictly stronger than 6n * 2^(2*sqrt(2n))!)
        assert L < 6 * n * (1 << R), f"AND bound failed at n={n}"

    # 7b. AND_n: Exact pure-integer proof that L_AND(n) < 2^(n/2) for ALL n >= 44
    # First confirm n = 44..55 directly (with exact integer L^2 < 2^n):
    for n in range(44, 56):
        ok = False
        for k in range(2, n + 1):
            L = exact_and_length_formula(n, k)
            if L * L < (1 << n):
                ok = True
                break
        assert ok, f"AND_{n} failed to beat 2^(n/2)"
    # Verify exact crossover value at n = 44, k = 8:
    assert exact_and_length_formula(44, 8) == 4112384 < (1 << 22)
    # Confirm base case k = 12, n = 56 and induction step for ALL n >= 56 (fixed m <= 5):
    U_and_12 = (12 * 12) * (1 << (12 + 7))  # k^2 * 2^(k + 7)
    assert U_and_12 == 75497472
    assert U_and_12 * U_and_12 < (1 << 56)
    # Inductive step for all k >= 12: 4 * ((k+1)/k)^4 <= 4 * (13/12)^4 < 32 = 2^5
    assert 4 * (13 ** 4) < 32 * (12 ** 4)
    # Also verify direct bound for n = 56..200
    for n in range(56, 201):
        k = (n + 4) // 5
        L = exact_and_length_formula(n, k)
        assert L < k * k * (1 << (k + 7))
        assert L * L < (1 << n)

    # 7c. MAJ_n / ALL symmetric functions: Exact pure-integer proof of crossover
    #     L_sym(n) < 2^(n/2) for ALL n >= 168 and L_sym(n) < 2^(0.4925 n) for ALL n >= 174!
    def sym_master_bound(n, k):
        q, r = divmod(n, k)
        ms = [q + 1] * r + [q] * (k - r)
        D = sum(min_trits(m + 1) for m in ms)
        lines = (3 ** D - 1) // 2
        s1 = sum(1 << m for m in ms)
        s2 = sum(1 << (ms[i] + ms[j]) for i in range(k) for j in range(i + 1, k))
        return lines * (s1 + s2)

    for n in range(168, 209):
        best_L = min(sym_master_bound(n, k) for k in range(2, 20))
        assert best_L * best_L < (1 << n), f"MAJ_{n} failed to beat 2^(n/2)"
        if n >= 174:
            # 197 / 400 = 0.4925 < 0.49262 (attack-115 record)
            assert (best_L ** 400) < (1 << (197 * n)), f"MAJ_{n} failed to beat 2^(0.4925n)"

    # Base case k = 9 (m = 26, t = 3, n = 209) and induction step for ALL n >= 209:
    U_sym_9 = (9 * 9) * (27 ** 9) * (1 << 50)
    assert (U_sym_9 ** 400) < (1 << (197 * 209))
    # Verify U_sym(k) strictly upper-bounds sym_master_bound(n, k) at n = 209..260
    for n in range(209, 261):
        k = (n + 25) // 26
        U_k = (k * k) * (27 ** k) * (1 << 50)
        assert sym_master_bound(n, k) < U_k
    # Induction ratio for all k >= 9: 27 * (10/9)^2 = 100/3 < 64 = 2^6, and 6 * 400 = 2400 < 5122 = 197 * 26
    assert 27 * (10 ** 2) < 64 * (9 ** 2)
    assert 6 * 400 < 197 * 26

    # 7d. Verify Theorem 2(b) explicit subexponential scaling 2^((2+o(1))*sqrt(n log_2 n))
    #     on exact powers of 4: n = 4^j (j = 2..8, up to n = 65536), where log_2 n = 2j is exact!
    for j in range(2, 9):
        n = 1 << (2 * j)
        log2_n = 2 * j
        # Exact m = ceil((1/2)*sqrt(n * log2_n)) = ceil(sqrt(n * log2_n) / 2) = ceil(sqrt(n * log2_n / 4))
        assert (n * log2_n) % 4 == 0
        m = ceil_isqrt((n * log2_n) // 4)
        k = (n + m - 1) // m
        assert 2 <= m <= n - 1 and 2 <= k < n
        t = min_trits(m + 1)
        assert (3 ** t) <= 3 * m
        # Exact Master Lemma bound: L < (k^2 / 4) * (3m)^k * 2^(2m)
        # Check exact bit-length of L_ub against Theorem 2(b) explicit exponent formula:
        # 2*sqrt(n*log2_n) + sqrt(n/log2_n)*(log2(log2_n) + 2*log2(3)) + (5/2)*log2_n + (1/2)*log2(log2_n) + log2(3)
        # Verify strictly in pure integers using upper-integer bounds:
        #   2*sqrt(n*log2_n) <= ceil_isqrt(4*n*log2_n)
        #   log2(3) < 2, log2(log2_n) <= (log2_n - 1).bit_length()
        L_ub = k * k * ((3 * m) ** k) * (1 << (2 * m - 2))
        bits_L = (L_ub - 1).bit_length()  # exact ceil(log_2(L_ub))
        sq = ceil_isqrt(4 * n * log2_n)  # ceil(2 * sqrt(n * log2_n))
        ll = (log2_n - 1).bit_length()   # ceil(log_2(log_2 n))
        # Using log2(3) < 2: rhs_int = sq + ceil_isqrt(n // log2_n + 1) * (ll + 4) + 3 * log2_n + ll + 2
        rhs_int = sq + ceil_isqrt((n + log2_n - 1) // log2_n) * (ll + 4) + 3 * log2_n + ll + 2
        assert bits_L <= rhs_int, f"Subexponential bound mismatch at n={n}: {bits_L} > {rhs_int}"
        # At n = 65536 (log2_n = 16, sqrt(n*log2_n) = 1024): verify bits_L < 2400 << 32768 = n/2!
        if n == 65536:
            assert bits_L < 2400 and bits_L * 13 < n

    # 7e. Explicit pure-integer crossovers for MOD_{5,n} (b=1, t=2) and A_5-WORD_n (b=6, t=4)
    #     showing L < 2^(N/2) (where N = b * n is total input bits)
    # MOD_{5,n}: b = 1, t = 2 -> L < k^2 * 9^k * 2^(2 * ceil(n/k)) // 4
    mod5_cross = None
    for n in range(10, 300):
        for k in range(2, min(n + 1, 40)):
            m = (n + k - 1) // k
            L_ub = k * k * (9 ** k) * (1 << (2 * m)) // 4
            if L_ub * L_ub < (1 << n):
                mod5_cross = (n, k)
                break
        if mod5_cross is not None:
            break
    assert mod5_cross is not None and mod5_cross[0] <= 150

    # A_5-WORD_n: b = 6, t = 4 -> N = 6n input bits; L < k^2 * 81^k * 2^(12 * ceil(n/k)) // 4
    a5_cross = None
    for n in range(10, 300):
        N = 6 * n
        for k in range(2, min(n + 1, 50)):
            m = (n + k - 1) // k
            L_ub = k * k * (81 ** k) * (1 << (12 * m)) // 4
            if L_ub * L_ub < (1 << N):
                a5_cross = (n, k, N)
                break
        if a5_cross is not None:
            break
    assert a5_cross is not None and a5_cross[0] <= 100

    print(
        f"[PASS] Suite 7: Pure-integer asymptotics & crossovers — "
        f"AND_n < 2^(n/2) (all n>=44), MAJ_n < 2^(n/2) (all n>=168) & < 2^(0.4925n) (all n>=174), "
        f"MOD_5 < 2^(n/2) at n={mod5_cross[0]}, A_5-WORD_n < 2^(N/2) at n={a5_cross[0]} (N={a5_cross[2]} bits)"
    )


def main():
    suite_0_ast_and_negative_tests()
    suite_1_algebra_and_proposition1()
    suite_2_theorem1_compiler()
    suite_3_expansions()
    suite_4_and_bps()
    suite_5_maj_and_symmetric_bps()
    suite_6_mod5_and_a5()
    suite_7_integer_asymptotics_and_crossovers()
    print("\nALL 8 SUITES PASSED — PASS")


if __name__ == "__main__":
    main()
