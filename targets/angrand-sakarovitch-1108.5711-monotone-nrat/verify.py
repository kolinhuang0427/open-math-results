#!/usr/bin/env python3
"""Self-contained pure-stdlib exact verifier for angrand-sakarovitch-1108.5711-monotone-nrat.

Verifies the constructive many-one reduction from Post's Correspondence Problem
(PCP) over {0,1}+ to deciding whether an N-rational series f : {0,1}* -> N
(with full support {0,1}*) is monotone increasing in radix (shortlex) order
for 0 < 1, refuting Conjecture 7 of arXiv:1108.5711v1 (Angrand & Sakarovitch,
2010/2011) simultaneously for both weak (<=) and strict (<) monotonicity.

Strict L15 compliance: pure stdlib only; no floats; no /, //, %, **, <<, >>, &, |, ^, ~.
"""

import ast
import pathlib
import sys


BANNED_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitAnd,
    ast.BitOr,
    ast.BitXor,
)
BANNED_UNARYOPS = (ast.Invert,)
BANNED_IMPORTS = frozenset(
    ("math", "fractions", "decimal", "random", "numpy", "scipy", "sympy")
)


def ast_audit() -> int:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float constant forbidden: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError(f"banned binop: {type(node.op).__name__}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError(f"banned augassign: {type(node.op).__name__}")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, BANNED_UNARYOPS):
            raise AssertionError("banned unary invert")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in BANNED_IMPORTS:
                    raise AssertionError(f"banned import: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module is not None:
            if node.module.split(".")[0] in BANNED_IMPORTS:
                raise AssertionError(f"banned import-from: {node.module}")
    return nodes


def pow_nat(base: int, exp: int) -> int:
    acc = 1
    for _ in range(exp):
        acc = acc * base
    return acc


def val3(word: str) -> int:
    """Bijective base-3 encoding of {0,1}* using digits {1,2} (val3('')=0)."""
    acc = 0
    for ch in word:
        if ch == "0":
            acc = 3 * acc + 1
        elif ch == "1":
            acc = 3 * acc + 2
        else:
            raise AssertionError(f"bad symbol: {ch!r}")
    return acc


def rad2(word: str) -> int:
    """Radix (shortlex) rank of word in {0,1}* with 0 < 1 (rad2('')=0)."""
    acc = 0
    for ch in word:
        if ch == "0":
            acc = 2 * acc + 1
        elif ch == "1":
            acc = 2 * acc + 2
        else:
            raise AssertionError(f"bad symbol: {ch!r}")
    return acc


def zero_mat(d: int):
    return [[0 for _ in range(d)] for _ in range(d)]


def check_n_wfa(wfa):
    lam, mats, gam = wfa
    d = len(lam)
    assert len(gam) == d
    for x in lam:
        assert isinstance(x, int) and x >= 0
    for x in gam:
        assert isinstance(x, int) and x >= 0
    for a in ("0", "1"):
        m = mats[a]
        assert len(m) == d
        for row in m:
            assert len(row) == d
            for x in row:
                assert isinstance(x, int) and x >= 0


def eval_wfa(wfa, word: str) -> int:
    lam, mats, gam = wfa
    vec = list(lam)
    d = len(vec)
    for ch in word:
        m = mats[ch]
        nxt = [0 for _ in range(d)]
        for i in range(d):
            vi = vec[i]
            if vi != 0:
                row = m[i]
                for j in range(d):
                    nxt[j] += vi * row[j]
        vec = nxt
    total = 0
    for i in range(d):
        total += vec[i] * gam[i]
    return total


def direct_sum_wfa(w1, w2):
    l1, m1, g1 = w1
    l2, m2, g2 = w2
    d1, d2 = len(l1), len(l2)
    lam = list(l1) + list(l2)
    gam = list(g1) + list(g2)
    mats = {}
    for a in ("0", "1"):
        m = zero_mat(d1 + d2)
        for i in range(d1):
            for j in range(d1):
                m[i][j] = m1[a][i][j]
        for i in range(d2):
            for j in range(d2):
                m[d1 + i][d1 + j] = m2[a][i][j]
        mats[a] = m
    return (lam, mats, gam)


def append_letter_wfa(wfa, letter: str):
    """Construct N-WFA for the right-concatenation h * letter."""
    lam, mats, gam = wfa
    d = len(lam)
    new_lam = list(lam) + [0]
    new_gam = [0 for _ in range(d)] + [1]
    new_mats = {}
    for a in ("0", "1"):
        m = zero_mat(d + 1)
        for i in range(d):
            for j in range(d):
                m[i][j] = mats[a][i][j]
            if a == letter:
                m[i][d] = gam[i]
        new_mats[a] = m
    return (new_lam, new_mats, new_gam)


def build_s_and_t_wfas(pairs):
    """Build N-WFAs for s(w)=4UV+1_L and t(w)=2U^2+2V^2+1_{L^c} over L=({1^i 0 : 1<=i<=k})^+."""
    k = len(pairs)
    assert k >= 1
    for u, v in pairs:
        assert len(u) >= 1 and len(v) >= 1
        val3(u)
        val3(v)

    # DFA states for L: 0=q_init, 1=q_acc, 2..k+1 = q_1..q_k.
    n_q = k + 2
    d6 = 6 * n_q
    m6_0 = zero_mat(d6)
    m6_1 = zero_mat(d6)

    def put_block(mat, src_q, dst_q, blk):
        r0 = 6 * src_q
        c0 = 6 * dst_q
        for r in range(6):
            for c in range(6):
                mat[r0 + r][c0 + c] = blk[r][c]

    eye6 = [[1 if r == c else 0 for c in range(6)] for r in range(6)]
    # On '1': q_init -> q_1, q_acc -> q_1, q_r -> q_{r+1} (1 <= r <= k-1)
    put_block(m6_1, 0, 2, eye6)
    put_block(m6_1, 1, 2, eye6)
    for r in range(1, k):
        put_block(m6_1, 1 + r, 2 + r, eye6)

    # On '0': q_i -> q_acc with affine update for (U^2, V^2, UV, U, V, 1)
    for idx, (u, v) in enumerate(pairs):
        a = pow_nat(3, len(u))
        b = pow_nat(3, len(v))
        c = val3(u)
        d = val3(v)
        blk = [
            [a * a, 0, 0, 0, 0, 0],
            [0, b * b, 0, 0, 0, 0],
            [0, 0, a * b, 0, 0, 0],
            [2 * a * c, 0, a * d, a, 0, 0],
            [0, 2 * b * d, b * c, 0, b, 0],
            [c * c, d * d, c * d, c, d, 1],
        ]
        put_block(m6_0, 2 + idx, 1, blk)

    lam6 = [0 for _ in range(d6)]
    lam6[5] = 1  # (0, 0, 0, 0, 0, 1) at q_init
    gam_s = [0 for _ in range(d6)]
    gam_s[6 + 2] = 4
    gam_s[6 + 5] = 1  # 4*U*V + 1_L at q_acc
    gam_tl = [0 for _ in range(d6)]
    gam_tl[6 + 0] = 2
    gam_tl[6 + 1] = 2  # 2*U^2 + 2*V^2 at q_acc

    wfa_s = (lam6, {"0": m6_0, "1": m6_1}, gam_s)
    wfa_tl = (lam6, {"0": m6_0, "1": m6_1}, gam_tl)

    # Complete DFA for 1_{L^c}: states 0=q_init, 1=q_acc, 2..k+1=q_1..q_k, k+2=q_dead.
    n_c = k + 3
    dead = k + 2
    mc_0 = zero_mat(n_c)
    mc_1 = zero_mat(n_c)
    # On '1'
    mc_1[0][2] = 1
    mc_1[1][2] = 1
    for r in range(1, k):
        mc_1[1 + r][2 + r] = 1
    mc_1[1 + k][dead] = 1
    mc_1[dead][dead] = 1
    # On '0'
    mc_0[0][dead] = 1
    mc_0[1][dead] = 1
    for i in range(1, k + 1):
        mc_0[1 + i][1] = 1
    mc_0[dead][dead] = 1

    lam_c = [1 if q == 0 else 0 for q in range(n_c)]
    gam_c = [0 if q == 1 else 1 for q in range(n_c)]
    wfa_lc = (lam_c, {"0": mc_0, "1": mc_1}, gam_c)

    wfa_t = direct_sum_wfa(wfa_tl, wfa_lc)
    return wfa_s, wfa_t


def build_pcp_monotone_wfa(pairs):
    """Build the single N-WFA f : {0,1}* -> N for PCP instance pairs."""
    max_len = 1
    for u, v in pairs:
        if len(u) > max_len:
            max_len = len(u)
        if len(v) > max_len:
            max_len = len(v)
    base = pow_nat(9, max_len)
    assert base >= 9

    # g(w) = 2 * B^{|w|+1} * (rad2(w) + 1)
    wfa_g = (
        [0, 2 * base],
        {
            "0": [[2 * base, 0], [base, base]],
            "1": [[2 * base, 0], [2 * base, base]],
        },
        [1, 1],
    )
    wfa_s, wfa_t = build_s_and_t_wfas(pairs)
    wfa_all = ([1], {"0": [[1]], "1": [[1]]}, [1])
    wfa_0 = append_letter_wfa(direct_sum_wfa(wfa_g, wfa_s), "0")
    wfa_1 = append_letter_wfa(direct_sum_wfa(wfa_g, wfa_t), "1")
    wfa_f = direct_sum_wfa(wfa_all, direct_sum_wfa(wfa_0, wfa_1))
    for w in (wfa_g, wfa_s, wfa_t, wfa_all, wfa_0, wfa_1, wfa_f):
        check_n_wfa(w)
    return wfa_f, wfa_g, wfa_s, wfa_t, base


def decode_L(pairs, word: str):
    """If word in L = ({1^i 0 : 1<=i<=k})^+, return (U_str, V_str), else None."""
    if not word:
        return None
    k = len(pairs)
    us = []
    vs = []
    ones = 0
    for ch in word:
        if ch == "1":
            ones += 1
            if ones > k:
                return None
        elif ch == "0":
            if ones == 0:
                return None
            u, v = pairs[ones - 1]
            us.append(u)
            vs.append(v)
            ones = 0
        else:
            raise AssertionError(f"bad char: {ch!r}")
    if ones != 0:
        return None
    return ("".join(us), "".join(vs))


def radix_words(max_len: int):
    """Return all words in {0,1}* of length <= max_len in exact radix order (0 < 1)."""
    out = [""]
    cur = [""]
    for _ in range(max_len):
        nxt = []
        for w in cur:
            nxt.append(w + "0")
            nxt.append(w + "1")
        out.extend(nxt)
        cur = nxt
    return out


def verify_instance(name: str, pairs, max_w_len: int, expect_solution_word):
    wfa_f, wfa_g, wfa_s, wfa_t, base = build_pcp_monotone_wfa(pairs)
    words = radix_words(max_w_len)
    f_vals = []
    prev_f = None
    neg_pairs = []
    for w in words:
        # Check exact closed forms for g, s, t.
        gw = eval_wfa(wfa_g, w)
        expected_g = 2 * pow_nat(base, len(w) + 1) * (rad2(w) + 1)
        assert gw == expected_g, f"{name}: g({w!r}) mismatch"

        sw = eval_wfa(wfa_s, w)
        tw = eval_wfa(wfa_t, w)
        bound = 4 * pow_nat(base, len(w))
        assert 0 <= sw <= bound and 0 <= tw <= bound

        dec = decode_L(pairs, w)
        if dec is None:
            assert tw - sw == 1, f"{name}: outside L diff != 1 at {w!r}"
        else:
            u_str, v_str = dec
            uv = val3(u_str)
            vv = val3(v_str)
            assert sw == 4 * uv * vv + 1
            assert tw == 2 * uv * uv + 2 * vv * vv
            diff = uv - vv
            assert tw - sw == 2 * diff * diff - 1
            if u_str == v_str:
                assert tw - sw == -1
            else:
                assert tw - sw >= 1

        if w == "":
            fw = eval_wfa(wfa_f, w)
            assert fw == 1
            prev_f = fw
            f_vals.append(fw)

        if len(w) < max_w_len:
            pass

    # Check consecutive radix order on all words of length <= max_w_len + 1.
    full_words = radix_words(max_w_len + 1)
    prev_w = None
    prev_v = None
    for idx, x in enumerate(full_words):
        fx = eval_wfa(wfa_f, x)
        assert fx >= 1, f"{name}: support missing {x!r}"
        if x == "":
            assert fx == 1
        else:
            pref = x[:-1]
            last = x[-1]
            expected_fx = 1 + eval_wfa(wfa_g, pref) + eval_wfa(wfa_s if last == "0" else wfa_t, pref)
            assert fx == expected_fx, f"{name}: f({x!r}) mismatch"
        if prev_v is not None:
            if fx <= prev_v:
                assert prev_w.endswith("0") and x.endswith("1") and prev_w[:-1] == x[:-1]
                assert prev_v - fx == 1
                neg_pairs.append((prev_w, x))
            else:
                assert fx > prev_v
        prev_w = x
        prev_v = fx

    if expect_solution_word is None:
        assert neg_pairs == [], f"{name}: unexpected drop {neg_pairs}"
    else:
        target_pair = (expect_solution_word + "0", expect_solution_word + "1")
        assert target_pair in neg_pairs, f"{name}: missing drop {target_pair} in {neg_pairs}"
    return len(wfa_f[0]), len(full_words), len(neg_pairs)


def verify_base_bound_small():
    # Double-check val3(x) <= 3^|x| - 1 for all binary words up to length 6.
    for w in radix_words(6):
        v = val3(w)
        assert 0 <= v <= pow_nat(3, len(w)) - 1


def main() -> int:
    nodes = ast_audit()
    verify_base_bound_small()
    # Instance 1 (YES): u1=0, v1=00; u2=01, v2=1 -> u1 u2 = 001 = v1 v2 at w* = 10 110.
    dim1, words1, drops1 = verify_instance(
        "YES_k2",
        (("0", "00"), ("01", "1")),
        max_w_len=5,
        expect_solution_word="10110",
    )
    # Instance 2 (NO): u1=0, v1=1; u2=10, v2=01 (every pair starts with a different letter).
    dim2, words2, drops2 = verify_instance(
        "NO_k2",
        (("0", "1"), ("10", "01")),
        max_w_len=5,
        expect_solution_word=None,
    )
    # Instance 3 (YES, k=3): u1=1, v1=11; u2=0, v2=00; u3=10, v3=0 -> u1 u3? no, u1=1,u2=01,u3=10; v1=10,v2=1,v3=01 -> 1 01? 101 vs 101!
    dim3, words3, drops3 = verify_instance(
        "YES_k3",
        (("1", "10"), ("01", "1"), ("10", "01")),
        max_w_len=5,
        expect_solution_word="10110",
    )
    print(
        f"ALL_CHECKS_PASSED AST_NODES={nodes} "
        f"YES_K2_DIM={dim1} YES_K2_WORDS={words1} YES_K2_DROPS={drops1} "
        f"NO_K2_DIM={dim2} NO_K2_WORDS={words2} NO_K2_DROPS={drops2} "
        f"YES_K3_DIM={dim3} YES_K3_WORDS={words3} YES_K3_DROPS={drops3}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
