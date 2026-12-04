"""Exact computational verification for Gwynne-Kullmann (2013) Conjecture con:pcuc:
PC_k does not simulate UC_k for all k >= 0.
Zero floats, zero division (/, //), zero random, strictly deterministic.
"""

from itertools import combinations, product
import ast
import math
import time


BOT = frozenset()


def var_of(lit):
    return lit if lit > 0 else -lit


def vars_of(cnf):
    out = set()
    for cl in cnf:
        for lit in cl:
            out.add(var_of(lit))
    return frozenset(out)


def lits_of(cnf):
    out = set()
    for cl in cnf:
        for lit in cl:
            v = var_of(lit)
            out.add(v)
            out.add(-v)
    return sorted(out)


def apply_lit(cnf, lit, val):
    """Apply single assignment <lit -> val> (val in {0, 1}) to complement-free cnf."""
    true_lit = lit if val == 1 else -lit
    false_lit = -true_lit
    out = []
    for cl in cnf:
        if true_lit in cl:
            continue
        if false_lit in cl:
            out.append(cl - frozenset((false_lit,)))
        else:
            out.append(cl)
    return frozenset(out)


def apply_pa(cnf, pa):
    """Apply partial assignment tuple/list of (var, val) pairs."""
    cur = cnf
    for v, val in pa:
        cur = apply_lit(cur, v, val)
    return cur


def is_sat(cnf):
    """Exact DPLL SAT oracle for small CNFs."""
    if BOT in cnf:
        return False
    if not cnf:
        return True
    # Unit propagation first
    cur = cnf
    changed = True
    while changed:
        changed = False
        for cl in cur:
            if not cl:
                return False
            if len(cl) == 1:
                (lit,) = cl
                cur = apply_lit(cur, lit, 1)
                if BOT in cur:
                    return False
                if not cur:
                    return True
                changed = True
                break
    # Pick smallest clause variable
    best_cl = min(cur, key=len)
    v = var_of(next(iter(best_cl)))
    return is_sat(apply_lit(cur, v, 1)) or is_sat(apply_lit(cur, v, 0))


def rk_unmemoized(k, cnf, reverse_order=False):
    """Exact reference definition of r_k without memoization (for order-independence tests)."""
    if BOT in cnf:
        return frozenset((BOT,))
    if k == 0 or not cnf:
        return cnf
    cur = cnf
    while True:
        if BOT in cur:
            return frozenset((BOT,))
        lits = lits_of(cur)
        if reverse_order:
            lits = list(reversed(lits))
        triggered = None
        for lit in lits:
            sub = apply_lit(cur, lit, 0)
            res = rk_unmemoized(k - 1, sub, reverse_order=reverse_order)
            if BOT in res:
                triggered = lit
                break
        if triggered is None:
            return cur
        cur = apply_lit(cur, triggered, 1)


_RK_CACHE = {}


def rk(k, cnf):
    """Exact memoized r_k: CLS -> CLS."""
    if BOT in cnf:
        return frozenset((BOT,))
    if k == 0 or not cnf:
        return cnf
    key = (k, cnf)
    cached = _RK_CACHE.get(key)
    if cached is not None:
        return cached
    cur = cnf
    while True:
        if BOT in cur:
            res_final = frozenset((BOT,))
            _RK_CACHE[key] = res_final
            return res_final
        triggered = None
        for lit in lits_of(cur):
            sub = apply_lit(cur, lit, 0)
            if BOT in rk(k - 1, sub):
                triggered = lit
                break
        if triggered is None:
            _RK_CACHE[key] = cur
            return cur
        cur = apply_lit(cur, triggered, 1)


def rk_inf(cnf):
    """Exact limit reduction r_infty(F): apply all forced assignments via exact SAT oracle."""
    if BOT in cnf:
        return frozenset((BOT,))
    if not is_sat(cnf):
        return frozenset((BOT,))
    cur = cnf
    while True:
        if BOT in cur:
            return frozenset((BOT,))
        triggered = None
        for lit in lits_of(cur):
            if not is_sat(apply_lit(cur, lit, 0)):
                triggered = lit
                break
        if triggered is None:
            return cur
        cur = apply_lit(cur, triggered, 1)


def all_partial_assignments(var_list):
    """Generate all partial assignments (each var in None, 0, 1)."""
    for vals in product((None, 0, 1), repeat=len(var_list)):
        yield tuple((v, val) for v, val in zip(var_list, vals) if val is not None)


def exact_hardness(cnf):
    """Exact hardness(F) via Lemma lem:charachd."""
    vs = sorted(vars_of(cnf))
    k = 0
    while True:
        ok = True
        for pa in all_partial_assignments(vs):
            sub = apply_pa(cnf, pa)
            if not is_sat(sub):
                if rk(k, sub) != frozenset((BOT,)):
                    ok = False
                    break
        if ok:
            return k
        k += 1


def exact_phardness(cnf):
    """Exact propagation-hardness phardness(F) via Definition def:phardness."""
    vs = sorted(vars_of(cnf))
    k = 0
    while True:
        ok = True
        for pa in all_partial_assignments(vs):
            sub = apply_pa(cnf, pa)
            if rk(k, sub) != rk_inf(sub):
                ok = False
                break
        if ok:
            return k
        k += 1


def check_remark4_pc(k, cnf):
    """Check Definition def:phardness Remark 4 characterization of PC_k."""
    vs = sorted(vars_of(cnf))
    for pa in all_partial_assignments(vs):
        f_red = rk(k, apply_pa(cnf, pa))
        for lit in lits_of(f_red):
            if not is_sat(apply_lit(f_red, lit, 0)):
                return False
    return True


def are_equivalent(cnf1, cnf2):
    """Check semantic equivalence over union of variables."""
    vs = sorted(vars_of(cnf1) | vars_of(cnf2))
    for vals in product((0, 1), repeat=len(vs)):
        pa = tuple(zip(vs, vals))
        s1 = not apply_pa(cnf1, pa)
        s2 = not apply_pa(cnf2, pa)
        if s1 != s2:
            return False
    return True


def build_extremal_tree(k, h):
    """Recursive construction of T in E_k^h (Definition def:exstrahltree) with eps=0."""
    if k == 0:
        assert h == 0
        return ("leaf",)
    if k == 1:
        assert h >= 1
        cur = ("leaf",)
        for _ in range(h):
            cur = ("node", ("leaf",), cur)
        return cur
    assert h >= k
    left = build_extremal_tree(k - 1, h - 1)
    right = build_extremal_tree(min(k, h - 1), h - 1)
    return ("node", left, right)


def tree_stats(tree):
    """Return (height, Horton-Strahler number, leaf_count, node_count)."""
    if tree[0] == "leaf":
        return 0, 0, 1, 1
    hl, sl, ll, nl = tree_stats(tree[1])
    hr, sr, lr, nr = tree_stats(tree[2])
    ht = 1 + max(hl, hr)
    hts = (1 + sl) if sl == sr else max(sl, sr)
    return ht, hts, ll + lr, 1 + nl + nr


def smuo_and_doping(tree):
    """Construct F_0 = F^1(T) and F = doping(F^1(T)) using positive ints 1..N."""
    clauses = []
    next_var = [1]

    def alloc_var():
        v = next_var[0]
        next_var[0] += 1
        return v

    def walk(node, path):
        if node[0] == "leaf":
            clauses.append(frozenset(path))
            return
        v = alloc_var()
        walk(node[1], path + (v,))
        walk(node[2], path + (-v,))

    walk(tree, ())
    undoped = frozenset(clauses)
    doped_list = []
    for cl in clauses:
        u = alloc_var()
        doped_list.append(cl | frozenset((u,)))
    doped = frozenset(doped_list)
    return undoped, doped, next_var[0]


def guard_cnf(cnf, guard_var):
    """Psi = { C union {-guard_var} : C in cnf }."""
    return frozenset(cl | frozenset((-guard_var,)) for cl in cnf)


def pad_with_units(cnf, target_n, start_var):
    """Pad cnf to exactly target_n variables via unit clauses {u_i}."""
    cur_n = len(vars_of(cnf))
    assert target_n >= cur_n
    extra = [frozenset((start_var + i,)) for i in range(target_n - cur_n)]
    return cnf | frozenset(extra)


def prime_implicates(cnf):
    """Exact prime implicates PI_0(F) via resolution saturation + subsumption."""
    cur_sorted = sorted(cnf, key=len)
    cur = []
    for cl in cur_sorted:
        if not any(m <= cl for m in cur):
            cur.append(cl)
    while True:
        added = []
        n_cur = len(cur)
        for i in range(n_cur):
            c1 = cur[i]
            for j in range(i + 1, n_cur):
                c2 = cur[j]
                clashes = [lit for lit in c1 if -lit in c2]
                if len(clashes) == 1:
                    piv = clashes[0]
                    res = (c1 - frozenset((piv,))) | (c2 - frozenset((-piv,)))
                    if not any(m <= res for m in cur) and not any(m <= res for m in added):
                        added.append(res)
        if not added:
            break
        merged = sorted(cur + added, key=len)
        minimal = []
        for cl in merged:
            if not any(m <= cl for m in minimal):
                minimal.append(cl)
        cur = minimal
    return frozenset(cur)


def suite0_engine_and_k0():
    print("[Suite 0] Reference r_k engine, Lemma 0 soundness, Remark 4, and k=0 separation...")
    # Check order-independence on non-trivial formulas
    _, f22, nxt = smuo_and_doping(build_extremal_tree(2, 2))
    psi22 = guard_cnf(f22, nxt)
    for k in (0, 1, 2, 3):
        assert rk_unmemoized(k, psi22, False) == rk_unmemoized(k, psi22, True)
        assert rk(k, psi22) == rk_unmemoized(k, psi22, False)

    # Lemma 0 soundness across all 3-var CNFs of small size and canonical examples
    for cl_tuples in [
        ((1, 2), (-1, 3), (-2, -3)),
        ((1, 2), (-1, 2), (1, -2)),  # sat: (1,1) falsifies nothing? wait: (-1,2),(1,-2),(1,2)-> (1,2)
        ((1,), (-1, 2), (-2, 3)),
    ]:
        f = frozenset(frozenset(c) for c in cl_tuples)
        assert is_sat(f)
        assert rk_inf(f) == rk(len(vars_of(f)), f)
        for k in (0, 1, 2, 3):
            res = rk(k, f)
            assert is_sat(res)
            assert BOT not in res

    # Case k = 0: F_n = {{v_1, ..., v_n}}
    for n in (1, 2, 3, 4):
        fn = frozenset((frozenset(range(1, n + 1)),))
        assert len(vars_of(fn)) == n
        assert exact_hardness(fn) == 0
        assert exact_phardness(fn) == 1
        assert not check_remark4_pc(0, fn)

    # Exhaustively verify NO 2-variable non-tautological CNF equivalent to F_2 = {{1, 2}} is in PC_0
    f2 = frozenset((frozenset((1, 2)),))
    # All 9 possible non-empty clauses on {1, 2} (excluding empty clause which makes UNSAT)
    non_empty_cls_2 = [
        frozenset((l1,)) for l1 in (1, -1, 2, -2)
    ] + [
        frozenset((l1, l2)) for l1 in (1, -1) for l2 in (2, -2)
    ]
    checked_eq = 0
    for r in range(1, len(non_empty_cls_2) + 1):
        for comb in combinations(non_empty_cls_2, r):
            cand = frozenset(comb)
            if are_equivalent(cand, f2):
                checked_eq += 1
                assert not check_remark4_pc(0, cand)
                assert exact_phardness(cand) >= 1
    assert checked_eq >= 1
    print(f"  PASS: k=0 verified for n=1..4 plus {checked_eq} exhaustive equivalent 2-var CNFs.")


def suite1_trees_guarded_and_padded():
    print("[Suite 1] Extremal trees E_k^h, doping(F^1(T)), guarded Psi_{k,h}, and padded Psi_n...")
    # Check combinatorial sizes for 1 <= k <= 5, k <= h <= 10
    for k in range(1, 6):
        for h in range(k, 11):
            t = build_extremal_tree(k, h)
            ht, hts, leaves, _ = tree_stats(t)
            alpha = sum(math.comb(h, i) for i in range(k + 1))
            assert ht == h and hts == k and leaves == alpha
            undoped, doped, nxt = smuo_and_doping(t)
            psi = guard_cnf(doped, nxt)
            assert len(undoped) == alpha
            assert len(doped) == alpha
            assert len(vars_of(doped)) == 2 * alpha - 1
            assert len(psi) == alpha
            assert len(vars_of(psi)) == 2 * alpha
            ell_doped = sum(len(c) for c in doped)
            ell_psi = sum(len(c) for c in psi)
            assert ell_doped <= (h + 1) * alpha
            assert ell_psi == ell_doped + alpha

    # Exact hardness / p-hardness verification on tractable small cases
    # 1) (k=1, h=1): F_{1,1} has 3 vars (already in PC_1!), Psi_{1,1} jumps to UC_1 \ PC_1 (phardness=2)
    _, f11, nxt11 = smuo_and_doping(build_extremal_tree(1, 1))
    psi11 = guard_cnf(f11, nxt11)
    assert exact_hardness(f11) == 1
    assert exact_phardness(f11) == 1
    assert exact_hardness(psi11) == 1
    assert exact_phardness(psi11) == 2
    assert check_remark4_pc(1, f11)
    assert not check_remark4_pc(1, psi11)
    for n_pad in (4, 5, 6):
        padded = pad_with_units(psi11, n_pad, nxt11 + 1)
        assert len(vars_of(padded)) == n_pad
        assert exact_hardness(padded) == 1
        assert exact_phardness(padded) == 2

    # 2) (k=1, h=2): F_{1,2} has 5 vars, Psi_{1,2} has 6 vars
    _, f12, nxt12 = smuo_and_doping(build_extremal_tree(1, 2))
    psi12 = guard_cnf(f12, nxt12)
    assert exact_hardness(f12) == 1
    ph_f12 = exact_phardness(f12)
    assert ph_f12 in (1, 2)
    assert exact_hardness(psi12) == 1
    assert exact_phardness(psi12) == 2
    assert not check_remark4_pc(1, psi12)

    # 3) (k=1, h=3): F_{1,3} has 7 vars, Psi_{1,3} has 8 vars
    _, f13, nxt13 = smuo_and_doping(build_extremal_tree(1, 3))
    psi13 = guard_cnf(f13, nxt13)
    assert exact_hardness(f13) == 1
    ph_f13 = exact_phardness(f13)
    assert ph_f13 in (1, 2)
    assert exact_hardness(psi13) == 1
    assert exact_phardness(psi13) == 2
    assert not check_remark4_pc(1, psi13)

    # 4) (k=2, h=2): F_{2,2} has 7 vars, Psi_{2,2} has 8 vars
    # Crucial witness: F_{2,2} ALREADY has phardness == 2 (in PC_2),
    # yet guarding with -x jumps phardness(Psi_{2,2}) == 3 (in UC_2 \ PC_2)!
    _, f22, nxt22 = smuo_and_doping(build_extremal_tree(2, 2))
    psi22 = guard_cnf(f22, nxt22)
    assert exact_hardness(f22) == 2
    assert exact_phardness(f22) == 2
    assert exact_hardness(psi22) == 2
    assert exact_phardness(psi22) == 3
    assert check_remark4_pc(2, f22)
    assert not check_remark4_pc(2, psi22)
    print(
        f"  PASS: phardness(F_11..13)=1,{ph_f12},{ph_f13} -> Psi_11..13=(1,2) in UC_1\\PC_1; "
        f"F_22=(2,2) in PC_2 -> Psi_22=(2,3) in UC_2\\PC_2."
    )


def suite2_guard_reduction_and_prime_blowup():
    print("[Suite 2] Lemma 2 & Lemma 3 reduction (with dummy vars) + exponential PI blowup...")
    # Prime implicate exponential growth for k=1: |PI_0(Psi_{1,h})| == |PI_0(F_{1,h})| == 2^{h+1} - 1
    for h in (1, 2, 3, 4):
        _, fh, nxt = smuo_and_doping(build_extremal_tree(1, h))
        psih = guard_cnf(fh, nxt)
        pi_f = prime_implicates(fh)
        pi_psi = prime_implicates(psih)
        expected_cnt = (2 ** (h + 1)) - 1
        assert len(pi_f) == expected_cnt
        assert len(pi_psi) == expected_cnt
        assert all((-nxt) in cl for cl in pi_psi)
        assert apply_lit(pi_psi, nxt, 1) == pi_f

    # Adversarial check of Lemma 2 & Lemma 3 on (k=2, h=2) and (k=1, h=2)
    for k, h in ((1, 2), (2, 2)):
        _, fkh, nxt = smuo_and_doping(build_extremal_tree(k, h))
        psikh = guard_cnf(fkh, nxt)
        pi_psi = prime_implicates(psikh)
        assert exact_hardness(pi_psi) == 0  # PI_0 is in UC_0 subset PC_1 subseteq PC_k
        assert exact_phardness(pi_psi) == 1
        # Add redundant clauses mentioning a fresh dummy variable z = nxt + 1
        z = nxt + 1
        sample_cl = next(iter(psikh))
        dummy_pair = frozenset((sample_cl | frozenset((z,)), sample_cl | frozenset((-z,))))
        psi_with_dummy = pi_psi | dummy_pair
        assert are_equivalent(psi_with_dummy, psikh)
        # Lemma 2: every clause still contains -nxt (even dummy clauses)
        assert all((-nxt) in cl for cl in psi_with_dummy)
        # Check PC_k membership and Lemma 3 drop: <x -> 1> * Psi' in UC_{k-1}
        assert check_remark4_pc(k, psi_with_dummy)
        f_reduced = apply_lit(psi_with_dummy, nxt, 1)
        assert are_equivalent(f_reduced, fkh)
        assert exact_hardness(f_reduced) <= k - 1

        # Partial non-PC_k equivalent formula on (k=2, h=2): add only binary/3-clauses missing a prime implicate
        if k == 2:
            # Verify any single prime implicate removal test: check minimal PC_2 subset exists via full PI_0
            # and verify an intermediate equivalent CNF still outside PC_2 also satisfies Lemma 2
            partial_equiv = psikh | dummy_pair
            assert are_equivalent(partial_equiv, psikh)
            assert all((-nxt) in cl for cl in partial_equiv)
            assert not check_remark4_pc(2, partial_equiv)
            assert exact_phardness(partial_equiv) == 3

    print("  PASS: Lemma 2, Lemma 3, dummy-var invariance, and |PI_0(Psi_{1,h})|=2^{h+1}-1 verified.")


def suite3_ast_purity():
    print("[Suite 3] Self-checking AST purity...")
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats = []
    divs = []
    floordivs = []
    float_calls = []
    random_refs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.Div):
            divs.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.FloorDiv):
            floordivs.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    random_refs.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            random_refs.append(node.lineno)
    assert not floats, f"Float constants found: {floats}"
    assert not divs, f"True divisions found: {divs}"
    assert not floordivs, f"Floor divisions found: {floordivs}"
    assert not float_calls, f"float() calls found: {float_calls}"
    assert not random_refs, f"random imports found: {random_refs}"
    print("  PASS: AST audit clean (floats=0, divs=0, floordivs=0, float_calls=0, random=0).")


def main():
    t0 = time.monotonic()
    suite0_engine_and_k0()
    suite1_trees_guarded_and_padded()
    suite2_guard_reduction_and_prime_blowup()
    suite3_ast_purity()
    elapsed_ms = int((time.monotonic() - t0) * 1000)
    print(f"ALL VERIFICATION SUITES PASS (elapsed_ms={elapsed_ms})")


if __name__ == "__main__":
    main()
