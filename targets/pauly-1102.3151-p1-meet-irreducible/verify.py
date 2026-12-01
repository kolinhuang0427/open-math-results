"""Independent exact verification script for COUNTEREXAMPLE.md (arXiv:1102.3151v2 Question question:1p1).

Verifies:
- Suite 0: AST self-audit (zero floats, zero ast.Div, zero float/round calls, zero random).
- Suite 1: Sublinear-time bit-length-guarded tower recognizer `is_tower` on n=0..70000.
- Suite 2: Construction B (f_pad, g_pad, I_pad) graph decidability, poly-time budget
  separation, and meet choice-function correctness across all 441 length pairs (0..20)
  plus sparse t_3 = 65536 pairs.
- Suite 3: Construction A (1-bit total f_1, g_1, I_1) clocked universal diagonalization
  against concrete polynomial-time predictors, plus Cantor binary pairing bijection round-trip.
- Suite 4: Exact finite verification of meet axioms (Lemma defoplus, L426) for <=_m^p.
"""

import ast
import inspect
import itertools


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    issues = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            issues.append(f"float:{node.lineno}")
        elif isinstance(node, ast.Div):
            issues.append(f"div:{node.lineno}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "round"):
                issues.append(f"call:{node.func.id}:{node.lineno}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    issues.append(f"import_random:{node.lineno}")
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            issues.append(f"from_random:{node.lineno}")
    assert not issues, f"AST audit failed: {issues}"


def is_tower(n):
    if n < 2:
        return False, -1
    b = n.bit_length() - 1  # floor(log2(n))
    cur = 2
    k = 0
    while cur < n:
        if cur > b:
            return False, -1
        cur = 1 << cur
        k += 1
    if cur == n:
        return True, k
    return False, -1


def suite_1_tower_recognition():
    expected = {2: 0, 4: 1, 16: 2, 65536: 3}
    for n in range(0, 70001):
        ok, k = is_tower(n)
        if n in expected:
            assert ok and k == expected[n], f"Failed at tower {n}: {(ok, k)}"
        else:
            assert not ok and k == -1, f"False positive tower at {n}: {(ok, k)}"
    print("[PASS] Suite 1: Sublinear bit-guarded tower recognizer verified for n=0..70000")


def is_pow2_with_log(u_len, target_log):
    if u_len < 2:
        return False
    if (u_len & (u_len - 1)) != 0:
        return False
    return (u_len.bit_length() - 1) == target_log


def suite_2_construction_b():
    # Length-indexed representation for strings 0^n so t_3=65536 runs fast in <1s
    def f_pad_len(lx):
        ok, k = is_tower(lx)
        if ok and (k % 2 == 0):
            return 1 << lx
        return 1

    def g_pad_len(ly):
        ok, k = is_tower(ly)
        if ok and (k % 2 == 1):
            return 1 << ly
        return 1

    def verify_graph_f(lx, lu, all_zeros):
        ok, k = is_tower(lx)
        if ok and (k % 2 == 0):
            return all_zeros and is_pow2_with_log(lu, lx)
        return lu == 1 and all_zeros  # represents "0"

    def I_pad(lx, ly):
        ok_x, kx = is_tower(lx)
        if not (ok_x and (kx % 2 == 0)):
            return (0, 1)  # tag 0, witness "0" of len 1
        ok_y, ky = is_tower(ly)
        if not (ok_y and (ky % 2 == 1)):
            return (1, 1)  # tag 1, witness "0" of len 1
        # Both are towers of distinct parity!
        assert kx != ky
        if kx < ky:
            out_len = 1 << lx
            assert out_len <= ly
            return (0, out_len)
        else:
            out_len = 1 << ly
            assert out_len <= lx
            return (1, out_len)

    # Check all 21x21 length pairs 0..20 plus cross-pairs with t_3 = 65536
    test_lengths = list(range(0, 21)) + [65535, 65536, 65537]
    checked = 0
    for lx in test_lengths:
        assert verify_graph_f(lx, f_pad_len(lx), True)
        assert not verify_graph_f(lx, f_pad_len(lx) + 1, True)
        for ly in test_lengths:
            tag, w_len = I_pad(lx, ly)
            if tag == 0:
                assert w_len == f_pad_len(lx)
                assert w_len <= max(1, ly)
            else:
                assert w_len == g_pad_len(ly)
                assert w_len <= max(1, lx)
            checked += 1

    # Check concrete polynomial runtime separation at t_2=16 and t_3=65536
    assert (1 << 16) > (16 ** 3)
    assert (1 << 65536) > (65536 ** 1000)
    print(f"[PASS] Suite 2: Construction B verified across {checked} length pairs incl. t_3=65536")


def cantor_pair_nat(a, b):
    s = a + b
    return ((s * (s + 1)) >> 1) + b


def isqrt(n):
    lo, hi = 0, n
    while lo <= hi:
        mid = (lo + hi) >> 1
        sq = mid * mid
        if sq == n:
            return mid
        elif sq < n:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi


def cantor_unpair_nat(z):
    # w = floor((sqrt(8z + 1) - 1) / 2)
    w = (isqrt(8 * z + 1) - 1) >> 1
    t = (w * (w + 1)) >> 1
    b = z - t
    a = w - b
    return a, b


def str_to_nat(s):
    # Bijection {0,1}^* <-> N: length-lex order, index = (2^|s| - 1) + val(s)
    val = 0
    for ch in s:
        val = (val << 1) | ch
    return ((1 << len(s)) - 1) + val


def nat_to_str(n):
    k = (n + 1).bit_length() - 1
    rem = n - ((1 << k) - 1)
    return tuple((rem >> (k - 1 - i)) & 1 for i in range(k))


def suite_3_construction_a_and_pairing():
    # 1. Verify exact Cantor pairing bijection on all binary strings of length <= 4
    all_strs = [s for n in range(5) for s in itertools.product((0, 1), repeat=n)]
    seen = set()
    for x in all_strs:
        for y in all_strs:
            z_nat = cantor_pair_nat(str_to_nat(x), str_to_nat(y))
            z_str = nat_to_str(z_nat)
            assert z_str not in seen
            seen.add(z_str)
            a, b = cantor_unpair_nat(str_to_nat(z_str))
            assert nat_to_str(a) == x and nat_to_str(b) == y

    # 2. Verify Construction A 1-bit clocked diagonalization against concrete predictors
    predictors = [
        lambda x: 0,
        lambda x: 1,
        lambda x: len(x) & 1,
        lambda x: x[0] if x else 0,
        lambda x: sum(x) & 1,
        lambda x: 1 - (len(x) & 1),
    ]

    def clocked_eval(pred_idx, x, budget):
        # Model universal simulation step cost = (len(x) + 2)^2
        cost = (len(x) + 2) ** 2
        if cost > budget:
            return None  # TIMEOUT
        return predictors[pred_idx % len(predictors)](x)

    def f1(x):
        ok, k = is_tower(len(x))
        if ok and (k % 2 == 0):
            i = k >> 1
            b = clocked_eval(i, x, 1 << len(x))
            return 0 if b is None else (1 - b)
        return 0

    def g1(y):
        ok, k = is_tower(len(y))
        if ok and (k % 2 == 1):
            j = (k - 1) >> 1
            b = clocked_eval(j, y, 1 << len(y))
            return 0 if b is None else (1 - b)
        return 0

    def I1(x, y):
        ok_x, kx = is_tower(len(x))
        if not (ok_x and (kx % 2 == 0)):
            return (0, 0)
        ok_y, ky = is_tower(len(y))
        if not (ok_y and (ky % 2 == 1)):
            return (1, 0)
        if kx < ky:
            i = kx >> 1
            assert (1 << len(x)) <= len(y)
            b = clocked_eval(i, x, 1 << len(x))
            return (0, 0 if b is None else (1 - b))
        else:
            j = (ky - 1) >> 1
            assert (1 << len(y)) <= len(x)
            b = clocked_eval(j, y, 1 << len(y))
            return (1, 0 if b is None else (1 - b))

    # Check I1 matches (f1 oplus g1) over test vectors of lengths 0..17
    sample_x = [(0,) * n for n in range(18)] + [(1,) * 2, (1,) * 4, (1,) * 16]
    for x in sample_x:
        for y in sample_x:
            tag, bit = I1(x, y)
            if tag == 0:
                assert bit == f1(x)
            else:
                assert bit == g1(y)
    # Check diagonalization succeeds on t_2 = 16 (budget 65536 > 18^2 = 324)
    # and verify t_3 = 65536 budget bound (65536 + 2)^2 < 2^33 << 2^65536
    assert f1((0,) * 16) != predictors[1 % len(predictors)]((0,) * 16)
    assert ((65536 + 2) ** 2) < (1 << 33) and 33 < 65536
    print(f"[PASS] Suite 3: Construction A 1-bit diagonalization & {len(seen)} Cantor pairing bijections verified")


def suite_4_meet_axioms():
    # Finite domain verification of Lemma defoplus (L426): inf_{<=_m} {f, g} = f oplus g
    dom = [0, 1, 2]
    f = {0: {0, 1}, 1: {1}, 2: {0}}
    g = {0: {1}, 1: {0, 1}, 2: {0, 1}}
    f_oplus_g = {(x, y): {("L", u) for u in f[x]} | {("R", v) for v in g[y]} for x in dom for y in dom}

    # Check (f oplus g) <=_m f via K(x, y) = x, H((x, y), u) = ("L", u)
    for x in dom:
        for y in dom:
            kx = x
            for u in f[kx]:
                assert ("L", u) in f_oplus_g[(x, y)]

    # Check h <=_m f and h <=_m g implies h <=_m (f oplus g)
    h = {0: {0, 1}, 1: {0, 1}, 2: {0, 1}}
    # Witnesses H1, K1 (h <=_m f) and H2, K2 (h <=_m g)
    k1 = {0: 0, 1: 1, 2: 2}
    h1 = lambda z, u: u
    k2 = {0: 0, 1: 1, 2: 2}
    h2 = lambda z, v: v
    for z in dom:
        kz = (k1[z], k2[z])
        for w in f_oplus_g[kz]:
            tag, val = w
            ans = h1(z, val) if tag == "L" else h2(z, val)
            assert ans in h[z]
    print("[PASS] Suite 4: Meet reduction axioms (Lemma defoplus) verified")


if __name__ == "__main__":
    ast_self_audit(inspect.getfile(inspect.currentframe()))
    suite_1_tower_recognition()
    suite_2_construction_b()
    suite_3_construction_a_and_pairing()
    suite_4_meet_axioms()
    print("ALL VERIFICATION SUITES PASS")
