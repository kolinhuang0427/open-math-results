"""Exact zero-float verifier for the refutation of weak preservation of inverse
limits of surjective omega-cochains of finite sets by S_{ID,DIS,CM}
(Schroder & Pattinson, STACS 2009, LIPIcs 3:673-684, Example 3.3, p. 681).
"""

import ast
import pathlib


def subsets(universe):
    items = tuple(universe)
    n = len(items)
    out = []
    for mask in range(1 << n):
        s = frozenset(items[i] for i in range(n) if (mask >> i) & 1)
        out.append(s)
    return tuple(out)


def satisfies_star(f, subs):
    for a in subs:
        if not f[a].issubset(a):
            return False
    for a in subs:
        fa = f[a]
        for b in subs:
            if f[b].issubset(a):
                if not (fa & b).issubset(f[b]):
                    return False
    return True


def satisfies_axioms_id_dis_cm(f, subs):
    for a in subs:
        if not f[a].issubset(a):
            return False
    for a in subs:
        fa = f[a]
        for b in subs:
            if not f[a | b].issubset(fa | f[b]):
                return False
            if fa.issubset(b):
                if not f[a & b].issubset(fa):
                    return False
    return True


def satisfies_rm(f, subs):
    for a in subs:
        fa = f[a]
        for b in subs:
            if fa & b:
                if not f[a & b].issubset(fa):
                    return False
    return True


def satisfies_cem(f, subs):
    return all(len(f[a]) <= 1 for a in subs)


def satisfies_serial(f, subs):
    return all((len(f[a]) >= 1) for a in subs if a)


def apply_S(g, f, target_subs):
    # (Sg)(f)(B) = g[f(g^{-1}[B])]
    out = {}
    for b in target_subs:
        pre = frozenset(x for x, gx in g.items() if gx in b)
        out[b] = frozenset(g[y] for y in f[pre])
    return out


def p_map(n):
    # p_n : {0..n+1} -> {0..n}, identity on 0..n, n+1 -> n
    g = {i: i for i in range(n + 1)}
    g[n + 1] = n
    return g


def f_max(n):
    subs = subsets(range(n + 1))
    out = {}
    for s in subs:
        if not s:
            out[s] = frozenset()
        else:
            out[s] = frozenset((max(s),))
    return out, subs


def check_equivalence_exhaustive_small():
    # Exhaustive check on |X| = 0, 1, and ID-restricted on |X| = 2.
    # For |X| = 2, |P(X)| = 4, and for each A there are 2^|A| choices satisfying ID:
    # 1 * 2 * 2 * 4 = 16 total ID-functions. Check all 256 pairs? For non-ID, ID fails on both sides.
    checked = 0
    for k in (0, 1, 2):
        dom = tuple(range(k))
        subs = subsets(dom)
        # Check all functions satisfying ID (if ID fails, both predicates are False immediately).
        choices_per_a = [subsets(a) for a in subs]

        def rec(idx, cur):
            nonlocal checked
            if idx == len(subs):
                s_ok = satisfies_star(cur, subs)
                a_ok = satisfies_axioms_id_dis_cm(cur, subs)
                assert s_ok == a_ok, (k, cur, s_ok, a_ok)
                checked += 1
                return
            a = subs[idx]
            for val in choices_per_a[idx]:
                cur[a] = val
                rec(idx + 1, cur)

        rec(0, {})
    return checked


def check_subfunctor_closure_3_to_2():
    # Test all surjective and non-surjective maps g : {0,1,2} -> {0,1} on linear-order max
    # and on a non-total-order ID+DIS+CM selection function on {0,1,2}.
    dom3 = (0, 1, 2)
    subs3 = subsets(dom3)
    subs2 = subsets((0, 1))
    f_list = []
    # 1) max on 0 < 1 < 2
    f_list.append({s: (frozenset((max(s),)) if s else frozenset()) for s in subs3})
    # 2) min on 0 < 1 < 2
    f_list.append({s: (frozenset((min(s),)) if s else frozenset()) for s in subs3})
    # 3) partial order with 0 < 2, 1 < 2 (minimal elements)
    f_po = {}
    for s in subs3:
        if (0 in s) or (1 in s):
            f_po[s] = s & frozenset((0, 1))
        else:
            f_po[s] = s
    f_list.append(f_po)
    # 4) constant empty selection function
    f_list.append({s: frozenset() for s in subs3})
    # 5) 0 best, {1,2} both selected
    f_tie = {}
    for s in subs3:
        if 0 in s:
            f_tie[s] = frozenset((0,))
        else:
            f_tie[s] = s
    f_list.append(f_tie)

    count = 0
    for f in f_list:
        assert satisfies_star(f, subs3)
        assert satisfies_axioms_id_dis_cm(f, subs3)
        for v0 in (0, 1):
            for v1 in (0, 1):
                for v2 in (0, 1):
                    g = {0: v0, 1: v1, 2: v2}
                    sf = apply_S(g, f, subs2)
                    assert satisfies_star(sf, subs2)
                    assert satisfies_axioms_id_dis_cm(sf, subs2)
                    count += 1
    return count


def check_cochain_and_coherence(max_n=5):
    f_all = {}
    subs_all = {}
    for n in range(max_n + 2):
        fn, subs = f_max(n)
        assert satisfies_star(fn, subs)
        assert satisfies_axioms_id_dis_cm(fn, subs)
        assert satisfies_rm(fn, subs)
        assert satisfies_cem(fn, subs)
        assert satisfies_serial(fn, subs)
        f_all[n] = fn
        subs_all[n] = subs

    coherence_checks = 0
    for n in range(max_n + 1):
        pn = p_map(n)
        assert set(pn.values()) == set(range(n + 1))
        pushed = apply_S(pn, f_all[n + 1], subs_all[n])
        for s in subs_all[n]:
            assert pushed[s] == f_all[n][s], (n, s, pushed[s], f_all[n][s])
            coherence_checks += 1
    return coherence_checks


def check_limit_preimages_and_truncations(max_m=8):
    # Elements represented as 0..max_m-1 and "omega"
    omega = "omega"
    elements = tuple(range(max_m)) + (omega,)

    def pi(n, x):
        return n if x == omega else min(x, n)

    # Check p_n(pi_{n+1}(x)) == pi_n(x) and surjectivity of pi_n
    for n in range(max_m):
        pn = p_map(n)
        img = set()
        for x in elements:
            assert pn[pi(n + 1, x)] == pi(n, x)
            img.add(pi(n, x))
        assert img == set(range(n + 1))

    # Check exact preimages pi_1^{-1}[{0}] = {0} and pi_{k+2}^{-1}[{k,k+1}] = {k,k+1}
    pre0 = frozenset(x for x in elements if pi(1, x) == 0)
    assert pre0 == frozenset((0,))
    for k in range(max_m - 2):
        prek = frozenset(x for x in elements if pi(k + 2, x) in (k, k + 1))
        assert prek == frozenset((k, k + 1)), (k, prek)

    # On N_M = {0..M-1}, enumerate every candidate subset Z = f(N_M) and verify
    # that CM against {0} (if Z empty) and {k, k+1} (for 0 <= k <= M-2) leaves ONLY Z = {M-1}.
    for m in range(1, max_m + 1):
        nm = frozenset(range(m))
        survivors = []
        for mask in range(1 << m):
            z = frozenset(i for i in range(m) if (mask >> i) & 1)
            ok = True
            # Step 3: for 0 <= k <= m-2, f({k,k+1}) = {k+1} <= nm => z & {k,k+1} <= {k+1}
            for k in range(m - 1):
                pair = frozenset((k, k + 1))
                f_pair = frozenset((k + 1,))
                if f_pair.issubset(nm):
                    if not (z & pair).issubset(f_pair):
                        ok = False
                        break
            # Step 4: if z <= {0}, then f({0}) & nm <= z
            if ok and z.issubset(frozenset((0,))):
                if not (frozenset((0,)) & nm).issubset(z):
                    ok = False
            if ok:
                survivors.append(z)
        assert survivors == [frozenset((m - 1,))], (m, survivors)
    return max_m


def check_ast_zero_float():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    divs = [n for n in ast.walk(tree) if isinstance(n, (ast.Div, ast.FloorDiv))]
    fcalls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    assert not floats and not divs and not fcalls, (floats, divs, fcalls)


def main():
    check_ast_zero_float()
    eq_checked = check_equivalence_exhaustive_small()
    closure_checked = check_subfunctor_closure_3_to_2()
    coherence_checked = check_cochain_and_coherence(max_n=5)
    max_m = check_limit_preimages_and_truncations(max_m=8)
    print(
        f"PASS eq_id_funcs={eq_checked} closure_maps={closure_checked} "
        f"coherence_checks={coherence_checked} truncation_max_m={max_m} "
        f"axioms=ID,DIS,CM,RM,CEM,serial ast=clean"
    )


if __name__ == "__main__":
    main()
