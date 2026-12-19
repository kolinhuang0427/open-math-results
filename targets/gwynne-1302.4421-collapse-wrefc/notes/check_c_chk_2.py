"""Independent exact-arithmetic verifier for targets/gwynne-1302.4421-collapse-wrefc.

Written solely from arXiv:1302.4421v3 (main.tex) and PROOF.md,
without reading the author's verify.py or notes/.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/gwynne-1302.4421-collapse-wrefc/notes/check_c_chk_2.py
"""

import ast
import itertools
import sys


# Literals: nonzero ints. Original vars in W = {1..n}.
# Aux vars allocated deterministically > 1000.

def is_taut(C):
    return any(-x in C for x in C)


def apply_pa(F, pa):
    """pa: dict var -> 0/1."""
    out = set()
    for C in F:
        sat = False
        rem = []
        for x in C:
            v = abs(x)
            if v in pa:
                if (x > 0 and pa[v] == 1) or (x < 0 and pa[v] == 0):
                    sat = True
                    break
            else:
                rem.append(x)
        if not sat:
            out.add(frozenset(rem))
    return frozenset(out)


def unit_prop(F):
    """Exact r_1(F). Returns (bot_derived: bool, remaining_F, forced_pa)."""
    cur = set(F)
    forced = {}
    while True:
        if frozenset() in cur:
            return True, frozenset([frozenset()]), forced
        unit = None
        for C in cur:
            if len(C) == 1:
                unit = next(iter(C))
                break
        if unit is None:
            return False, frozenset(cur), forced
        v = abs(unit)
        val = 1 if unit > 0 else 0
        if v in forced:
            if forced[v] != val:
                return True, frozenset([frozenset()]), forced
        forced[v] = val
        nxt = set()
        for C in cur:
            if unit in C:
                continue
            if -unit in C:
                c2 = C - {-unit}
                if not c2:
                    return True, frozenset([frozenset()]), forced
                nxt.add(c2)
            else:
                nxt.add(C)
        cur = nxt


def asymmetric_k_res_derives_bot(F, k):
    """Exact saturation of asymmetric k-resolution (min(|E1|,|E2|) <= k)."""
    cur = set(F)
    if frozenset() in cur:
        return True
    while True:
        short = [C for C in cur if len(C) <= k]
        added = set()
        all_cl = list(cur)
        for B in short:
            for D in all_cl:
                clashes = [x for x in B if -x in D]
                if len(clashes) == 1:
                    x = clashes[0]
                    res = (B - {x}) | (D - {-x})
                    if not res:
                        return True
                    if res not in cur:
                        added.add(res)
        if not added:
            return False
        cur |= added


def build_tk(F, k):
    """Construct t_k(F, V) directly from PROOF.md (R0)-(R6)."""
    if frozenset() in F:
        return frozenset([frozenset()]), set(), {}
    if not F:
        return frozenset(), set(), {}
    W = sorted({abs(x) for C in F for x in C})
    lits_W = [v for v in W] + [-v for v in W]

    # All non-tautological clauses C over W with |C| <= k
    Ck = []
    for sz in range(k + 1):
        for comb in itertools.combinations(W, sz):
            for signs in itertools.product((1, -1), repeat=sz):
                Ck.append(frozenset(v * s for v, s in zip(comb, signs)))

    # Allocate fresh aux vars
    nxt_v = max(W) + 1
    d_var = {}
    u_var = {}
    for C in Ck:
        d_var[C] = nxt_v
        nxt_v += 1
    for C in Ck:
        for ell in lits_W:
            u_var[(C, ell)] = nxt_v
            nxt_v += 1

    cls = set()
    # (R0)
    for D in F:
        assert not is_taut(D)
        cls.add(D)
    cls.add(frozenset([-d_var[frozenset()]]))
    # (R1)
    for C in Ck:
        for ell in C:
            cls.add(frozenset([u_var[(C, ell)]]))
    # (R2)
    nonempty_Ck = [B for B in Ck if len(B) >= 1]
    for C in Ck:
        for B in nonempty_Ck:
            nb = -d_var[B]
            for l0 in B:
                out = {nb, u_var[(C, -l0)]}
                for l in B:
                    if l != l0:
                        out.add(-u_var[(C, l)])
                cl = frozenset(out)
                assert not is_taut(cl)
                cls.add(cl)
    # (R3)
    for C in Ck:
        for D in F:
            for l0 in D:
                out = {u_var[(C, -l0)]}
                for l in D:
                    if l != l0:
                        out.add(-u_var[(C, l)])
                cl = frozenset(out)
                assert not is_taut(cl)
                cls.add(cl)
    # (R4)
    for C in Ck:
        dc = d_var[C]
        for x in W:
            cl = frozenset([-u_var[(C, x)], -u_var[(C, -x)], dc])
            assert not is_taut(cl)
            cls.add(cl)
    # (R5)
    for C in Ck:
        for ell in lits_W:
            cl = frozenset([ell, u_var[(C, ell)]])
            assert not is_taut(cl)
            cls.add(cl)
    # (R6)
    for C in Ck:
        dc = d_var[C]
        if C:
            cls.add(frozenset({-dc} | C))
            for ell in C:
                cls.add(frozenset([-ell, dc]))
        for ell in lits_W:
            uc = u_var[(C, ell)]
            cls.add(frozenset([-dc, uc]))
            cls.add(frozenset([-uc, dc, -ell]))
    return frozenset(cls), set(W), {"d": d_var, "u": u_var}


def eval_clause(C, env):
    return any((env[abs(x)] == 1) if x > 0 else (env[abs(x)] == 0) for x in C)


def eval_lit(ell, env):
    return (env[abs(ell)] == 1) if ell > 0 else (env[abs(ell)] == 0)


def verify_unique_extension(F, tk, W, aux):
    """For every tau on W: if tau |= F then unique extension satisfies tk; else NO extension satisfies tk."""
    if not W:
        return
    Wl = sorted(W)
    n_models = 0
    for vals in itertools.product((0, 1), repeat=len(Wl)):
        tau = dict(zip(Wl, vals))
        f_sat = all(eval_clause(D, tau) for D in F)
        # Apply tau to tk and run unit propagation (should immediately settle all aux vars uniquely!)
        tk_r = apply_pa(tk, tau)
        bot, rem, forced = unit_prop(tk_r)
        if not f_sat:
            assert bot
        else:
            assert not bot
            assert len(rem) == 0, f"Aux vars not uniquely forced by r_1: rem={rem}"
            # Verify forced values match exact intended semantics
            for C, dv in aux["d"].items():
                exp = 1 if eval_clause(C, tau) else 0
                assert forced[dv] == exp
            for (C, ell), uv in aux["u"].items():
                exp = 1 if (eval_clause(C, tau) or not eval_lit(ell, tau)) else 0
                assert forced[uv] == exp
            n_models += 1
    return n_models


def test_instances():
    # 1. Trivial empty and {bot}
    for F in (frozenset(), frozenset([frozenset()])):
        tk, W, aux = build_tk(F, 2)
        assert tk == F

    # 2. A_2 with k=2 and bonus k=1
    A2 = frozenset([
        frozenset([1, 2]), frozenset([1, -2]),
        frozenset([-1, 2]), frozenset([-1, -2]),
    ])
    for k in (1, 2):
        tk, W, aux = build_tk(A2, k)
        verify_unique_extension(A2, tk, W, aux)
        bot, _, _ = unit_prop(tk)
        assert bot

    # 3. A_3 with k=3 (fails k-res at k=2, passes r_1(t_3))
    A3 = frozenset(
        frozenset(v * s for v, s in zip((1, 2, 3), signs))
        for signs in itertools.product((1, -1), repeat=3)
    )
    assert not asymmetric_k_res_derives_bot(A3, 2)
    assert asymmetric_k_res_derives_bot(A3, 3)
    tk3, W3, aux3 = build_tk(A3, 3)
    verify_unique_extension(A3, tk3, W3, aux3)
    assert unit_prop(tk3)[0]

    # 4. Asymmetric long clause |D|=4 > k=2 (exercises Rule R3!)
    F_long = frozenset([
        frozenset([1, 2, 3, 4]),
        frozenset([-1, 5]), frozenset([-1, -5]),
        frozenset([-2, 5]), frozenset([-2, -5]),
        frozenset([-3, 5]), frozenset([-3, -5]),
        frozenset([-4, 5]), frozenset([-4, -5]),
    ])
    assert not unit_prop(F_long)[0]
    assert asymmetric_k_res_derives_bot(F_long, 2)
    tkl, Wl, auxl = build_tk(F_long, 2)
    verify_unique_extension(F_long, tkl, Wl, auxl)
    assert unit_prop(tkl)[0]

    # 5. Satisfiable 4-var formula G: test ALL 3^4 = 81 partial assignments!
    G = frozenset([
        frozenset([1, 2, 3]),
        frozenset([1, 2, -3]),
        frozenset([1, -2, 4]),
        frozenset([-1, 2, 4]),
        frozenset([-1, -2, -3]),
        frozenset([-1, -2, 3]),
        frozenset([-4, 1]),
    ])
    tkg, Wg, auxg = build_tk(G, 2)
    n_mod = verify_unique_extension(G, tkg, Wg, auxg)
    unsat_pa = 0
    sat_pa = 0
    for vals in itertools.product((None, 0, 1), repeat=4):
        pa = {i + 1: val for i, val in enumerate(vals) if val is not None}
        g_pa = apply_pa(G, pa)
        kres = asymmetric_k_res_derives_bot(g_pa, 2)
        tk_pa = apply_pa(tkg, pa)
        r1_bot = unit_prop(tk_pa)[0]
        if kres:
            assert r1_bot
            unsat_pa += 1
        else:
            # Verify whether g_pa is truly SAT
            rem_v = sorted({abs(x) for C in g_pa for x in C})
            if any(all(eval_clause(C, dict(zip(rem_v, vv))) for C in g_pa) for vv in itertools.product((0, 1), repeat=len(rem_v))):
                assert not r1_bot
                sat_pa += 1

    # 6. Non-subset V (containing external var 99 not in W)
    H = frozenset([
        frozenset([-4, 1, 2]), frozenset([-4, 1, -2]),
        frozenset([-4, -1, 2]), frozenset([-4, -1, -2]),
    ])
    tkh, Wh, auxh = build_tk(H, 2)
    verify_unique_extension(H, tkh, Wh, auxh)
    ext_checked = 0
    for v4 in (1,):
        for v99 in (None, 0, 1):
            pa = {4: v4} if v99 is None else {4: v4, 99: v99}
            assert asymmetric_k_res_derives_bot(apply_pa(H, pa), 2)
            assert unit_prop(apply_pa(tkh, pa))[0]
            ext_checked += 1

    return len(tk3), len(tkl), n_mod, unsat_pa, sat_pa, ext_checked


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    s3, sl, nmod, upa, spa, ext = test_instances()
    print(f"[OK] A2(k=1,2), A3(k=3, cls={s3}), F_long(|D|=4>k=2, cls={sl})")
    print(f"[OK] G(models={nmod}, k-res-unsat={upa}, sat={spa}), non-subset V(ext={ext})")
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
