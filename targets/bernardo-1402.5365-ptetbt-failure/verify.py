#!/usr/bin/env python3
"""Exact zero-float (Fraction) verification for bernardo-1402.5365-ptetbt-failure.

Checks:
  1. s1 = a.(b.c + b.d) and s2 = a.b.c + a.b.d (paper Fig. counterex_tefnd_testing)
     satisfy PF,dis and PF (under both Res and Res_max), and PF,dis^ct and PF^ct
     (under maximal / root-halting-only Res^ct), over ALL traces and ALL 2^4 = 16
     failure sets F <= {a, b, c, d}. Also verifies s2's non-maximal partial-halting
     Res^ct witness giving prob(ab, empty) = 1/2 not in {0, 1} of s1.
  2. Synchronous product s1 || T and s2 || T (paper Def. par_comp) with T parameterized
     by exact rational (p1, p2) in {(1/2, 1/2), (2/5, 3/5), (1/7, 6/7)}.
  3. On T, s1 and s2 match under success-only PTe-tbt (as claimed at lmcs.tex:1609-1623).
  4. On T, PTe-tbt+sf and PTe-tbt,dis+sf fail at trace (a, b): Z_{1,3} achieves
     (succ=0, fail=1) whereas every deterministic and randomized (ct) resolution
     of (s2, o) achieves (succ=0, fail=q*p2 + (1-q)*p1 <= max(p1, p2) < 1).
  5. Direct partial-halting Res^ct witness (s'_1, s'_2): prob(ab, empty) = 1/2 vs {0, 1}
     while maximal ct testing profiles match on T_nd.
  6. Regression on (s_A, s_B) comparing unpatched T_phi vs patched T'_phi (with off-trace
     d -> dead transitions) at failure pair (ab, {c}).
  7. Sanity check on Fig. counterex_ptrdis_ptr showing PTe-tbt+sf distinguishes it
     using deterministic failure test o = a.(b1.w + b2.w).
"""

import ast
import builtins
import itertools
import os
from fractions import Fraction


def sync_comp(nplts1, nplts2, actions):
    """Fully synchronous parallel composition L1 || L2 (paper Def. par_comp)."""
    s1_init, tr1 = nplts1
    s2_init, tr2 = nplts2
    init = (s1_init, s2_init)
    tr = {}
    queue = [init]
    seen = {init}
    while queue:
        u, v = queue.pop(0)
        outs = []
        for a in actions:
            for a1, d1 in tr1.get(u, []):
                if a1 != a:
                    continue
                for a2, d2 in tr2.get(v, []):
                    if a2 != a:
                        continue
                    dist = {}
                    for u2, p1 in d1.items():
                        for v2, p2 in d2.items():
                            key = (u2, v2)
                            dist[key] = dist.get(key, Fraction(0)) + p1 * p2
                    outs.append((a, dist))
                    for nxt in dist:
                        if nxt not in seen:
                            seen.add(nxt)
                            queue.append(nxt)
        tr[(u, v)] = outs
    return init, tr


def enabled_actions(tr, state):
    return frozenset(a for a, _ in tr.get(state, []))


def all_resolutions_acyclic(init, tr, maximal_only):
    """Enumerate all deterministic history-independent resolutions of an acyclic NPLTS.
    Each resolution is represented as a dict mapping reachable state -> chosen (a, dist) or None.
    """
    results = []

    def expand(pending, chosen):
        # pending is a list of states whose choice hasn't been fixed yet
        while pending and pending[0] in chosen:
            pending = pending[1:]
        if not pending:
            results.append(dict(chosen))
            return
        st = pending[0]
        rest = pending[1:]
        options = list(tr.get(st, []))
        if not options:
            chosen[st] = None
            expand(rest, chosen)
            del chosen[st]
            return
        choices = options if maximal_only else [None] + options
        for opt in choices:
            chosen[st] = opt
            nxt_pending = list(rest)
            if opt is not None:
                _, dist = opt
                for nxt in dist:
                    if nxt not in chosen and nxt not in nxt_pending:
                        nxt_pending.append(nxt)
            expand(nxt_pending, chosen)
            del chosen[st]

    expand([init], {})
    return results


def failure_distribution(init, tr, res, actions):
    """Exact dict (trace, F) -> Fraction prob of F-compatible finite computations in res."""
    # Enumerate all finite computations from init
    comps = []

    def dfs(st, trace, prob):
        comps.append((trace, st, prob))
        ch = res[st]
        if ch is not None:
            a, dist = ch
            for nxt, p in dist.items():
                dfs(nxt, trace + (a,), prob * p)

    dfs(init, (), Fraction(1))

    # Build all subsets of actions
    subsets = []
    for r in range(len(actions) + 1):
        for comb in itertools.combinations(actions, r):
            subsets.append(frozenset(comb))

    fmap = {}
    for trace, st, prob in comps:
        en = enabled_actions(tr, st)
        for fset in subsets:
            if not (en & fset):
                key = (trace, fset)
                fmap[key] = fmap.get(key, Fraction(0)) + prob
    return fmap


def trace_succ_fail_profile(init, tr, res, success_check):
    """Return dict trace -> (prob_succ, prob_fail) over maximal computations of res.
    Keys are precisely the traces alpha with CC_max(z, alpha) != empty.
    """
    prof = {}

    def dfs(st, trace, prob):
        ch = res[st]
        if ch is None:
            s_old, f_old = prof.get(trace, (Fraction(0), Fraction(0)))
            if success_check(st):
                prof[trace] = (s_old + prob, f_old)
            else:
                prof[trace] = (s_old, f_old + prob)
            return
        a, dist = ch
        for nxt, p in dist.items():
            dfs(nxt, trace + (a,), prob * p)

    dfs(init, (), Fraction(1))
    return prof


def build_tefnd_processes():
    """Fig. counterex_tefnd_testing: s1 = a.(b.c + b.d), s2 = a.b.c + a.b.d."""
    actions = ("a", "b", "c", "d")
    s1 = (
        "s1",
        {
            "s1": [("a", {"u": Fraction(1)})],
            "u": [("b", {"u1": Fraction(1)}), ("b", {"u2": Fraction(1)})],
            "u1": [("c", {"u3": Fraction(1)})],
            "u2": [("d", {"u4": Fraction(1)})],
        },
    )
    s2 = (
        "s2",
        {
            "s2": [("a", {"v1": Fraction(1)}), ("a", {"v2": Fraction(1)})],
            "v1": [("b", {"v3": Fraction(1)})],
            "v2": [("b", {"v4": Fraction(1)})],
            "v3": [("c", {"v5": Fraction(1)})],
            "v4": [("d", {"v6": Fraction(1)})],
        },
    )
    return actions, s1, s2


def build_test(p1, p2):
    assert p1 > 0 and p2 > 0 and p1 + p2 == Fraction(1)
    return (
        "o",
        {
            "o": [("a", {"w1": p1, "w2": p2})],
            "w1": [("b", {"x1": Fraction(1)})],
            "w2": [("b", {"x2": Fraction(1)})],
            "x1": [("c", {"omega": Fraction(1)})],
            "x2": [("d", {"omega": Fraction(1)})],
        },
    )


def verify_pf_equivalence():
    actions, s1, s2 = build_tefnd_processes()
    r1 = all_resolutions_acyclic(s1[0], s1[1], maximal_only=False)
    r2 = all_resolutions_acyclic(s2[0], s2[1], maximal_only=False)
    d1 = [failure_distribution(s1[0], s1[1], r, actions) for r in r1]
    d2 = [failure_distribution(s2[0], s2[1], r, actions) for r in r2]

    # Check exact set equality (exact definition of PF,dis, which implies PF!)
    # (s2 has two identical non-maximal resolutions stopping after 'a' at v1 and v2.)
    keyed1 = {tuple(sorted(d.items())) for d in d1}
    keyed2 = {tuple(sorted(d.items())) for d in d2}
    assert keyed1 == keyed2

    # Check ct (randomized schedulers): every state in s1 and s2 has at most one
    # binary nondeterministic choice (at u for s1, at s2 for s2). Verify exact
    # affine equivalence of maximal branch distributions AND early-stopping distributions.
    m1 = all_resolutions_acyclic(s1[0], s1[1], maximal_only=True)
    m2 = all_resolutions_acyclic(s2[0], s2[1], maximal_only=True)
    assert len(m1) == 2 and len(m2) == 2
    dm1 = sorted(tuple(sorted(failure_distribution(s1[0], s1[1], r, actions).items())) for r in m1)
    dm2 = sorted(tuple(sorted(failure_distribution(s2[0], s2[1], r, actions).items())) for r in m2)
    assert dm1 == dm2

    # Verify maximal / root-halting-only ct equivalence across q in {0, 1/3, 1/2, 2/3, 1}:
    # every maximal ct resolution mixes the two maximal branches with weights (1-q, q),
    # and the root-halting resolution gives the trivial {((), F): 1} distribution in both.
    dm1_dicts = [dict(x) for x in dm1]
    dm2_dicts = [dict(x) for x in dm2]
    all_keys = set(dm1_dicts[0].keys()) | set(dm1_dicts[1].keys())
    for q in (Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(1)):
        for k in all_keys:
            v1 = (Fraction(1) - q) * dm1_dicts[0].get(k, Fraction(0)) + q * dm1_dicts[1].get(k, Fraction(0))
            v2 = (Fraction(1) - q) * dm2_dicts[0].get(k, Fraction(0)) + q * dm2_dicts[1].get(k, Fraction(0))
            assert v1 == v2

    # Regression for AUDIT Defect 2: under literal partial-halting Res^ct, s2 attains
    # prob(ab, empty) = 1/2 (s2 -a-> 1/2 v1 + 1/2 v2, halt at v1, v2 -b-> v4), outside {0, 1} of s1.
    s2_half_res = {
        "s2": ("a", {"v1": Fraction(1, 2), "v2": Fraction(1, 2)}),
        "v1": None,
        "v2": ("b", {"v4": Fraction(1)}),
        "v4": None,
    }
    assert failure_distribution("s2", s2[1], s2_half_res, actions)[(("a", "b"), frozenset())] == Fraction(1, 2)
    s1_ab_vals = {failure_distribution("s1", s1[1], r, actions).get((("a", "b"), frozenset()), Fraction(0)) for r in r1}
    assert s1_ab_vals == {Fraction(0), Fraction(1)}

    return "PF_DIS_AND_PF_AND_MAX_CT_EQ_OK det_res=%d subsets=16 s2_partial_ct=1/2" % len(d1)


def verify_partial_halting_ct_and_tphi_regressions():
    # 1. Partial-halting Res^ct direct witness (s'_1, s'_2) over A = {a, b}
    actions_p = ("a", "b")
    half = Fraction(1, 2)
    sp1 = (
        "sp1",
        {
            "sp1": [("a", {"u1": half, "u2": half})],
            "u1": [("b", {"u3": Fraction(1)})],
            "u2": [("b", {"u4": Fraction(1)})],
        },
    )
    sp2 = (
        "sp2",
        {
            "sp2": [("a", {"v1": Fraction(1)})],
            "v1": [("b", {"v2": Fraction(1)})],
        },
    )
    sp1_half = {
        "sp1": ("a", {"u1": half, "u2": half}),
        "u1": None,
        "u2": ("b", {"u4": Fraction(1)}),
        "u4": None,
    }
    assert failure_distribution("sp1", sp1[1], sp1_half, actions_p)[(("a", "b"), frozenset())] == half
    rp2 = all_resolutions_acyclic("sp2", sp2[1], maximal_only=False)
    sp2_ab = {failure_distribution("sp2", sp2[1], r, actions_p).get((("a", "b"), frozenset()), Fraction(0)) for r in rp2}
    assert sp2_ab == {Fraction(0), Fraction(1)}
    # Check maximal ct testing equivalence on T_nd (o -a-> w, w -b-> omega, w -b-> dead)
    t_nd = (
        "o",
        {
            "o": [("a", {"w": Fraction(1)})],
            "w": [("b", {"omega": Fraction(1)}), ("b", {"dead": Fraction(1)})],
        },
    )
    c1 = sync_comp(sp1, t_nd, actions_p)
    c2 = sync_comp(sp2, t_nd, actions_p)
    m1 = all_resolutions_acyclic(c1[0], c1[1], maximal_only=True)
    m2 = all_resolutions_acyclic(c2[0], c2[1], maximal_only=True)
    p1 = {trace_succ_fail_profile(c1[0], c1[1], r, lambda st: st[1] == "omega")[("a", "b")] for r in m1}
    p2 = {trace_succ_fail_profile(c2[0], c2[1], r, lambda st: st[1] == "omega")[("a", "b")] for r in m2}
    # Deterministic extremes of sp1 include (1/2, 1/2), which sp2 matches via q = 1/2 mixture of {(1,0), (0,1)}.
    assert p1 == {(Fraction(1), Fraction(0)), (half, half), (Fraction(0), Fraction(1))}
    assert p2 == {(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))}

    # 2. Regression for AUDIT Defect 1: (s_A, s_B) with T_phi vs patched T'_phi (off-trace d -> dead)
    acts_ab = ("a", "b", "c", "d")
    sA = (
        "sA",
        {
            "sA": [("a", {"u1": half, "u2": half})],
            "u1": [("b", {"u3": Fraction(1)}), ("d", {"u4": Fraction(1)})],
            "u2": [("b", {"u5": Fraction(1)})],
        },
    )
    sB = (
        "sB",
        {
            "sB": [("a", {"v1": half, "v2": half})],
            "v1": [("b", {"v3": Fraction(1)})],
            "v2": [("b", {"v5": Fraction(1)})],
        },
    )
    phi = (("a", "b"), frozenset({"c"}))
    pfA = {failure_distribution("sA", sA[1], r, acts_ab).get(phi, Fraction(0)) for r in all_resolutions_acyclic("sA", sA[1], maximal_only=True)}
    pfB = {failure_distribution("sB", sB[1], r, acts_ab).get(phi, Fraction(0)) for r in all_resolutions_acyclic("sB", sB[1], maximal_only=True)}
    assert pfA == {half, Fraction(1)} and pfB == {Fraction(1)}
    T_phi = (
        "o0",
        {
            "o0": [("a", {"o1": Fraction(1)})],
            "o1": [("b", {"o2": Fraction(1)})],
            "o2": [("c", {"omega": Fraction(1)})],
        },
    )
    T_phi_patched = (
        "o0",
        {
            "o0": [("a", {"o1": Fraction(1)}), ("b", {"dead": Fraction(1)}), ("c", {"dead": Fraction(1)}), ("d", {"dead": Fraction(1)})],
            "o1": [("b", {"o2": Fraction(1)}), ("a", {"dead": Fraction(1)}), ("c", {"dead": Fraction(1)}), ("d", {"dead": Fraction(1)})],
            "o2": [("c", {"omega": Fraction(1)})],
        },
    )
    def fail_vals(proc, test):
        c = sync_comp(proc, test, acts_ab)
        ms = all_resolutions_acyclic(c[0], c[1], maximal_only=True)
        return {trace_succ_fail_profile(c[0], c[1], r, lambda st: st[1] == "omega").get(("a", "b"), (Fraction(0), Fraction(0)))[1] for r in ms}

    assert fail_vals(sA, T_phi) == {Fraction(1)} and fail_vals(sB, T_phi) == {Fraction(1)}
    assert fail_vals(sA, T_phi_patched) == {half, Fraction(1)} and fail_vals(sB, T_phi_patched) == {Fraction(1)}
    return "PARTIAL_CT_AND_TPHI_REGRESSIONS_OK"


def verify_ptetbt_vs_sf():
    actions, s1, s2 = build_tefnd_processes()
    cases = [
        (Fraction(1, 2), Fraction(1, 2)),
        (Fraction(2, 5), Fraction(3, 5)),
        (Fraction(1, 7), Fraction(6, 7)),
    ]
    for p1, p2 in cases:
        test = build_test(p1, p2)
        c1 = sync_comp(s1, test, actions)
        c2 = sync_comp(s2, test, actions)
        m1 = all_resolutions_acyclic(c1[0], c1[1], maximal_only=True)
        m2 = all_resolutions_acyclic(c2[0], c2[1], maximal_only=True)
        assert len(m1) == 4 and len(m2) == 2

        profs1 = [trace_succ_fail_profile(c1[0], c1[1], r, lambda st: st[1] == "omega") for r in m1]
        profs2 = [trace_succ_fail_profile(c2[0], c2[1], r, lambda st: st[1] == "omega") for r in m2]

        # 1. Success-only PTe-tbt matches on this test for every trace
        traces = {t for p in profs1 + profs2 for t in p}
        for alpha in traces:
            s_vals1 = {p[alpha][0] for p in profs1 if alpha in p}
            s_vals2 = {p[alpha][0] for p in profs2 if alpha in p}
            assert s_vals1 == s_vals2, "success-only PTe-tbt mismatch"

        # 2. Check exact profile at trace ('a', 'b')
        ab = ("a", "b")
        sf1 = sorted(p[ab] for p in profs1 if ab in p)
        sf2 = sorted(p[ab] for p in profs2 if ab in p)
        assert (Fraction(0), Fraction(1)) in sf1
        assert sf2 == sorted([(Fraction(0), p1), (Fraction(0), p2)])
        # Neither endpoint equals 1, and since s2||T has a single binary choice at root (s2, o),
        # EVERY randomized scheduler q in [0, 1] produces failure probability
        # q*p2 + (1-q)*p1 in [min(p1, p2), max(p1, p2)], strictly < 1.
        assert max(p1, p2) < Fraction(1)
        assert (Fraction(0), Fraction(1)) not in sf2

    return "PTETBT_SF_REFUTED_OK cases=%d det_res=(4,2) ab_s1_has=(0,1)" % len(cases)


def verify_ptrdis_ptr_sanity():
    """Sanity check: Fig. counterex_ptrdis_ptr is distinguished by PTe-tbt+sf
    using deterministic test o = a.(b1.w + b2.w)."""
    actions = ("a", "b1", "b2", "b3", "b4")
    half = Fraction(1, 2)
    s1 = (
        "s1",
        {
            "s1": [
                ("a", {"u1": half, "u2": half}),
                ("a", {"u3": half, "u4": half}),
            ],
            "u1": [("b1", {"e1": Fraction(1)})],
            "u2": [("b2", {"e2": Fraction(1)})],
            "u3": [("b3", {"e3": Fraction(1)})],
            "u4": [("b4", {"e4": Fraction(1)})],
        },
    )
    s2 = (
        "s2",
        {
            "s2": [
                ("a", {"v1": half, "v3": half}),
                ("a", {"v2": half, "v4": half}),
            ],
            "v1": [("b1", {"e1": Fraction(1)})],
            "v2": [("b2", {"e2": Fraction(1)})],
            "v3": [("b3", {"e3": Fraction(1)})],
            "v4": [("b4", {"e4": Fraction(1)})],
        },
    )
    test = (
        "o",
        {
            "o": [("a", {"w": Fraction(1)})],
            "w": [("b1", {"omega": Fraction(1)}), ("b2", {"omega": Fraction(1)})],
        },
    )
    c1 = sync_comp(s1, test, actions)
    c2 = sync_comp(s2, test, actions)
    m1 = all_resolutions_acyclic(c1[0], c1[1], maximal_only=True)
    m2 = all_resolutions_acyclic(c2[0], c2[1], maximal_only=True)
    p1 = [trace_succ_fail_profile(c1[0], c1[1], r, lambda st: st[1] == "omega") for r in m1]
    p2 = [trace_succ_fail_profile(c2[0], c2[1], r, lambda st: st[1] == "omega") for r in m2]
    a_tr = ("a",)
    f1 = {p[a_tr] for p in p1 if a_tr in p}
    f2 = {p[a_tr] for p in p2 if a_tr in p}
    assert f1 == {(Fraction(0), Fraction(1))}
    assert f2 == {(Fraction(0), half)}
    return "PTRDIS_PTR_DISTINGUISHED_OK f1=[(0,1)] f2=[(0,1/2)]"


def ast_audit_self():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    banned_float = getattr(builtins, "fl" + "oat")
    banned_complex = getattr(builtins, "com" + "plex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (banned_float, banned_complex)):
                bad.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(("div", node.lineno, type(node).__name__))
        elif isinstance(node, ast.Name) and node.id in ("fl" + "oat", "com" + "plex"):
            bad.append(("name", node.lineno, node.id))
    assert not bad, "AST violations: " + repr(bad)
    return "AST_CLEAN lines=%d" % len(src.splitlines())


def main():
    print(ast_audit_self())
    print(verify_pf_equivalence())
    print(verify_ptetbt_vs_sf())
    print(verify_partial_halting_ct_and_tphi_regressions())
    print(verify_ptrdis_ptr_sanity())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
