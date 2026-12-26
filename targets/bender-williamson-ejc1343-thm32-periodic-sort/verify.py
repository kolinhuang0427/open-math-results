"""Pure-integer verification for Bender-Williamson (1998) E-JC 5 #R5 p. 9 conjecture.

Independently builds the 64-input Canfield-Williamson recursive merging net CW_6
both from the recursive tree definition (Corollary 3.1.1 / p. 9) and from the
closed-form layer formula in COUNTEREXAMPLE.md, confirms they match identically,
verifies that adding c_{29:36} in layer 2 yields a valid delay-6 Theorem 3.2 net
(disjoint matching, 29 in lambda_2, 36 in rho_2, 29 < 36, and direct no-op proof
on merge inputs), and simulates 6 passes on the explicit 64-bit witness w.

Arithmetic policy: pure Python integers and lists only.
No float, Fraction, Decimal, math, division (/ or //), modulo (%),
exponentiation (**), divmod, round, or augmented assignment.
"""

import ast
import sys
from pathlib import Path

WITNESS = "0000001000001111110011100000110100010000010011010100100000001000"
EXPECTED_PASSES = [
    "0000000000001110100010000000100000000010000011111110111010001110",
    "0000000000001000000000000000111010001000000011101000111111101111",
    "0000000000000000000000000000100000001000100011111110111011111111",
    "0000000000000000000000000000000000001000101011101011111111111111",
    "0000000000000000000000000000000000000000100011111111111111111111",
    "0000000000000000000000000000000000000000001011111111111111111111",
]


def pow2(e):
    """Exact 2**e via repeated doubling."""
    val = 1
    i = 0
    while i < e:
        val = val + val
        i = i + 1
    return val


def verify_ast_self_audit():
    """Confirm no floats, division, modulo, power, divmod, round, or AugAssign."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
    forbidden_names = {"float", "Fraction", "Decimal", "math", "divmod", "round"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise AssertionError(f"forbidden constant {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_ops):
            raise AssertionError(f"forbidden binop {type(node.op).__name__}")
        if isinstance(node, ast.AugAssign):
            raise AssertionError(f"forbidden AugAssign {type(node.op).__name__}")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"forbidden name {node.id}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in forbidden_names:
                    raise AssertionError(f"forbidden import {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module in forbidden_names:
            raise AssertionError(f"forbidden import from {node.module}")
    print("AST_SELF_AUDIT=PASS")


def build_recursive_cw(k):
    """Build all-label-1 CW_{2^k} directly from the recursive definition (1-indexed)."""
    n = pow2(k)
    layers = {}
    lam = {}
    rho = {}
    for j in range(1, k + 1):
        layers[j] = []
        lam[j] = []
        rho[j] = []

    def rec(wires, is_alpha, j):
        m = len(wires)
        if m == 2:
            a = wires[0]
            b = wires[1]
            assert a < b
            layers[1].append((a, b))
            return
        # Verify alternating partition with min(alpha) < min(beta).
        assert wires == sorted(wires)
        assert is_alpha[0] == 1 and is_alpha[1] == 0
        for idx in range(m - 1):
            assert is_alpha[idx] != is_alpha[idx + 1]
        s1 = []
        a1 = []
        s2 = []
        a2 = []
        ca = 0
        cb = 0
        for idx in range(m):
            if is_alpha[idx] == 1:
                if (ca & 1) == 0:
                    s1.append(wires[idx])
                    a1.append(1)
                else:
                    s2.append(wires[idx])
                    a2.append(1)
                ca = ca + 1
            else:
                if (cb & 1) == 0:
                    s1.append(wires[idx])
                    a1.append(0)
                else:
                    s2.append(wires[idx])
                    a2.append(0)
                cb = cb + 1
        # Verify both min(alpha) and min(beta) belong to s1 (Theorem 3.1(i), label 1).
        assert wires[0] in s1 and wires[1] in s1
        rec(s1, a1, j - 1)
        rec(s2, a2, j - 1)
        half = pow2(j - 1)
        for r in range(half - 1):
            u = wires[2 * r + 1]
            v = wires[2 * r + 2]
            assert u < v
            layers[j].append((u, v))
        lam[j].append(wires[0])
        rho[j].append(wires[m - 1])

    all_wires = list(range(1, n + 1))
    all_alpha = []
    for i in range(n):
        all_alpha.append(1 if (i & 1) == 0 else 0)
    rec(all_wires, all_alpha, k)
    return layers, lam, rho


def build_closed_form_cw(k):
    """Build all-label-1 CW_{2^k} from the closed-form formula in COUNTEREXAMPLE.md."""
    layers = {}
    lam = {}
    rho = {}
    for j in range(1, k + 1):
        layers[j] = []
        lam[j] = []
        rho[j] = []
        num_sub = pow2(k - j)
        step = pow2(k - j + 1)
        half = pow2(j - 1)
        for s in range(num_sub):
            wires = []
            for q in range(half):
                base = 2 * s + 1 + q * step
                wires.append(base)
                wires.append(base + 1)
            if j == 1:
                layers[1].append((wires[0], wires[1]))
            else:
                for r in range(half - 1):
                    layers[j].append((wires[2 * r + 1], wires[2 * r + 2]))
                lam[j].append(wires[0])
                rho[j].append(wires[len(wires) - 1])
    return layers, lam, rho


def verify_disjoint_layers(layers, n, k):
    """Confirm every layer is a matching of valid comparators c_{a:b} with 1 <= a < b <= n."""
    for j in range(1, k + 1):
        seen = set()
        for a, b in layers[j]:
            assert 1 <= a < b <= n
            assert a not in seen and b not in seen
            seen.add(a)
            seen.add(b)


def apply_pass(arr, layers, k):
    """Run one pass through layers 1..k on 1-indexed array arr (returns new list)."""
    a = list(arr)
    for j in range(1, k + 1):
        for u, v in layers[j]:
            if a[u] > a[v]:
                tmp = a[u]
                a[u] = a[v]
                a[v] = tmp
    return a


def is_sorted_01(arr):
    """Return True iff 1-indexed arr[1:] is nondecreasing."""
    i = 1
    while i < len(arr) - 1:
        if arr[i] > arr[i + 1]:
            return False
        i = i + 1
    return True


def main():
    verify_ast_self_audit()

    k = 6
    n = pow2(k)
    assert n == 64

    # 1. Compare recursive construction and closed-form formula.
    rec_layers, rec_lam, rec_rho = build_recursive_cw(k)
    cf_layers, cf_lam, cf_rho = build_closed_form_cw(k)
    total_base = 0
    for j in range(1, k + 1):
        assert sorted(rec_layers[j]) == sorted(cf_layers[j])
        assert sorted(rec_lam[j]) == sorted(cf_lam[j])
        assert sorted(rec_rho[j]) == sorted(cf_rho[j])
        total_base = total_base + len(rec_layers[j])
    assert total_base == 161
    assert total_base == (k - 1) * pow2(k - 1) + 1
    verify_disjoint_layers(rec_layers, n, k)
    print("CW6_RECURSIVE_EQ_CLOSED=PASS (161 base comparators, delay 6)")

    # 2. Verify Theorem 3.2 membership for N* = CW_6 + c_{29:36} in layer 2.
    expected_lam2 = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]
    expected_rho2 = [34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64]
    assert sorted(rec_lam[2]) == expected_lam2
    assert sorted(rec_rho[2]) == expected_rho2
    assert 29 in rec_lam[2] and 36 in rec_rho[2]
    # Check specific missing optional pairs (29, 62) and (3, 36).
    assert (29, 62) in list(zip(rec_lam[2], rec_rho[2]))
    assert (3, 36) in list(zip(rec_lam[2], rec_rho[2]))
    # Verify 29, 35 both in alpha (odd 1-indexed) and 29 < 35 (direct merge no-op check).
    assert (29 & 1) == 1 and (35 & 1) == 1 and 29 < 35 and 29 < 36
    # Verify 29, 30 is a layer-1 comparator and 35, 36 is a layer-1 comparator.
    assert (29, 30) in rec_layers[1] and (35, 36) in rec_layers[1]

    ext_layers = {}
    for j in range(1, k + 1):
        ext_layers[j] = list(rec_layers[j])
    ext_layers[2].append((29, 36))
    verify_disjoint_layers(ext_layers, n, k)
    total_ext = 0
    for j in range(1, k + 1):
        total_ext = total_ext + len(ext_layers[j])
    assert total_ext == 162
    print("THM32_MEMBERSHIP_AND_DELAY6=PASS (162 comparators, c_{29:36} in layer 2)")

    # 3. Direct exhaustive check that c_{29:36} never swaps on any sorted 0-1 pair on {29,35}.
    for u29 in (0, 1):
        for u30 in (0, 1):
            for u35 in (0, 1):
                for u36 in (0, 1):
                    if u29 <= u35:
                        m29 = u29 if u29 < u30 else u30
                        m36 = u35 if u35 > u36 else u36
                        assert m29 <= m36
    print("MERGE_NOOP_DIRECT_CHECK=PASS")

    # 4. Simulate 6 passes of N* on explicit 64-bit witness w.
    assert len(WITNESS) == 64
    ones_pos = []
    w_arr = [0]
    for i in range(64):
        bit = 1 if WITNESS[i] == "1" else 0
        assert WITNESS[i] in ("0", "1")
        w_arr.append(bit)
        if bit == 1:
            ones_pos.append(i + 1)
    assert len(ones_pos) == 21
    assert ones_pos == [7, 13, 14, 15, 16, 17, 18, 21, 22, 23, 29, 30, 32, 36, 42, 45, 46, 48, 50, 53, 61]

    cur = list(w_arr)
    for p in range(6):
        cur = apply_pass(cur, ext_layers, k)
        s = "".join("1" if cur[i] == 1 else "0" for i in range(1, 65))
        assert s == EXPECTED_PASSES[p], f"pass {p + 1} mismatch: {s}"
        # Multiset conservation check: exactly 21 ones.
        ones = 0
        for i in range(1, 65):
            ones = ones + cur[i]
        assert ones == 21
    assert not is_sorted_01(cur)
    assert cur[43] == 1 and cur[44] == 0
    print("EXT_6PASS_WITNESS=FAILS_TO_SORT (output 0^42 1 0 1^20, inv at (43,44))")

    # 5. Confirm unmodified base CW_6 sorts w in 6 passes (and first diverges at pass 3).
    base_cur = list(w_arr)
    first_diff = 0
    for p in range(6):
        base_cur = apply_pass(base_cur, rec_layers, k)
        bs = "".join("1" if base_cur[i] == 1 else "0" for i in range(1, 65))
        if first_diff == 0 and bs != EXPECTED_PASSES[p]:
            first_diff = p + 1
    assert first_diff == 3
    assert is_sorted_01(base_cur)
    print("BASE_CW6_6PASS_ON_WITNESS=SORTED (first_diff_pass=3)")

    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    main()
    sys.exit(0)
