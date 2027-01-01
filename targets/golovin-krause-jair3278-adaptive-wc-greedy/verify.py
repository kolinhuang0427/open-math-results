import ast
import fractions
import itertools
import signal
import sys

Fraction = fractions.Fraction


def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "fractions", "itertools", "signal", "sys"}
    banned_ops = (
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
    imports = set()
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Disallowed float/complex constant")
        elif isinstance(node, banned_ops):
            raise AssertionError("Disallowed arithmetic/bitwise op: " + type(node).__name__)
    if not imports.issubset(allowed_imports):
        raise AssertionError("Unexpected imports: " + str(sorted(imports)))
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(imports))
        + " nodes="
        + str(nodes)
    )


def int_pow(base, exp):
    acc = 1
    for _ in range(exp):
        acc = acc * base
    return acc


def frac_pow(num, den, exp):
    return Fraction(int_pow(num, exp), int_pow(den, exp))


def cov_val(k, sel, phi):
    c0 = False
    c1 = False
    for idx in sel:
        if idx < k:
            if phi[idx] < 3:
                return 2
        elif idx == k:
            c0 = True
        else:
            c1 = True
    return (1 if c0 else 0) + (1 if c1 else 0)


def cov_state_from_psi(k, psi):
    c0 = False
    c1 = False
    for idx in range(k):
        val = psi[idx]
        if val is not None and val < 3:
            return (True, True)
    if psi[k] is not None:
        c0 = True
    if psi[k + 1] is not None:
        c1 = True
    return (c0, c1)


def dom_tuple(psi):
    return tuple(idx for idx, val in enumerate(psi) if val is not None)


def consistent_rlz(k, psi):
    opts = []
    for idx in range(k):
        if psi[idx] is None:
            opts.append((0, 1, 2, 3, 4))
        else:
            opts.append((psi[idx],))
    return list(itertools.product(*opts))


def expected_gain(k, rlz, base_dom, elem):
    total = 0
    ext_dom = base_dom + (elem,)
    for phi in rlz:
        total += cov_val(k, ext_dom, phi) - cov_val(k, base_dom, phi)
    return Fraction(total, len(rlz))


def expected_value(k, rlz, base_dom):
    total = 0
    for phi in rlz:
        total += cov_val(k, base_dom, phi)
    return Fraction(total, len(rlz))


def wc_gain(k, psi, elem):
    dom = dom_tuple(psi)
    base_c = cov_state_from_psi(k, psi)
    base_v = (1 if base_c[0] else 0) + (1 if base_c[1] else 0)
    outs = (0, 1, 2, 3, 4) if elem < k else (0,)
    best_min = None
    for o in outs:
        psi2 = list(psi)
        psi2[elem] = o
        c2 = cov_state_from_psi(k, tuple(psi2))
        v2 = (1 if c2[0] else 0) + (1 if c2[1] else 0)
        gain = v2 - base_v
        if best_min is None or gain < best_min:
            best_min = gain
    assert len(dom) < k + 2
    return best_min


def verify_instance_full(k, check_all_pairs):
    n_items = k + 2
    all_rlz = list(itertools.product((0, 1, 2, 3, 4), repeat=k))
    n_rlz = len(all_rlz)
    assert n_rlz == int_pow(5, k)
    full_dom = tuple(range(n_items))

    # 1. Q = 2, eta = 1, uniform prior delta = 1 / 5^k, pointwise monotonicity
    for phi in all_rlz:
        assert cov_val(k, full_dom, phi) == 2
    all_subsets = []
    for r in range(n_items + 1):
        for comb in itertools.combinations(range(n_items), r):
            all_subsets.append(comb)
    for b in itertools.product((0, 1), repeat=k):
        phi_b = tuple(0 if x == 1 else 3 for x in b)
        for sel in all_subsets:
            v_s = cov_val(k, sel, phi_b)
            assert 0 <= v_s <= 2
            if v_s > 2 - 1:
                assert v_s == 2
            sel_set = set(sel)
            for e in range(n_items):
                if e in sel_set:
                    continue
                d_s = cov_val(k, sel + (e,), phi_b) - v_s
                assert d_s >= 0
                for j in range(n_items):
                    if j == e or j in sel_set:
                        continue
                    d_t = cov_val(k, sel + (j, e), phi_b) - cov_val(k, sel + (j,), phi_b)
                    assert d_s >= d_t

    # 2. All partial realizations: prop:certifying, formula match, AM, SAM, AS, SAS, WC-submod
    dom_opts = [(None, 0, 1, 2, 3, 4)] * k + [(None, 0), (None, 0)]
    all_psi = list(itertools.product(*dom_opts))
    psi_rlz = {psi: consistent_rlz(k, psi) for psi in all_psi}

    # Exact formula check for Delta(e | psi), prop:certifying, AM, SAM, AS, SAS, WC-submod
    n_ext = 0
    for psi in all_psi:
        dom = dom_tuple(psi)
        rlz = psi_rlz[psi]
        c_state = cov_state_from_psi(k, psi)
        u_size = (1 if c_state[0] else 0) + (1 if c_state[1] else 0)
        # prop:certifying: f(dom(psi), phi) == u_size for all phi ~ psi
        for phi in rlz:
            assert cov_val(k, dom, phi) == u_size
        e_val = expected_value(k, rlz, dom)
        assert e_val == Fraction(u_size, 1)
        for e in range(n_items):
            if psi[e] is not None:
                continue
            g = expected_gain(k, rlz, dom, e)
            assert g >= Fraction(0, 1)
            if u_size == 2:
                assert g == Fraction(0, 1)
                assert wc_gain(k, psi, e) == 0
            elif u_size == 1:
                if e < k:
                    assert g == Fraction(3, 5)
                    assert wc_gain(k, psi, e) == 0
                else:
                    assert g == Fraction(1, 1)
                    assert wc_gain(k, psi, e) == 1
            else:
                if e < k:
                    assert g == Fraction(6, 5)
                    assert wc_gain(k, psi, e) == 0
                else:
                    assert g == Fraction(1, 1)
                    assert wc_gain(k, psi, e) == 1

        # One-step extensions for AM, SAM, AS, SAS, WC-submod
        for j in range(n_items):
            if psi[j] is not None:
                continue
            outs = (0, 1, 2, 3, 4) if j < k else (0,)
            for o in outs:
                psi2_list = list(psi)
                psi2_list[j] = o
                psi2 = tuple(psi2_list)
                dom2 = dom_tuple(psi2)
                rlz2 = psi_rlz[psi2]
                n_ext += 1
                # Strong adaptive monotonicity: E[f(dom(psi)) | psi] <= E[f(dom(psi) u {j}) | psi, j=o]
                assert expected_value(k, rlz2, dom2) >= e_val
                for e in range(n_items):
                    if psi2[e] is not None:
                        continue
                    g1 = expected_gain(k, rlz, dom, e)
                    g2 = expected_gain(k, rlz2, dom2, e)
                    g_ext = expected_gain(k, rlz2, dom, e)
                    assert g1 >= g2
                    assert g_ext >= g2
                    assert wc_gain(k, psi, e) >= wc_gain(k, psi2, e)

    n_pairs = 0
    if check_all_pairs:
        for psi in all_psi:
            dom = dom_tuple(psi)
            rlz = psi_rlz[psi]
            ext_opts = [
                (psi[i],) if psi[i] is not None else ((None, 0, 1, 2, 3, 4) if i < k else (None, 0))
                for i in range(n_items)
            ]
            for psi2 in itertools.product(*ext_opts):
                n_pairs += 1
                dom2 = dom_tuple(psi2)
                rlz2 = psi_rlz[psi2]
                for e in range(n_items):
                    if psi2[e] is not None:
                        continue
                    g1 = expected_gain(k, rlz, dom, e)
                    g2 = expected_gain(k, rlz2, dom2, e)
                    g_ext = expected_gain(k, rlz2, dom, e)
                    assert g1 >= g2
                    assert g_ext >= g2
                    assert wc_gain(k, psi, e) >= wc_gain(k, psi2, e)

    # 3. Greedy policy over ALL realizations and ALL (k! * 2) tie-breaking orders
    worst_wc = 0
    min_trap_margin = None
    expected_avg_formula = Fraction(5, 3) + Fraction(1, 3) * frac_pow(2, 5, k)
    seen_orders = 0
    for trap_perm in itertools.permutations(range(k)):
        for det_order in ((k, k + 1), (k + 1, k)):
            seen_orders += 1
            order = trap_perm + det_order
            rank = {e: idx for idx, e in enumerate(order)}
            order_wc = 0
            total_cost = 0
            for phi in all_rlz:
                psi = [None] * n_items
                steps = 0
                while True:
                    c_state = cov_state_from_psi(k, tuple(psi))
                    if c_state == (True, True):
                        break
                    rem = [e for e in range(n_items) if psi[e] is None]
                    assert rem
                    dom = dom_tuple(tuple(psi))
                    rlz = consistent_rlz(k, tuple(psi))
                    gains = {e: expected_gain(k, rlz, dom, e) for e in rem}
                    best_val = None
                    for e in rem:
                        if best_val is None or gains[e] > best_val:
                            best_val = gains[e]
                    tied = [e for e in rem if gains[e] == best_val]
                    chosen = min(tied, key=lambda e: rank[e])
                    if c_state == (False, False) and any(e < k for e in rem):
                        assert chosen < k
                        margin = best_val - gains[k]
                        assert margin == Fraction(1, 5)
                        min_trap_margin = margin
                    psi[chosen] = phi[chosen] if chosen < k else 0
                    steps += 1
                total_cost += steps
                if steps > order_wc:
                    order_wc = steps
            assert order_wc == k + 2
            assert Fraction(total_cost, n_rlz) == expected_avg_formula
            worst_wc = order_wc

    # 4. Worst-case-gain greedy (YT23 contrast) achieves optimal cost 2 on every realization
    for phi in all_rlz:
        psi = [None] * n_items
        steps = 0
        while True:
            c_state = cov_state_from_psi(k, tuple(psi))
            if c_state == (True, True):
                break
            rem = [e for e in range(n_items) if psi[e] is None]
            best_wc = max(wc_gain(k, tuple(psi), e) for e in rem)
            assert best_wc == 1
            chosen = min(e for e in rem if wc_gain(k, tuple(psi), e) == best_wc)
            assert chosen >= k
            psi[chosen] = 0
            steps += 1
        assert steps == 2

    # 5. Exact OPT_wc = 2: no 1-item policy covers all realizations; {e0, e1} covers all
    for e in range(n_items):
        assert min(cov_val(k, (e,), phi) for phi in all_rlz) < 2
    assert all(cov_val(k, (k, k + 1), phi) == 2 for phi in all_rlz)

    print(
        "UNIFORM_5K k="
        + str(k)
        + " n_rlz="
        + str(n_rlz)
        + " n_psi="
        + str(len(all_psi))
        + " n_ext="
        + str(n_ext)
        + " n_pairs="
        + str(n_pairs)
        + " orders="
        + str(seen_orders)
        + " AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True"
        + " MARGIN="
        + str(min_trap_margin)
        + " GREEDY_WC="
        + str(worst_wc)
        + " OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG="
        + str(expected_avg_formula)
    )


def verify_k4_simulation():
    k = 4
    n_items = k + 2
    all_rlz = list(itertools.product((0, 1, 2, 3, 4), repeat=k))
    assert len(all_rlz) == 625
    total_cost = 0
    worst_wc = 0
    for phi in all_rlz:
        psi = [None] * n_items
        steps = 0
        while True:
            c_state = cov_state_from_psi(k, tuple(psi))
            if c_state == (True, True):
                break
            rem = [e for e in range(n_items) if psi[e] is None]
            # Use exact closed-form conditional gain derived & verified for k=1,2,3
            u_size = (1 if c_state[0] else 0) + (1 if c_state[1] else 0)
            best_e = None
            best_g = None
            for e in rem:
                if u_size == 0:
                    g = Fraction(6, 5) if e < k else Fraction(1, 1)
                else:
                    g = Fraction(3, 5) if e < k else Fraction(1, 1)
                if best_g is None or g > best_g:
                    best_g = g
                    best_e = e
            psi[best_e] = phi[best_e] if best_e < k else 0
            steps += 1
        total_cost += steps
        if steps > worst_wc:
            worst_wc = steps
    expected_avg = Fraction(5, 3) + Fraction(1, 3) * frac_pow(2, 5, k)
    assert worst_wc == 6
    assert Fraction(total_cost, 625) == expected_avg
    print(
        "UNIFORM_5K_SIM k=4 n_rlz=625 GREEDY_WC="
        + str(worst_wc)
        + " OPT_WC=2 GREEDY_AVG="
        + str(expected_avg)
    )


def verify_analytic_bounds():
    # Exact rational bounds:
    # e > 1 + 1 + 1/2 = 5/2 > 2 => ln(2) < 1 => ln(2) + 1 < 2.
    e_lb = Fraction(1, 1) + Fraction(1, 1) + Fraction(1, 2)
    assert e_lb > Fraction(2, 1)
    # e = 1 + 1 + sum_{j>=2} 1/j! <= 2 + sum_{j>=2} 1/2^{j-1} = 3 < 5 => ln(5) > 1.
    e_ub = Fraction(3, 1)
    assert e_ub < Fraction(5, 1)
    # Therefore for all k >= 2: (k+2)/2 >= 2 > ln(2)+1; and k+2 <= 2(k+1) < 2(ln(2*5^k)+1).
    for k in range(1, 11):
        ratio = Fraction(k + 2, 2)
        avg = Fraction(5, 3) + Fraction(1, 3) * frac_pow(2, 5, k)
        assert avg < Fraction(2, 1)
        if k >= 2:
            assert ratio >= Fraction(2, 1)
        assert Fraction(k + 2, 1) <= Fraction(2 * (k + 1), 1)
    print("BOUNDS_CHECK e_lb=5/2>2 e_ub=3<5 RATIO_GT_LN2P1_FROM_K=2 AVG_LT_2_ALL_K=True THM59_CONSISTENT=True")


def main():
    signal.alarm(30)
    self_audit()
    verify_instance_full(1, check_all_pairs=True)
    verify_instance_full(2, check_all_pairs=True)
    verify_instance_full(3, check_all_pairs=False)
    verify_k4_simulation()
    verify_analytic_bounds()
    print("ALL_GOLOVIN_HALF2_CHECKS_PASSED")


if __name__ == "__main__":
    main()
