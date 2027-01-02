"""Standalone pure-integer verifier for targets/eguia-soulignac-dmtcs2015-disimplicial-elim.

Checks the NP-completeness reduction from 3-SAT to Perfect Disimplicial
Elimination Digraphs (PDED), resolving Eguia & Soulignac, DMTCS 17(2):101-118
(2015), Section 6, p. 116 (doi:10.46298/dmtcs.2131).

Uses literal VoR definitions (pp. 104-105, 108, 116):
- Digraph D = (V, E), E <= V x V (our D(phi) is simple, loop-free, oriented).
- Arc v -> w is disimplicial iff N^-(w) x N^+(v) <= E.
- Elimination sequence S = (v_1 -> w_1, ..., v_k -> w_k) deletes both {v_i, w_i}
  at step i, requiring v_i -> w_i disimplicial in D \\ {v_1,w_1,...,v_{i-1},w_{i-1}}.
- D is PDED iff some valid S leaves D \\ V(S) with no arcs.
"""

import ast
import signal
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_calls = {"pow", "eval", "exec", "input", "compile", "__import__"}
    forbidden_names = {"float", "complex", "argv"}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports or alias.asname is not None:
                    raise AssertionError("forbidden import: " + alias.name)
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("forbidden arithmetic operator")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError("forbidden numeric constant")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            raise AssertionError("forbidden attr: " + node.attr)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
    node_count = sum(1 for _ in ast.walk(tree))
    line_count = len(src.splitlines())
    return line_count, node_count


class LCG:
    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_u31(self):
        self.state = (self.state * 1103515245 + 12345) & 0x7FFFFFFF
        return self.state

    def randbelow(self, n):
        return ((self.next_u31() >> 8) * n) >> 23

    def randint(self, lo, hi):
        return lo + self.randbelow(hi - lo + 1)

    def choice(self, seq):
        return seq[self.randbelow(len(seq))]

    def sample(self, seq, k):
        pool = list(seq)
        out = []
        for _ in range(k):
            idx = self.randbelow(len(pool))
            out.append(pool.pop(idx))
        return out


def pure_lit_preprocess(clauses, nvars):
    """Poly-time pure-literal elimination: returns ('SAT', []), ('UNSAT', None),
    or ('REDUCED', (new_clauses, new_nvars))."""
    cls = [tuple(c) for c in clauses]
    while True:
        if not cls:
            return ("SAT", [])
        if any(len(c) == 0 for c in cls):
            return ("UNSAT", None)
        pos = {lit for c in cls for lit in c if lit > 0}
        neg = {-lit for c in cls for lit in c if lit < 0}
        pure_pos = pos - neg
        pure_neg = neg - pos
        if not pure_pos and not pure_neg:
            break
        sat_lits = pure_pos | {-v for v in pure_neg}
        cls = [c for c in cls if not any(lit in sat_lits for lit in c)]
    used = sorted({abs(lit) for c in cls for lit in c})
    remap = {v: i + 1 for i, v in enumerate(used)}
    new_cls = [tuple((1 if lit > 0 else -1) * remap[abs(lit)] for lit in c) for c in cls]
    return ("REDUCED", (new_cls, len(used)))


def build_pded(clauses, nvars, nq=7, ns=4, include_b_to_d=True, include_c_guards=True, split_d=False):
    """Construct D(phi). Default flags yield the exact reduction digraph;
    non-default flags produce negative-control variants."""
    V = []
    E = set()
    vset = set()

    def add_v(name):
        if name not in vset:
            vset.add(name)
            V.append(name)

    def lit_v(lit):
        return "t" + str(lit) if lit > 0 else "f" + str(-lit)

    d_list = []
    for i in range(1, nvars + 1):
        h = "h" + str(i)
        t = "t" + str(i)
        f = "f" + str(i)
        for v in (h, t, f):
            add_v(v)
        E.add((h, t))
        E.add((h, f))
        if split_d:
            dt = "dt" + str(i)
            df = "df" + str(i)
            add_v(dt)
            add_v(df)
            E.add((t, dt))
            E.add((f, df))
            d_list.append(dt)
            d_list.append(df)
        else:
            d = "d" + str(i)
            add_v(d)
            E.add((t, d))
            E.add((f, d))
            d_list.append(d)

    for j, raw_cl in enumerate(clauses):
        cl = list(raw_cl)
        assert 1 <= len(cl) <= 3
        while len(cl) < 3:
            cl.append(cl[-1])
        c = ["c" + str(j) + "_" + str(k) for k in range(3)]
        g = ["g" + str(j) + "_" + str(k) for k in range(3)]
        w = ["w" + str(j) + "_" + str(k) for k in range(3)]
        q = ["q" + str(j) + "_" + str(r) for r in range(nq)]
        s = ["s" + str(j) + "_" + str(r) for r in range(ns)]
        b = "b" + str(j)
        verts = c + w + q + s + [b] + (g if include_c_guards else [])
        for v in verts:
            add_v(v)
        for k in range(3):
            kp1 = (k + 1) % 3
            lv = lit_v(cl[k])
            E.add((c[k], c[kp1]))
            E.add((lv, c[k]))
            E.add((w[k], b))
            if include_c_guards:
                E.add((w[k], c[k]))
                E.add((g[k], c[k]))
                for r in range(nq):
                    E.add((g[k], q[r]))
            for r in range(nq):
                E.add((c[k], q[r]))
                E.add((w[k], q[r]))
            for r in range(ns):
                E.add((w[k], s[r]))
        for r in range(ns):
            E.add((b, s[r]))
        if include_b_to_d:
            for d in d_list:
                E.add((b, d))

    if include_b_to_d and include_c_guards and not split_d:
        assert len(V) == 4 * nvars + (10 + nq + ns) * len(clauses)
        assert len(E) <= 4 * nvars + (15 + 9 * nq + 4 * ns + nvars) * len(clauses)
    for u, v in E:
        assert u != v
        assert (v, u) not in E
    return V, E


def is_disimplicial_literal(alive, E, u, v):
    """Literal VoR test: u -> v in E and N^-(v) x N^+(u) <= E."""
    if u not in alive or v not in alive or (u, v) not in E:
        return False
    in_v = [x for x in alive if (x, v) in E]
    out_u = [y for y in alive if (u, y) in E]
    for x in in_v:
        for y in out_u:
            if (x, y) not in E:
                return False
    return True


def make_adj(V, E):
    idx = {v: i for i, v in enumerate(V)}
    n = len(V)
    ao = [0] * n
    ai = [0] * n
    for u, v in E:
        iu = idx[u]
        iv = idx[v]
        ao[iu] |= 1 << iv
        ai[iv] |= 1 << iu
    return idx, ao, ai


def disimp_arcs(ao, ai, mask):
    res = []
    m = mask
    while m:
        lsb = m & -m
        u = lsb.bit_length() - 1
        m ^= lsb
        out_u = ao[u] & mask
        om = out_u
        while om:
            lsb2 = om & -om
            v = lsb2.bit_length() - 1
            om ^= lsb2
            in_v = ai[v] & mask
            ok = True
            xm = in_v
            while xm:
                lsb3 = xm & -xm
                x = lsb3.bit_length() - 1
                xm ^= lsb3
                if (ao[x] & out_u) != out_u:
                    ok = False
                    break
            if ok:
                res.append((u, v))
    return res


def has_any_arc(ao, mask):
    m = mask
    while m:
        lsb = m & -m
        u = lsb.bit_length() - 1
        m ^= lsb
        if ao[u] & mask:
            return True
    return False


def verify_sequence(V, E, seq):
    alive = set(V)
    for u, v in seq:
        assert is_disimplicial_literal(alive, E, u, v)
        alive.remove(u)
        alive.remove(v)
    for u in alive:
        for v in alive:
            assert (u, v) not in E


def construct_sat_witness(clauses, nvars, assign, nq=7, ns=4):
    V, E = build_pded(clauses, nvars, nq=nq, ns=ns)
    alive = set(V)
    seq = []

    def fire(u, v):
        assert is_disimplicial_literal(alive, E, u, v)
        seq.append((u, v))
        alive.remove(u)
        alive.remove(v)

    def lit_v(lit):
        return "t" + str(lit) if lit > 0 else "f" + str(-lit)

    true_lits = set()
    false_lits = []
    for i in range(1, nvars + 1):
        si = str(i)
        if assign[i - 1]:
            fire("h" + si, "t" + si)
            true_lits.add("t" + si)
            false_lits.append(("f" + si, "d" + si))
        else:
            fire("h" + si, "f" + si)
            true_lits.add("f" + si)
            false_lits.append(("t" + si, "d" + si))

    k_chosen = []
    for j, raw_cl in enumerate(clauses):
        cl = list(raw_cl)
        while len(cl) < 3:
            cl.append(cl[-1])
        kj = -1
        for k in range(3):
            if lit_v(cl[k]) in true_lits:
                kj = k
                break
        assert kj >= 0
        k_chosen.append(kj)
        sj = str(j)
        fire("g" + sj + "_" + str(kj), "c" + sj + "_" + str(kj))
        fire("w" + sj + "_" + str(kj), "b" + sj)

    for lv, d in false_lits:
        fire(lv, d)

    for j, kj in enumerate(k_chosen):
        sj = str(j)
        k1 = (kj + 1) % 3
        k2 = (kj + 2) % 3
        fire("g" + sj + "_" + str(k1), "c" + sj + "_" + str(k1))
        fire("g" + sj + "_" + str(k2), "c" + sj + "_" + str(k2))
        fire("w" + sj + "_" + str(k1), "s" + sj + "_0")
        fire("w" + sj + "_" + str(k2), "q" + sj + "_0")

    verify_sequence(V, E, seq)
    return seq


def check_invariants(V, idx, mask, da, nvars, m, nq=7, ns=4):
    def alive(name):
        return bool((mask >> idx[name]) & 1)

    for j in range(m):
        sj = str(j)
        for k in range(3):
            if alive("c" + sj + "_" + str(k)):
                assert alive("g" + sj + "_" + str(k))
                q_alive = 0
                for r in range(nq):
                    if alive("q" + sj + "_" + str(r)):
                        q_alive += 1
                assert q_alive >= 1
        if alive("b" + sj):
            s_alive = 0
            for r in range(ns):
                if alive("s" + sj + "_" + str(r)):
                    s_alive += 1
            assert s_alive >= 1
    for i in range(1, nvars + 1):
        si = str(i)
        if alive("d" + si):
            assert alive("t" + si) or alive("f" + si)
    for u, v in da:
        un = V[u]
        vn = V[v]
        if un.startswith("b") and vn.startswith("d"):
            raise AssertionError("L2(c) violated: " + un + " -> " + vn)
        if (un.startswith("t") or un.startswith("f")) and vn.startswith("c"):
            var_i = un[1:]
            assert not alive("d" + var_i)


def exhaustive_pded(V, E):
    idx, ao, ai = make_adj(V, E)
    n = len(V)
    memo = {}

    def dfs(mask):
        if mask in memo:
            return memo[mask]
        if not has_any_arc(ao, mask):
            memo[mask] = []
            return []
        for u, v in disimp_arcs(ao, ai, mask):
            r = dfs(mask & ~(1 << u) & ~(1 << v))
            if r is not None:
                memo[mask] = [(V[u], V[v])] + r
                return memo[mask]
        memo[mask] = None
        return None

    return dfs((1 << n) - 1), len(memo)


def sat_assignment(clauses, nvars):
    for a in range(1 << nvars):
        assign = [bool((a >> i) & 1) for i in range(nvars)]
        ok = True
        for cl in clauses:
            if not any(assign[abs(lit) - 1] == (lit > 0) for lit in cl):
                ok = False
                break
        if ok:
            return assign
    return None


def main():
    signal.alarm(30)
    line_count, node_count = ast_self_audit()
    rng = LCG(20270101)

    # 0. Cross-check bitmask disimp_arcs against literal VoR definition on 1var_SAT
    Vc, Ec = build_pded([(1, 1, 1)], 1, nq=2, ns=1)
    idxc, aoc, aic = make_adj(Vc, Ec)
    fullc = (1 << len(Vc)) - 1
    bm_da = sorted((Vc[u], Vc[v]) for u, v in disimp_arcs(aoc, aic, fullc))
    lit_da = sorted((u, v) for u, v in Ec if is_disimplicial_literal(set(Vc), Ec, u, v))
    assert bm_da == lit_da
    # Also cross-check after deleting h1, t1
    alive2 = set(Vc) - {"h1", "t1"}
    m2 = fullc & ~(1 << idxc["h1"]) & ~(1 << idxc["t1"])
    assert sorted((Vc[u], Vc[v]) for u, v in disimp_arcs(aoc, aic, m2)) == sorted(
        (u, v) for u, v in Ec if is_disimplicial_literal(alive2, Ec, u, v)
    )

    # 1. Exact exhaustive PDED checks (6 cases)
    exact_cases = [
        ("m0_n0", [], 0),
        ("m0_n1", [], 1),
        ("m0_n2", [], 2),
        ("1var_SAT", [(1, 1, 1)], 1),
        ("1var_UNSAT", [(1, 1, 1), (-1, -1, -1)], 1),
        ("1var_UNSAT_short", [(1,), (-1,)], 1),
    ]
    exact_states = {}
    for name, cls, nv in exact_cases:
        V, E = build_pded(cls, nv, nq=2, ns=1)
        res, st = exhaustive_pded(V, E)
        sat = sat_assignment(cls, nv)
        assert (res is not None) == (sat is not None)
        if res is not None:
            verify_sequence(V, E, res)
        exact_states[name] = (res is not None, st)
    assert exact_states["1var_UNSAT"] == (False, 471)
    assert exact_states["1var_UNSAT_short"] == (False, 471)

    # 2. SAT 4-phase witness checks (11 structured + 5 deterministic random = 16 cases, nq=7, ns=4)
    sat_cases = [
        ("sat_1cl", [(1, 2, 3)], 3),
        ("sat_2cl_sharedT", [(1, 2, 3), (1, 4, 5)], 5),
        ("sat_2cl_cyclic_blocker", [(1, 2, 3), (2, 4, 3)], 4),
        ("sat_3cl_cyclic_blocker", [(1, 2, 3), (2, 4, 3), (3, 5, 2)], 5),
        ("sat_dup_cl", [(1, 2, 3), (1, 2, 3)], 3),
        ("sat_dup_lit", [(1, 1, 2), (-1, -1, 2)], 2),
        ("sat_short_cl", [(1,), (-2,), (2, 3)], 3),
        ("sat_disconn", [(1, 2, 3), (4, -5, 6)], 6),
        ("sat_unused_var", [(1, 2, 3)], 5),
        ("sat_2var_3cl", [(1, 2, 2), (1, -2, -2), (-1, 2, 2)], 2),
        ("sat_3var_7cl", [(1, 2, 3), (1, 2, -3), (1, -2, 3), (1, -2, -3), (-1, 2, 3), (-1, 2, -3), (-1, -2, 3)], 3),
    ]
    rsat = 0
    while rsat < 5:
        nv = rng.choice([4, 5])
        nc = rng.randint(12, 20)
        raw_cls = [tuple(v * rng.choice([1, -1]) for v in rng.sample(range(1, nv + 1), 3)) for _ in range(nc)]
        st, payload = pure_lit_preprocess(raw_cls, nv)
        if st == "REDUCED" and sat_assignment(payload[0], payload[1]) is not None:
            rsat += 1
            sat_cases.append(("rand_sat_" + str(rsat), payload[0], payload[1]))

    for _, cls, nv in sat_cases:
        a = sat_assignment(cls, nv)
        assert a is not None
        construct_sat_witness(cls, nv, a, nq=7, ns=4)

    # 3. UNSAT adversarial LCG walks + Lemma 1/2 invariant checks (10 structured + 3 random = 13 cases)
    unsat_cases = [
        ("unsat_1var_2cl", [(1, 1, 1), (-1, -1, -1)], 1),
        ("unsat_2var_4cl", [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)], 2),
        ("unsat_3var_8cl", [(s1 * 1, s2 * 2, s3 * 3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)], 3),
        ("unsat_3var_plus_extra", [(s1 * 1, s2 * 2, s3 * 3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)] + [(1, 2, 3)], 3),
        ("unsat_disconn_w_sat", [(1, 2, 3), (4, 4, 4), (-4, -4, -4)], 4),
        ("unsat_2var_4cl_perm", [(2, 1, 1), (-2, 1, -2), (2, -1, 2), (-1, -2, -1)], 2),
        ("unsat_4var_mixed", [(1, 2, 3), (1, 2, -3), (1, -2, 3), (1, -2, -3), (-1, 2, 4), (-1, 2, -4), (-1, -2, 4), (-1, -2, -4)], 4),
        ("unsat_unit_chain", [(1,), (-1, 2), (-2, 3), (-3,)], 3),
        ("unsat_short_3", [(1, 2), (-1, 2), (1, -2), (-1, -2)], 2),
        ("unsat_mono_plus_neg", [(1, 2, 3), (-1, -1, -1), (-2, -2, -2), (-3, -3, -3)], 3),
    ]
    runsat = 0
    while runsat < 3:
        nv = 3 if runsat == 0 else 4
        nc = rng.randint(10, 14) if nv == 3 else rng.randint(16, 22)
        raw_cls = [tuple(v * rng.choice([1, -1]) for v in rng.sample(range(1, nv + 1), 3)) for _ in range(nc)]
        st, payload = pure_lit_preprocess(raw_cls, nv)
        if st == "REDUCED" and sat_assignment(payload[0], payload[1]) is None:
            runsat += 1
            unsat_cases.append(("rand_unsat_" + str(runsat), payload[0], payload[1]))

    total_walks = 0
    for name, raw_cls, nv in unsat_cases:
        assert sat_assignment(raw_cls, nv) is None
        st, payload = pure_lit_preprocess(raw_cls, nv)
        if st == "UNSAT":
            continue
        assert st == "REDUCED"
        cls, nnv = payload
        V, E = build_pded(cls, nnv, nq=7, ns=4)
        idx, ao, ai = make_adj(V, E)
        full = (1 << len(V)) - 1
        init_da = sorted((V[u], V[v]) for u, v in disimp_arcs(ao, ai, full))
        exp_init = sorted(
            [("h" + str(i), "t" + str(i)) for i in range(1, nnv + 1)]
            + [("h" + str(i), "f" + str(i)) for i in range(1, nnv + 1)]
        )
        assert init_da == exp_init
        walks = 100 if len(cls) <= 8 else 25
        for _ in range(walks):
            mask = full
            while True:
                da = disimp_arcs(ao, ai, mask)
                check_invariants(V, idx, mask, da, nnv, len(cls), nq=7, ns=4)
                if not da:
                    break
                u, v = da[rng.randbelow(len(da))]
                mask &= ~(1 << u) & ~(1 << v)
            assert has_any_arc(ao, mask)
            total_walks += 1

    # 4. Negative controls (confirm each guard in the construction is essential!)
    u1_cls = [(1, 1, 1), (-1, -1, -1)]
    # NC1: removing b_j -> d_i lets 1var_UNSAT become PDED
    V_nc1, E_nc1 = build_pded(u1_cls, 1, nq=2, ns=1, include_b_to_d=False)
    r_nc1, _ = exhaustive_pded(V_nc1, E_nc1)
    assert r_nc1 is not None
    verify_sequence(V_nc1, E_nc1, r_nc1)
    # NC2: removing g_{j,k}/w_{j,k} -> c_{j,k} guards lets 1var_UNSAT become PDED
    V_nc2, E_nc2 = build_pded(u1_cls, 1, nq=2, ns=1, include_c_guards=False)
    r_nc2, _ = exhaustive_pded(V_nc2, E_nc2)
    assert r_nc2 is not None
    verify_sequence(V_nc2, E_nc2, r_nc2)
    # NC3: splitting d_i into (dt_i, df_i) with ns=1 lets b_1 -> dt_1 fire on 1var_UNSAT
    V_nc3, E_nc3 = build_pded(u1_cls, 1, nq=2, ns=1, split_d=True)
    r_nc3, _ = exhaustive_pded(V_nc3, E_nc3)
    assert r_nc3 is not None
    verify_sequence(V_nc3, E_nc3, r_nc3)

    # 5. Quick check of pure_lit_preprocess on degenerate pure-lit / tautology / empty inputs
    assert pure_lit_preprocess([], 3) == ("SAT", [])
    assert pure_lit_preprocess([()], 2) == ("UNSAT", None)
    assert pure_lit_preprocess([(1, 2), (1, -2)], 2) == ("SAT", [])
    assert pure_lit_preprocess([(1, 2), (1, -2), (-1,)], 2) == ("REDUCED", ([(1, 2), (1, -2), (-1,)], 2))

    print(
        "PASS eguia-soulignac-dmtcs2015-disimplicial-elim"
        + " lines=" + str(line_count)
        + " ast=" + str(node_count)
        + " exact=6/6(1var_UNSAT=471_states)"
        + " sat=16/16"
        + " unsat=13/13"
        + " walks=" + str(total_walks)
        + " neg_ctrl=3/3"
    )
    sys.exit(0)


if __name__ == "__main__":
    main()
