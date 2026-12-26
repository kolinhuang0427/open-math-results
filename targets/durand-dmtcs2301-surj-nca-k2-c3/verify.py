r"""Zero-float exact verification for Durand-Formenti-Grange-Roka (DMTCS 2003,
AB(DMCS), pp. 129-140, doi:10.46298/dmtcs.2301), Section 5 (p. 138):
explicit 4-state, radius-6, 1D bijective (hence surjective) number-conserving
cellular automaton A = I_{1,2} o I_{2,1} in K_2 cap C_3.

Disclosed integer primitives: exact-integer `%` is used solely for periodic
ring wrap-around indexing `(i + k) % n` in finite-ring checks, and
`divmod(tmp, 4)` is used for base-4 digit unpacking of ring/window codes.

Checks performed:
1. ast_self_audit(): pure-integer AST check (allowlist {"ast", "sys"}; no
   Div/FloorDiv/Pow in BinOp or AugAssign; no float/complex constants checked
   via type(node.value).__name__; no forbidden calls/names/attributes incl.
   round).
2. Lemma 1 (mutual exclusivity): exhaustively verifies on all 4^7 = 16,384
   length-7 windows that L_{a,b}(0) and R_{a,b}(0) never both hold, and that
   T_{a,b}(0) and T_{a,b}(-1) never both hold, for (a,b) in {(2,1), (1,2)}.
3. Lemmas 2 & 3 (involution, bijectivity, skeleton invariance, multiset & sum
   conservation): exhaustively verifies I_{2,1}, I_{1,2}, and A = I_{1,2} o
   I_{2,1} (with inverse I_{2,1} o I_{1,2}) on ALL periodic rings of length
   n = 1..8 (87,380 total configurations), plus verifies A(0^Z) = 0^Z.
4. Lemma 4 (C_3 growth): verifies A^t(c^{(0)}) == c^{(t)} for t = 0..25 on a
   finite window / ring of length 80, confirming support length 2t + 6.
5. Lemma 5 (K_2): verifies blocking word V = 3^13 stays fixed and blocks all
   information flow across [-6, 6] for t = 0..10 on multiple adversarial pairs
   differing outside [-6, inf), verifies single-glider sensitivity at 0^Z for
   m = 1..15 (A^m(y)_0 == 1 != 0), and checks regularity sanity (periodic
   points inside 3-walls).
6. 6 mutation tests verifying every key guard detects injected bugs.
"""

import ast
import sys


FORBIDDEN_NAMES = frozenset(
    {
        "pow",
        "round",
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
)
ALLOWED_IMPORTS = frozenset({"ast", "sys"})


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"forbidden op {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                raise AssertionError(f"forbidden constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            raise AssertionError(f"forbidden name {node.id} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES:
            raise AssertionError(f"forbidden attr {node.attr} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in ALLOWED_IMPORTS:
                    raise AssertionError(f"forbidden import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_IMPORTS:
                raise AssertionError(f"forbidden import-from {node.module} at line {node.lineno}")
    return count


def pred_LR(w, i, a, b, *, drop_r3=False, drop_l2=False, allow_wall_swap=False):
    n = len(w)
    x0 = w[i % n]
    x1 = w[(i + 1) % n]
    if allow_wall_swap:
        pair_ok = (x0 == 0 and (x1 == b or x1 == 3)) or (x1 == 0 and (x0 == b or x0 == 3))
    else:
        pair_ok = (x0 == 0 and x1 == b) or (x0 == b and x1 == 0)
    if not pair_ok:
        return False, False
    L = (
        w[(i - 1) % n] == a
        and w[(i + 2) % n] != a
        and (drop_r3 or w[(i + 3) % n] != a)
    )
    R = (
        w[(i + 2) % n] == a
        and w[(i - 1) % n] != a
        and (drop_l2 or w[(i - 2) % n] != a)
    )
    return L, R


def step_I(w, a, b, *, drop_r3=False, drop_l2=False, allow_wall_swap=False, bad_mass=False):
    n = len(w)
    trig = []
    for i in range(n):
        L, R = pred_LR(w, i, a, b, drop_r3=drop_r3, drop_l2=drop_l2, allow_wall_swap=allow_wall_swap)
        trig.append(L or R)
    out = list(w)
    for i in range(n):
        ti = trig[i]
        tm = trig[(i - 1) % n]
        if ti and tm:
            raise AssertionError(f"overlap at {i} in {w}")
        if ti:
            val = w[(i + 1) % n]
            if bad_mass and val == b:
                val = 2 if b == 1 else 1
            out[i] = val
        elif tm:
            val = w[(i - 1) % n]
            if bad_mass and val == b:
                val = 2 if b == 1 else 1
            out[i] = val
    return tuple(out)


def step_A(w, *, skip_I12=False, allow_wall_swap=False, bad_mass=False):
    y = step_I(w, 2, 1, allow_wall_swap=allow_wall_swap, bad_mass=bad_mass)
    if skip_I12:
        return y
    return step_I(y, 1, 2, allow_wall_swap=allow_wall_swap, bad_mass=bad_mass)


def step_A_inv(w):
    return step_I(step_I(w, 1, 2), 2, 1)


def count_states(w):
    cnt = [0, 0, 0, 0]
    for x in w:
        cnt[x] += 1
    return tuple(cnt)


def verify_lemma1_windows():
    # Length-7 window covers i=-1's [-3..2] and i=0's [-2..3]: indices 0..6 map to -3..3
    checked = 0
    for code in range(4 * 4 * 4 * 4 * 4 * 4 * 4):
        w = [0] * 7
        tmp = code
        for idx in range(7):
            tmp, rem = divmod(tmp, 4)
            w[idx] = rem
        for a, b in ((2, 1), (1, 2)):
            # Non-wrapping check on index 3 (pos 0) and index 2 (pos -1)
            pair0 = (w[3] == 0 and w[4] == b) or (w[3] == b and w[4] == 0)
            L0 = pair0 and w[2] == a and w[5] != a and w[6] != a
            R0 = pair0 and w[5] == a and w[2] != a and w[1] != a
            assert not (L0 and R0)
            pairm = (w[2] == 0 and w[3] == b) or (w[2] == b and w[3] == 0)
            Lm = pairm and w[1] == a and w[4] != a and w[5] != a
            Rm = pairm and w[4] == a and w[1] != a and w[0] != a
            assert not ((L0 or R0) and (Lm or Rm))
            checked += 1
    print(f"LEMMA1_WINDOWS_OK checks={checked}")


def verify_rings_1_to_8():
    total = 0
    for n in range(1, 9):
        limit = 1
        for _ in range(n):
            limit *= 4
        for code in range(limit):
            w = [0] * n
            tmp = code
            for idx in range(n):
                tmp, rem = divmod(tmp, 4)
                w[idx] = rem
            wt = tuple(w)
            cs = count_states(wt)
            s0 = sum(wt)
            for a, b in ((2, 1), (1, 2)):
                w1 = step_I(wt, a, b)
                assert sum(w1) == s0
                assert count_states(w1) == cs
                for i in range(n):
                    if wt[i] == a or wt[i] == 3:
                        assert w1[i] == wt[i]
                    if w1[i] == a or w1[i] == 3:
                        assert wt[i] == w1[i]
                assert step_I(w1, a, b) == wt
            aw = step_A(wt)
            assert sum(aw) == s0
            assert count_states(aw) == cs
            assert step_A_inv(aw) == wt
            assert step_A(step_A_inv(wt)) == wt
            total += 1
    assert step_A((0,) * 20) == (0,) * 20
    print(f"RINGS_1_TO_8_OK configs={total} quiescent=OK")


def verify_c3_and_k2():
    # Lemma 4: C_3 spreading orbit c^{(t)} on ring of length 80 (origin at index 40)
    N = 80
    origin = 40
    c = [0] * N
    c[origin - 3] = 1
    c[origin - 2] = 2
    c[origin + 2] = 2
    c[origin + 3] = 1
    ct = tuple(c)
    for t in range(26):
        exp = [0] * N
        exp[origin - t - 3] = 1
        exp[origin - t - 2] = 2
        exp[origin + t + 2] = 2
        exp[origin + t + 3] = 1
        assert ct == tuple(exp), f"C3 mismatch at t={t}"
        assert sum(ct) == 6
        nz = [i for i in range(N) if ct[i] != 0]
        assert nz[-1] - nz[0] == 2 * t + 6
        ct = step_A(ct)

    # Lemma 5(1): blocking word V = 3^13 blocks all information flow on [-6, 6]
    # Two-wall ring: V1 at [0..12], right at [13..42], V2 at [43..55], left at [56..85]
    right_p = [0, 0, 1, 2, 0, 0, 0, 2, 1, 0] * 3
    left_v = [
        [0] * 30,
        [1, 2, 0, 0, 2, 1, 0, 0, 1, 2] * 3,
        [2, 2, 1, 1, 0, 2, 1, 0, 1, 2] * 3,
    ]
    x0 = tuple([3] * 13 + right_p + [3] * 13 + left_v[0])
    for alt in left_v[1:]:
        y0 = tuple([3] * 13 + right_p + [3] * 13 + alt)
        x, y = x0, y0
        for t in range(15):
            assert x[:56] == y[:56], f"info leaked across wall at t={t}"
            assert x[:13] == (3,) * 13 and x[43:56] == (3,) * 13
            x = step_A(x)
            y = step_A(y)

    # Lemma 5(2): single-glider sensitivity at 0^Z for m = 1..15
    L = 50
    o2 = 20
    for m in range(1, 16):
        g = [0] * L
        g[o2 + m] = 1
        g[o2 + m + 1] = 2
        gt = tuple(g)
        for _ in range(m):
            gt = step_A(gt)
        assert gt[o2] == 1 and gt[o2 + 1] == 2 and sum(gt) == 3

    # Regularity sanity check (Theorem 4): (3 w)^Z is temporally periodic
    w_per = (3, 1, 2, 0, 0, 2, 1, 0, 0, 3)
    seen = {w_per: 0}
    cur = w_per
    period = -1
    for t in range(1, 200):
        cur = step_A(cur)
        if cur in seen:
            period = t - seen[cur]
            assert seen[cur] == 0
            break
        seen[cur] = t
    assert period > 0
    print(f"C3_AND_K2_OK c3_steps=25 wall_steps=15 sens_m=1..15 reg_period={period}")


def verify_mutations():
    caught = 0
    # M1: drop both distance-2 anchor guards (c_{i+3} != a in L and c_{i-2} != a in R)
    # -> triggers overlap T(2) & T(3) on (0, 2, 0, 1, 0, 2, 0)
    try:
        step_I((0, 2, 0, 1, 0, 2, 0), 2, 1, drop_r3=True, drop_l2=True)
        raise AssertionError("M1 not caught")
    except AssertionError as e:
        assert "overlap" in str(e)
        caught += 1

    # M2: omit I_{2,1} -> c^{(0)} fails to grow (oscillates with period 2)
    c0 = (0,) * 10 + (1, 2, 0, 0, 0, 2, 1) + (0,) * 10
    c2_no21 = step_I(step_I(c0, 1, 2), 1, 2)
    assert c2_no21 == c0
    caught += 1

    # M3: omit I_{1,2} -> c^{(0)} fails to grow (oscillates with period 2)
    c2 = step_A(step_A(c0, skip_I12=True), skip_I12=True)
    assert c2 == c0
    caught += 1

    # M4: allow wall state 3 to swap with 0 -> breaks wall invariance
    w_wall = (0, 0, 2, 3, 0, 0, 0)
    w_after = step_A(w_wall, allow_wall_swap=True)
    assert w_after[3] != 3
    caught += 1

    # M5: mutate moved b into 3-b -> breaks number conservation
    w_mass = (0, 0, 1, 2, 0, 0, 0)
    assert sum(step_A(w_mass, bad_mass=True)) != sum(w_mass)
    caught += 1

    # M6: verify A is not itself an involution (need A^{-1} = I_{2,1} o I_{1,2})
    assert step_A(step_A((0, 0, 0, 1, 2, 0, 0, 0))) != (0, 0, 0, 1, 2, 0, 0, 0)
    caught += 1

    print(f"MUTATION_TESTS_OK caught={caught}/6")


def main():
    ast_nodes = ast_self_audit()
    verify_lemma1_windows()
    verify_rings_1_to_8()
    verify_c3_and_k2()
    verify_mutations()
    print(f"ALL_CHECKS_PASSED ast_nodes={ast_nodes}")


if __name__ == "__main__":
    main()
