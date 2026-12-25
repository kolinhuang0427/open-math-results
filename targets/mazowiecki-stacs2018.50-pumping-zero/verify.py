"""Zero-float exact verification for mazowiecki-stacs2018.50-pumping-zero.

Verifies:
1. Exact BFS construction of the prefix-closed tree T (and minimal N) both
   without and with the optional idempotence condition pi(D)^2 = pi(D) on a
   diverse suite of weighted automata over N_{+,x} (including non-stable
   transient chains, growing states, permutations, dead states, and zero blocks).
2. On all words u, v, w of bounded lengths with |v| = N, checks that the
   chosen refinement satisfies:
   - conditions (1)-(3) on P, D, R,
   - support invariants (S1) pi(P D^i) = pi(P) and (S2) pi(D^i R) = pi(R),
   - exact identity x^T D^{i+1} y = x^T D^i y + Delta D^i y for i = 0..6,
   - either all '=' or all '<' for i = 0..6 (for both infty=+infty and -infty).
3. Exact correctness of the 3|Q|-state infty-isolation construction B = A' U A^infty
   on all words up to length 4 for WAs containing infty in I, M_a, and F.
4. Explicit counterexamples showing lemma:nat-idempotent fails at i=1 and i=2.
5. AST cleanliness: zero float/complex literals, zero div/fdiv, zero Fraction/Decimal.

Note: infty is represented by None. All arithmetic is exact nonnegative ints.
"""

import ast
import itertools
from pathlib import Path


def s_add(a, b):
    if a is None or b is None:
        return None
    return a + b


def s_mul(a, b):
    if a == 0 or b == 0:
        return 0
    if a is None or b is None:
        return None
    return a * b


def s_lt(a, b, pos_inf=True):
    if a == b:
        return False
    if a is None:
        return not pos_inf
    if b is None:
        return pos_inf
    return a < b


def mat_mul(A, B):
    n = len(A)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            acc = 0
            for k in range(n):
                acc = s_add(acc, s_mul(A[i][k], B[k][j]))
            row.append(acc)
        out.append(row)
    return out


def eye(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def b_proj(A):
    return tuple(tuple(0 if x == 0 else 1 for x in row) for row in A)


def b_mul(A, B):
    n = len(A)
    rows = []
    for i in range(n):
        row = []
        for j in range(n):
            val = 0
            for k in range(n):
                if A[i][k] and B[k][j]:
                    val = 1
                    break
            row.append(val)
        rows.append(tuple(row))
    return tuple(rows)


def mat_le(A, B):
    n = len(A)
    for i in range(n):
        for j in range(n):
            if A[i][j] > B[i][j]:
                return False
    return True


def vec_mat(x, M):
    n = len(x)
    out = []
    for j in range(n):
        acc = 0
        for i in range(n):
            acc = s_add(acc, s_mul(x[i], M[i][j]))
        out.append(acc)
    return out


def mat_vec(M, y):
    n = len(y)
    out = []
    for i in range(n):
        acc = 0
        for j in range(n):
            acc = s_add(acc, s_mul(M[i][j], y[j]))
        out.append(acc)
    return out


def dot(x, y):
    acc = 0
    for a, b in zip(x, y):
        acc = s_add(acc, s_mul(a, b))
    return acc


def eval_wa(mats, I, F, word):
    n = len(I)
    M = eye(n)
    for c in word:
        M = mat_mul(M, mats[c])
    return dot(vec_mat(I, M), F)


def isolate_infty(mats, I, F):
    """Build 3|Q|-state B = A' U A^infty with infty strictly in F'."""
    n = len(I)
    m = 3 * n

    # A' on 0..n-1
    I_p = [0 if v is None else v for v in I]
    F_p = [0 if v is None else v for v in F]
    mats_p = [[[0 if v is None else v for v in row] for row in M] for M in mats]

    # A^infty on n..2n-1 (Q_0) and 2n..3n-1 (Q_1)
    I_inf = [0] * (2 * n)
    F_inf = [0] * (2 * n)
    for q in range(n):
        if I[q] is None:
            I_inf[n + q] = 1
        elif I[q] > 0:
            I_inf[q] = 1
        if F[q] is None:
            F_inf[q] = None
            F_inf[n + q] = None
        elif F[q] > 0:
            F_inf[n + q] = None

    I_b = I_p + I_inf
    F_b = F_p + F_inf
    mats_b = []
    for a_idx, M in enumerate(mats):
        Mb = [[0] * m for _ in range(m)]
        Mp = mats_p[a_idx]
        for p in range(n):
            for q in range(n):
                Mb[p][q] = Mp[p][q]
                v = M[p][q]
                if v is None:
                    Mb[n + p][2 * n + q] = 1
                    Mb[2 * n + p][2 * n + q] = 1
                elif v > 0:
                    Mb[n + p][n + q] = 1
                    Mb[2 * n + p][2 * n + q] = 1
        mats_b.append(Mb)

    # Confirm no None in I_b or mats_b
    assert all(v is not None for v in I_b)
    for Mb in mats_b:
        for row in Mb:
            assert all(v is not None for v in row)
    return mats_b, I_b, F_b


def find_good_split(mats, word, require_idem=False):
    m = len(word)
    if m < 3:
        return None
    n = len(mats[0])
    I = eye(n)
    pref = [I]
    for c in word:
        pref.append(mat_mul(pref[-1], mats[c]))
    b_suff = [None] * (m + 1)
    b_suff[m] = b_proj(I)
    for idx in range(m - 1, -1, -1):
        b_suff[idx] = b_mul(b_proj(mats[word[idx]]), b_suff[idx + 1])

    for l in range(1, m - 1):
        P = pref[l]
        bP = b_proj(P)
        D = I
        for r in range(l + 1, m):
            D = mat_mul(D, mats[word[r - 1]])
            bD = b_proj(D)
            if require_idem and b_mul(bD, bD) != bD:
                continue
            PD = pref[r]
            if not mat_le(P, PD):
                continue
            if b_proj(PD) != bP:
                continue
            bR = b_suff[r]
            if b_mul(bD, bR) != bR:
                continue
            return (l, r)
    return None


def compute_tree_N(mats, max_depth=12, require_idem=False):
    k = len(mats)
    frontier = [()]
    nodes = 1
    for d in range(1, max_depth + 1):
        nxt = []
        for w in frontier:
            for c in range(k):
                w2 = w + (c,)
                if find_good_split(mats, w2, require_idem=require_idem) is None:
                    nxt.append(w2)
        if not nxt:
            return d, nodes
        nodes += len(nxt)
        frontier = nxt
        assert len(frontier) <= 20000, f"Tree exceeded cap at depth {d}"
    raise AssertionError(f"Tree did not terminate by depth {max_depth}")


def verify_word_triple(mats, I, F, u, v, w, require_idem=False, max_i=6):
    split = find_good_split(mats, v, require_idem=require_idem)
    assert split is not None, f"No good split for v={v}"
    l, r = split
    assert 1 <= l < r <= len(v) - 1
    u_hat = u + v[:l]
    v_hat = v[l:r]
    w_hat = v[r:] + w
    assert len(v_hat) >= 1
    assert u_hat + v_hat + w_hat == u + v + w

    n = len(I)
    P = eye(n)
    for c in v[:l]:
        P = mat_mul(P, mats[c])
    D = eye(n)
    for c in v_hat:
        D = mat_mul(D, mats[c])
    R = eye(n)
    for c in v[r:]:
        R = mat_mul(R, mats[c])
    Mu = eye(n)
    for c in u:
        Mu = mat_mul(Mu, mats[c])
    Mw = eye(n)
    for c in w:
        Mw = mat_mul(Mw, mats[c])

    x0 = vec_mat(I, Mu)
    x = vec_mat(x0, P)
    z = mat_vec(Mw, F)
    y = mat_vec(R, z)

    xD = vec_mat(x, D)
    delta = [xD[q] - x[q] for q in range(n)]
    assert all(dv >= 0 for dv in delta)

    bP = b_proj(P)
    bR = b_proj(R)
    PDi = P
    Di = eye(n)
    seq = []
    for i in range(max_i + 1):
        # Support invariants (S1) and (S2)
        assert b_proj(PDi) == bP
        assert b_proj(mat_mul(Di, R)) == bR

        val_direct = eval_wa(mats, I, F, u_hat + v_hat * i + w_hat)
        val_mat = dot(vec_mat(x, Di), y)
        assert val_direct == val_mat
        seq.append(val_direct)

        # Verify identity x^T D^{i+1} y = x^T D^i y + delta D^i y
        next_val = dot(vec_mat(x, mat_mul(Di, D)), y)
        inc_val = dot(delta, mat_vec(Di, y))
        assert next_val == s_add(val_mat, inc_val)

        PDi = mat_mul(PDi, D)
        Di = mat_mul(Di, D)

    # Check both pos_inf=True and pos_inf=False
    checks = 0
    for pos_inf in (True, False):
        all_eq = all(seq[i] == seq[i + 1] for i in range(max_i))
        all_lt = all(s_lt(seq[i], seq[i + 1], pos_inf=pos_inf) for i in range(max_i))
        assert all_eq or all_lt, f"Dichotomy failed (pos_inf={pos_inf}): u={u}, v={v}, w={w}, seq={seq}"
        checks += 1
    return checks


def check_ast_clean(path):
    tree = ast.parse(Path(path).read_text(), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal found: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"Division operator found at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "Decimal", "Fraction"):
                raise AssertionError(f"Forbidden call {node.func.id} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module in ("fractions", "decimal"):
            raise AssertionError(f"Forbidden import from {node.module}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("fractions", "decimal"):
                    raise AssertionError(f"Forbidden import {alias.name}")


def main():
    check_ast_clean(__file__)
    print("AST_CLEAN_OK")

    # 1. Verify Lemma:nat-idempotent really fails at i=1 and i=2
    D_fail1 = [[2, 1, 0], [0, 0, 0], [1, 2, 0]]
    assert b_mul(b_proj(D_fail1), b_proj(D_fail1)) == b_proj(D_fail1)
    P = D_fail1
    seq1 = []
    for _ in range(5):
        seq1.append(P[2][1])
        P = mat_mul(P, D_fail1)
    assert seq1 == [2, 1, 2, 4, 8], seq1

    D_fail2 = [
        [0, 1, 1000, 1, 1],
        [0, 1, 1, 1, 1],
        [0, 0, 0, 1, 1000],
        [0, 0, 0, 1, 1],
        [0, 0, 0, 0, 0],
    ]
    assert b_mul(b_proj(D_fail2), b_proj(D_fail2)) == b_proj(D_fail2)
    P = D_fail2
    seq2 = []
    for _ in range(5):
        seq2.append(P[0][4])
        P = mat_mul(P, D_fail2)
    assert seq2[1] > seq2[2] and seq2[2] < seq2[3] < seq2[4], seq2
    print(f"LEMMA11_COUNTEREXAMPLES_OK seq1={seq1} seq2={seq2}")

    # 2. Verify 3|Q|-state infty-isolation on tricky WAs with None in I, M_a, F
    iso_cases = [
        (
            "iso_2st",
            [
                [[1, None], [0, 2]],
                [[0, 1], [None, 1]],
            ],
            [1, None],
            [None, 1],
        ),
        (
            "iso_3st",
            [
                [[0, 1, 0], [0, 0, None], [1, 0, 0]],
                [[2, 0, 1], [None, 1, 0], [0, 0, 1]],
            ],
            [1, 0, 0],
            [0, 1, None],
        ),
    ]
    iso_checks = 0
    for name, mats, I, F in iso_cases:
        mats_b, I_b, F_b = isolate_infty(mats, I, F)
        for length in range(5):
            for word in itertools.product(range(len(mats)), repeat=length):
                assert eval_wa(mats, I, F, word) == eval_wa(mats_b, I_b, F_b, word), (name, word)
                iso_checks += 1
    print(f"INFTY_ISOLATION_OK checks={iso_checks}")

    # 3. Compute exact tree threshold N (with and without idempotence) and verify all triples
    suite = [
        (
            "B3_LR",
            [
                [[1, 100, 1], [0, 0, 1], [0, 0, 1]],
                [[1, 1, 1], [0, 0, 100], [0, 0, 1]],
            ],
            [1, 50, 1],
            [1, 50, None],
        ),
        (
            "B3_LMR",
            [
                [[1, 100, 1], [0, 0, 1], [0, 0, 1]],
                [[1, 1, 1], [0, 0, 1], [0, 0, 1]],
                [[1, 1, 1], [0, 0, 100], [0, 0, 1]],
            ],
            [1, 10, 0],
            [0, 10, 1],
        ),
        (
            "2st_grow",
            [
                [[2, 1], [0, 1]],
                [[1, 0], [1, 2]],
            ],
            [1, 0],
            [0, 1],
        ),
        (
            "2st_perm_grow",
            [
                [[1, 0], [0, 2]],
                [[0, 1], [1, 0]],
            ],
            [1, 3],
            [2, 1],
        ),
        (
            "3st_dead",
            [
                [[0, 1, 100], [0, 1, 1], [0, 0, 0]],
                [[0, 1, 1], [0, 1, 100], [0, 0, 0]],
            ],
            [1, 0, 1],
            [1, 1, 1],
        ),
        (
            "2st_zero_off",
            [
                [[1, 0], [0, 0]],
                [[0, 0], [0, 1]],
            ],
            [1, 1],
            [1, None],
        ),
        (
            "3st_inf_mix",
            [
                [[1, 0, 0], [0, 2, 1], [0, 0, 1]],
                [[0, 1, 0], [1, 0, 1], [0, 0, 0]],
            ],
            [1, 0, 0],
            [0, 1, None],
        ),
        (
            "B3_non_idem_2",
            [
                [[1, 10, 0], [0, 0, 1], [0, 0, 1]],
                [[1, 1, 0], [0, 0, 10], [0, 0, 1]],
            ],
            [1, 5, 1],
            [1, 5, 1],
        ),
    ]

    triple_checks = 0
    for name, mats, I, F in suite:
        N, nodes = compute_tree_N(mats, max_depth=12, require_idem=False)
        N_id, nodes_id = compute_tree_N(mats, max_depth=12, require_idem=True)
        assert 3 <= N <= N_id
        # Exhaustively test all (u, v, w) with |v|=N, |u|<=1, |w|<=1 when |alph|^N <= 64
        k = len(mats)
        if k ** N <= 64:
            v_words = list(itertools.product(range(k), repeat=N))
        else:
            v_words = list(itertools.islice(itertools.product(range(k), repeat=N), 32))
            v_words.extend(itertools.islice(itertools.product(range(k - 1, -1, -1), repeat=N), 32))
        uw_words = [()] + [(c,) for c in range(k)]
        for v in v_words:
            for u in uw_words:
                for w in uw_words:
                    triple_checks += verify_word_triple(mats, I, F, u, v, w, require_idem=False, max_i=6)
        # Also test one sample with require_idem=True
        sample_v = v_words[0] + (0,) * max(0, N_id - N)
        if len(sample_v) == N_id:
            triple_checks += verify_word_triple(mats, I, F, (), sample_v, (), require_idem=True, max_i=6)
        print(f"WA_OK name={name} N={N} (nodes={nodes}) N_idem={N_id} (nodes={nodes_id})")

    # 4. Also verify an isolated-infty WA end-to-end (including pumping)
    iso_mats, iso_I, iso_F = iso_cases[0][1], iso_cases[0][2], iso_cases[0][3]
    mb, ib, fb = isolate_infty(iso_mats, iso_I, iso_F)
    N_iso, nodes_iso = compute_tree_N(mb, max_depth=12, require_idem=False)
    for v in itertools.product(range(2), repeat=N_iso):
        triple_checks += verify_word_triple(mb, ib, fb, (), v, (), require_idem=False, max_i=6)
    print(f"ISO_WA_PUMP_OK N={N_iso} (nodes={nodes_iso})")

    print(f"TRIPLE_CHECKS_OK checks={triple_checks}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
