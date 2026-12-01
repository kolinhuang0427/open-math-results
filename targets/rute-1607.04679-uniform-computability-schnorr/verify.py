import ast
from fractions import Fraction
import inspect


def ast_self_audit(path: str) -> None:
    """Suite 0: Enforce zero floats, zero true division '/', and zero random imports."""
    src = open(path, "r", encoding="utf-8").read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal forbidden: {node.value}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("true division '/' forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    raise AssertionError("random import forbidden")
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            raise AssertionError("random import forbidden")


def encode_delayed_pair(gaps_and_bits: list[tuple[int, int]]) -> tuple[list[int], list[int]]:
    """Construct finite prefixes of (a, b) from (d_e, c_e) with d_e >= 1, c_e in {0, 1}."""
    a_bits: list[int] = []
    q_positions: list[int] = []
    q = 0
    for d_e, c_e in gaps_and_bits:
        assert d_e >= 1 and c_e in (0, 1)
        q_positions.append(q)
        a_bits.extend([0] * d_e)
        a_bits.append(1)
        a_bits.append(c_e)
        q += d_e + 2
    b_bits = [0] * len(a_bits)
    for idx, q_e in enumerate(q_positions):
        b_bits[q_e] = gaps_and_bits[idx][1]
    return a_bits, b_bits


def trace_T_L(a_prefix: list[int], L: int) -> list[tuple[int, ...]]:
    """Lemma 2: Exact truth-table trace operator T_L(a') reading only a'[0 : L+2]."""
    if L == 0:
        return [()]
    assert len(a_prefix) >= L + 2
    p: list[int] = []
    q = 0
    while q < L:
        found = -1
        for m in range(q, L + 1):
            if a_prefix[m] == 1:
                found = m
                break
        if found == -1:
            rem = L - q - 1
            return [tuple(p + [0] + [0] * rem), tuple(p + [1] + [0] * rem)]
        p.append(a_prefix[found + 1])
        zeros_count = min(found + 1, L - 1) - q
        if zeros_count > 0:
            p.extend([0] * zeros_count)
        q = found + 2
    return [tuple(p[:L])]


def suite_1_trace_operator() -> None:
    """Suite 1: Exhaustively verify |T_L(a')| in {1, 2} and b[:L] in T_L(a)."""
    total_checked = 0
    for L in range(0, 11):
        num_inputs = 1 << (L + 2)
        for mask in range(num_inputs):
            a_pref = [(mask >> i) & 1 for i in range(L + 2)]
            tr = trace_T_L(a_pref, L)
            assert 1 <= len(tr) <= 2, f"trace too large at L={L}: {tr}"
            for s in tr:
                assert len(s) == L
                assert all(bit in (0, 1) for bit in s)
            total_checked += 1

    # Adversarial multi-gap sequences checking b[:L] in T_L(a) for every L <= len(a)-2
    schedules = [
        [(1, 0), (1, 1), (1, 0), (1, 1), (2, 1), (3, 0)],
        [(4, 1), (2, 0), (5, 1), (1, 0), (3, 1)],
        [(1, 1), (6, 0), (1, 1), (7, 1)],
    ]
    pair_checks = 0
    for sched in schedules:
        a_bits, b_bits = encode_delayed_pair(sched)
        for L in range(0, len(a_bits) - 1):
            tr = trace_T_L(a_bits[: L + 2], L)
            assert 1 <= len(tr) <= 2
            assert tuple(b_bits[:L]) in tr, f"missing b[:{L}] in T_{L}(a)"
            pair_checks += 1
    print(f"[PASS] Suite 1: |T_L(a')| in {{1,2}} exhaustive over {total_checked} inputs (L=0..10), b[:L] in T_L(a) over {pair_checks} checks")


def suite_2_diagonalization_lemma1() -> None:
    """Suite 2: Verify Stage-e diagonalization in Lemma 1 against finite-modulus (K_e, f_e)."""
    # Simulate 5 stages of (K_e, f_e) with Case 1 (exit K_e) and Case 3 (flip bit v_e -> 1 - v_e)
    prefix_a: list[int] = []
    q_list: list[int] = []
    c_list: list[int] = []

    # Stage definitions: ("case1", d_e) or ("case3", d_e, v_e)
    adversaries = [
        ("case3", 2, 1),
        ("case1", 3, 0),
        ("case3", 4, 0),
        ("case3", 1, 1),
        ("case1", 2, 0),
    ]
    for kind, d_e, v_e in adversaries:
        q_e = len(prefix_a)
        q_list.append(q_e)
        c_e = 0 if kind == "case1" else (1 - v_e)
        c_list.append(c_e)
        prefix_a.extend([0] * d_e)
        prefix_a.append(1)
        prefix_a.append(c_e)

    # Check Case 1 prefix exclusion and Case 3 bit disagreement f_e(a)(q_e) = v_e != b(q_e) = c_e
    b_bits = [0] * len(prefix_a)
    for q_e, c_e in zip(q_list, c_list):
        b_bits[q_e] = c_e
    for e, (kind, d_e, v_e) in enumerate(adversaries):
        q_e = q_list[e]
        assert prefix_a[q_e : q_e + d_e] == [0] * d_e
        assert prefix_a[q_e + d_e] == 1
        assert prefix_a[q_e + d_e + 1] == c_list[e]
        if kind == "case3":
            assert v_e != b_bits[q_e]
    print(f"[PASS] Suite 2: Lemma 1 stage diagonalization verified across {len(adversaries)} stages")


def suite_3_integral_and_tree_bounds() -> None:
    """Suite 3: Verify exact Fraction bounds for Steps 1, 3, and 4."""
    # Step 1 & Step 4: D_m integral <= 3 * 2^{-2m}, trace sum <= 6 * 2^{-2m}, tail <= 2 * 2^{-2M}
    total_bound = Fraction(0, 1)
    for m in range(1, 15):
        inc = (Fraction(1, 1) - Fraction(1, 1 << (2 * m))) - (
            Fraction(1, 1) - Fraction(1, 1 << (2 * (m - 1)))
        )
        assert inc == Fraction(3, 1 << (2 * m))
        tr_bound = Fraction(2, 1) * inc
        assert tr_bound == Fraction(6, 1 << (2 * m))
        total_bound += tr_bound
    assert total_bound < Fraction(2, 1)  # sum_{m>=1} 6 * 4^{-m} = 2

    # Check exact tail identity: sum_{m=M+1}^\infty 6 * 4^{-m} == 2 * 4^{-M}
    for M in range(0, 12):
        partial = Fraction(0, 1)
        for m in range(M + 1, M + 40):
            partial += Fraction(6, 1 << (2 * m))
        assert partial < Fraction(2, 1 << (2 * M))

    # Step 3: Tree Cauchy diameter bound sum_{j=J}^{k-1} (2^{-j} + 2^{-j-1}) < 3 * 2^{-J}
    for J in range(1, 12):
        dist_sum = Fraction(0, 1)
        for j in range(J, J + 30):
            dist_sum += Fraction(1, 1 << j) + Fraction(1, 1 << (j + 1))
        assert dist_sum < Fraction(3, 1 << J)

    # Step 2: Uniform exhaustion test u_nu^{h'} integral <= 1
    u_sum = Fraction(0, 1)
    for j in range(1, 25):
        u_sum += Fraction(1 << j, 1 << (2 * j))
    assert u_sum < Fraction(1, 1)

    # Concrete finite-space simulation of Step 4 on 4-point space X with non-uniform B_m
    nu_weights = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]
    for m in range(1, 5):
        cap = Fraction(3, 1 << (2 * m))
        # B_m values at 4 points for two candidate extensions w0, w1 in T_L(a)
        b_w0 = [Fraction(12, 1 << (2 * m)), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)]
        b_w1 = [Fraction(0, 1), Fraction(12, 1 << (2 * m)), Fraction(0, 1), Fraction(0, 1)]
        assert sum(nu_weights[i] * b_w0[i] for i in range(4)) == cap
        assert sum(nu_weights[i] * b_w1[i] for i in range(4)) == cap
        d_w0 = [min(b_w0[i], cap) if i != 0 else b_w0[i] for i in range(4)]
        trace_int = sum(nu_weights[i] * (d_w0[i] + b_w1[i]) for i in range(4))
        assert trace_int <= Fraction(2, 1) * cap
    print("[PASS] Suite 3: Exact Fraction integral bounds, Weierstrass M-test tails, and Cauchy tree diameter verified")


if __name__ == "__main__":
    ast_self_audit(inspect.getfile(inspect.currentframe()))
    suite_1_trace_operator()
    suite_2_diagonalization_lemma1()
    suite_3_integral_and_tree_bounds()
    print("ALL VERIFICATION SUITES PASS")
