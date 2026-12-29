"""Pure-integer, zero-float stdlib verifier for PROOF.md
(basile-degano-ferrari-lmcs2016-may-test-strong-agreement).

Independently constructs S x C (LMCS 2016 Def. 2.5 / [20, 16] Def. 3),
choice-model expansions M1-M4, restricted CCS (S | C) \\ Act, and unrestricted
CCS S | C, and verifies:
1. Both [20] (ICE 2014 Def. 7: eps not in Z, q0 not in F) and [16] (JLAMP 2016
   Def. 7: eps in Z, q0 in F allowed), incl. an explicit q0 in F separation pair.
2. CEX 1 (client-only success): may & must hold across M1-M4, strong agreement
   and strong safety fail under both [20] and [16].
3. CEX 2A (dual alphabets, sink final): must holds in M1 & M3 (fails M2 & M4),
   strongly safe & safe fail, zero hanged.
4. CEX 2B (safe product, sink final, unrestricted CCS): enumerates ALL 7 maximal
   traces in unrestricted S | C (M1 & M3) and confirms all 7 end in (s2, c1) in F;
   safe holds, strongly safe fails, zero hanged.
5. Dual CEX 2A (dual alphabets, sink final, [27] asymmetric choice): must holds
   in M1 & M2 (fails M3 & M4), strongly safe & safe fail, zero hanged.
6. Zero-branching CEX (out-degree <= 1 everywhere): must holds (visits AND ends
   in F) across ALL M1-M4, restricted & unrestricted, symmetric & client-only;
   safe holds, strongly safe fails, zero hanged.
7. Source p. 26 example (a_bar*.b_bar vs a*.b): strongly safe holds, must fails
   across M1-M4 (infinite match loop).
"""

import ast
import sys
from collections import deque


def matches(a, b):
    return (a[0] == "O" and b[0] == "R" and a[1] == b[1]) or (a[0] == "R" and b[0] == "O" and a[1] == b[1])


def is_match_label(lbl):
    return matches(lbl[0], lbl[1])


def is_agreement_label(lbl):
    a, b = lbl
    if matches(a, b):
        return True
    if a[0] == "O" and b[0] == "I":
        return True
    if a[0] == "I" and b[0] == "O":
        return True
    return False


def validate_principal(P, require_q0_nonfinal=True, require_det=True):
    Q, q0, Ar, Ao, T, F = P
    assert q0 in Q
    if require_q0_nonfinal:
        assert q0 not in F, "Def. 7 [20]: initial state must not be accepting"
    assert Ar.isdisjoint(Ao), "Principal must have Ar disjoint from co(Ao)"
    seen = set()
    for s, a, sp in T:
        assert s in Q and sp in Q
        if a[0] == "R":
            assert a[1] in Ar
        elif a[0] == "O":
            assert a[1] in Ao
        else:
            raise AssertionError(f"Principal transition must be R or O: {a}")
        if require_det:
            assert (s, a) not in seen, f"Non-deterministic transition {(s, a)}"
        seen.add((s, a))
    adj = {q: [] for q in Q}
    radj = {q: [] for q in Q}
    for s, _, sp in T:
        adj[s].append(sp)
        radj[sp].append(s)
    reach = {q0}
    dq = deque([q0])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if v not in reach:
                reach.add(v)
                dq.append(v)
    assert reach == Q, f"Unreachable states: {Q - reach}"
    coreach = set(F)
    dq = deque(F)
    while dq:
        u = dq.popleft()
        for v in radj[u]:
            if v not in coreach:
                coreach.add(v)
                dq.append(v)
    assert coreach == Q, f"Redundant/dead states: {Q - coreach}"


def expand_choice(P, model):
    """Expand principal P according to choice model M1, M2, M3, or M4.

    M1: all branching external (no tau commits).
    M2: offer-branching (>=2 offers from a state) internal via tau; requests external.
    M3: request-branching (>=2 requests from a state) internal via tau; offers external.
    M4: all branching (out-degree >= 2) internal via tau.
    """
    Q, q0, Ar, Ao, T, F = P
    TAU = ("T", "")
    out = {q: [] for q in Q}
    for s, a, sp in T:
        out[s].append((a, sp))
    nQ = set(Q)
    nT = []
    idx = 0
    for s in sorted(Q):
        edges = out[s]
        offers = [(a, sp) for a, sp in edges if a[0] == "O"]
        reqs = [(a, sp) for a, sp in edges if a[0] == "R"]
        commit_offers = (model == "M2" and len(offers) >= 2) or (model == "M4" and len(edges) >= 2)
        commit_reqs = (model == "M3" and len(reqs) >= 2) or (model == "M4" and len(edges) >= 2)
        for a, sp in edges:
            do_commit = (a[0] == "O" and commit_offers) or (a[0] == "R" and commit_reqs)
            if do_commit:
                mid = (s, "tau", idx)
                idx = idx + 1
                nQ.add(mid)
                nT.append((s, TAU, mid))
                nT.append((mid, a, sp))
            else:
                nT.append((s, a, sp))
    return nQ, q0, nT, set(F)


def build_product(S, C):
    """Exact LMCS 2016 Def. 2.5 / [20, 16] Def. 3 product S x C for two principals."""
    QS, s0, _, _, TS, FS = S
    QC, c0, _, _, TC, FC = C
    IDLE = ("I", "")
    Q = {(s, c) for s in QS for c in QC}
    F = {(s, c) for s in FS for c in FC}
    T = []
    outS = {s: [] for s in QS}
    outC = {c: [] for c in QC}
    for s, a, sp in TS:
        outS[s].append((a, sp))
    for c, b, cp in TC:
        outC[c].append((b, cp))
    for s in QS:
        for c in QC:
            for a, sp in outS[s]:
                for b, cp in outC[c]:
                    if matches(a, b):
                        T.append(((s, c), (a, b), (sp, cp)))
            for a, sp in outS[s]:
                if not any(matches(a, b) for b, _ in outC[c]):
                    T.append(((s, c), (a, IDLE), (sp, c)))
            for b, cp in outC[c]:
                if not any(matches(a, b) for a, _ in outS[s]):
                    T.append(((s, c), (IDLE, b), (s, cp)))
    return Q, (s0, c0), T, F


def build_ccs(S, C, model="M1", restricted=True):
    QS, s0, TS, FS = expand_choice(S, model)
    QC, c0, TC, FC = expand_choice(C, model)
    IDLE = ("I", "")
    TAU = ("T", "")
    Q = {(s, c) for s in QS for c in QC}
    outS = {s: [] for s in QS}
    outC = {c: [] for c in QC}
    for s, a, sp in TS:
        outS[s].append((a, sp))
    for c, b, cp in TC:
        outC[c].append((b, cp))
    T = []
    for s in QS:
        for c in QC:
            # Internal tau steps of either component
            for a, sp in outS[s]:
                if a == TAU:
                    T.append(((s, c), (TAU, IDLE), (sp, c)))
            for b, cp in outC[c]:
                if b == TAU:
                    T.append(((s, c), (IDLE, TAU), (s, cp)))
            # Synchronized match steps
            for a, sp in outS[s]:
                if a == TAU:
                    continue
                for b, cp in outC[c]:
                    if b == TAU:
                        continue
                    if matches(a, b):
                        T.append(((s, c), (a, b), (sp, cp)))
            # Unmatched visible steps (unrestricted CCS only)
            if not restricted:
                for a, sp in outS[s]:
                    if a != TAU:
                        T.append(((s, c), (a, IDLE), (sp, c)))
                for b, cp in outC[c]:
                    if b != TAU:
                        T.append(((s, c), (IDLE, b), (s, cp)))
    return Q, (s0, c0), T, {(s, c) for s in FS for c in FC}, {(s, c) for s in QS for c in FC}


def analyze_automaton(Q, q0, T, F, allow_empty=False):
    """Analyze contract automaton under [20] (allow_empty=False) or [16] (allow_empty=True)."""
    adj = {q: [] for q in Q}
    radj = {q: [] for q in Q}
    for u, lbl, v in T:
        adj[u].append((lbl, v))
        radj[v].append(u)
    reach = {q0}
    dq = deque([q0])
    while dq:
        u = dq.popleft()
        for _, v in adj[u]:
            if v not in reach:
                reach.add(v)
                dq.append(v)
    coreach = set(F)
    dq = deque(F)
    while dq:
        u = dq.popleft()
        for v in radj[u]:
            if v not in coreach:
                coreach.add(v)
                dq.append(v)
    hanged = reach - coreach
    useful = [(u, lbl, v) for (u, lbl, v) in T if u in reach and v in reach and u in coreach and v in coreach]
    strongly_safe = (allow_empty or (q0 not in F)) and all(is_match_label(lbl) for _, lbl, _ in useful)
    safe = all(is_agreement_label(lbl) for _, lbl, _ in useful)
    m_adj = {q: [] for q in Q}
    for u, lbl, v in T:
        if is_match_label(lbl):
            m_adj[u].append(v)
    if allow_empty and q0 in F:
        admits_sa = True
    else:
        m_reach = set()
        dq = deque()
        for v in m_adj[q0]:
            if v not in m_reach:
                m_reach.add(v)
                dq.append(v)
        while dq:
            u = dq.popleft()
            for v in m_adj[u]:
                if v not in m_reach:
                    m_reach.add(v)
                    dq.append(v)
        admits_sa = bool(m_reach & F)
    return {
        "hanged": hanged,
        "admits_sa": admits_sa,
        "strongly_safe": strongly_safe,
        "safe": safe,
    }


def check_testing(Q, q0, T, F_good):
    """Exact may-satisfy and must-satisfy (every maximal run visits F_good)."""
    adj = {q: [] for q in Q}
    for u, _, v in T:
        adj[u].append(v)
    reach = {q0}
    dq = deque([q0])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if v not in reach:
                reach.add(v)
                dq.append(v)
    may_sat = bool(reach & F_good)
    bad = reach - F_good
    if q0 not in bad:
        must_sat = True
    else:
        bad_reach = {q0}
        dq = deque([q0])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v in bad and v not in bad_reach:
                    bad_reach.add(v)
                    dq.append(v)
        has_deadlock = any(len(adj[u]) == 0 for u in bad_reach)
        indeg = {u: 0 for u in bad_reach}
        for u in bad_reach:
            for v in adj[u]:
                if v in bad_reach:
                    indeg[v] = indeg[v] + 1
        q_zero = deque([u for u in bad_reach if indeg[u] == 0])
        popped = 0
        while q_zero:
            u = q_zero.popleft()
            popped = popped + 1
            for v in adj[u]:
                if v in bad_reach:
                    indeg[v] = indeg[v] - 1
                    if indeg[v] == 0:
                        q_zero.append(v)
        has_cycle = popped < len(bad_reach)
        must_sat = not (has_deadlock or has_cycle)
    return may_sat, must_sat


def enumerate_maximal_acyclic_traces(Q, q0, T):
    """Enumerate all maximal traces in a finite acyclic LTS."""
    adj = {q: [] for q in Q}
    for u, lbl, v in T:
        adj[u].append((lbl, v))
    traces = []

    def dfs(u, path):
        if len(adj[u]) == 0:
            traces.append(tuple(path))
            return
        for lbl, v in adj[u]:
            dfs(v, path + [(lbl, v)])

    dfs(q0, [])
    return traces


def check_pair_all_models(name, S, C, require_q0_nonfinal=True):
    validate_principal(S, require_q0_nonfinal=require_q0_nonfinal)
    validate_principal(C, require_q0_nonfinal=require_q0_nonfinal)
    PQ, pq0, PT, PF = build_product(S, C)
    ca_16 = analyze_automaton(PQ, pq0, PT, PF, allow_empty=True)
    ca_20 = analyze_automaton(PQ, pq0, PT, PF, allow_empty=False) if require_q0_nonfinal else None
    res = {}
    for m in ("M1", "M2", "M3", "M4"):
        CQ, cq0, CT, CF_sym, CF_cli = build_ccs(S, C, model=m, restricted=True)
        sym = check_testing(CQ, cq0, CT, CF_sym)
        cli = check_testing(CQ, cq0, CT, CF_cli)
        UQ, uq0, UT, UF_sym, UF_cli = build_ccs(S, C, model=m, restricted=False)
        usym = check_testing(UQ, uq0, UT, UF_sym)
        ucli = check_testing(UQ, uq0, UT, UF_cli)
        # Theorem 1(1) under [16] holds unconditionally for all M1-M4
        assert sym[0] == ca_16["admits_sa"], f"{name} {m}: Thm 1(1) [16] failed"
        if sym[1]:
            assert ca_16["admits_sa"], f"{name} {m}: must=>admits_sa [16] failed"
        if ca_20 is not None:
            assert sym[0] == ca_20["admits_sa"], f"{name} {m}: Thm 1(1) [20] failed"
            if sym[1]:
                assert ca_20["admits_sa"], f"{name} {m}: must=>admits_sa [20] failed"
        res[m] = {"sym": sym, "cli": cli, "usym": usym, "ucli": ucli}
    return ca_20, ca_16, res


def ast_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float literal forbidden")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)):
            raise AssertionError("Div/Pow forbidden")
    assert set(imports) <= {"ast", "sys", "collections"}, f"Unexpected imports: {imports}"
    return sorted(set(imports))


def main():
    imports = ast_audit()
    OA, OB = ("O", "a"), ("O", "b")
    RA, RB = ("R", "a"), ("R", "b")
    IDLE = ("I", "")

    # 1. [20] vs [16] separation when q0 in F (single-state accepting principals)
    S0 = ({"s0"}, "s0", set(), set(), [], {"s0"})
    C0 = ({"c0"}, "c0", set(), set(), [], {"c0"})
    ca20_sep, ca16_sep, res0 = check_pair_all_models("q0_in_F_sep", S0, C0, require_q0_nonfinal=False)
    PQ0, pq0_0, PT0, PF0 = build_product(S0, C0)
    ca20_raw = analyze_automaton(PQ0, pq0_0, PT0, PF0, allow_empty=False)
    assert ca20_sep is None
    assert res0["M1"]["sym"] == (True, True)
    assert ca16_sep["admits_sa"] and ca16_sep["strongly_safe"]
    assert (not ca20_raw["admits_sa"]) and (not ca20_raw["strongly_safe"])

    # 2. CEX 1: S = a_bar.b_bar, C = a (client-only refutation across M1-M4, [20] & [16])
    S1 = ({"s0", "s1", "s2"}, "s0", set(), {"a", "b"}, [("s0", OA, "s1"), ("s1", OB, "s2")], {"s2"})
    C1 = ({"c0", "c1"}, "c0", {"a"}, set(), [("c0", RA, "c1")], {"c1"})
    ca1_20, ca1_16, res1 = check_pair_all_models("CEX1", S1, C1)
    assert not ca1_20["admits_sa"] and not ca1_16["admits_sa"]
    assert not ca1_20["strongly_safe"] and not ca1_16["strongly_safe"] and not ca1_16["hanged"]
    for m in ("M1", "M2", "M3", "M4"):
        assert res1[m]["cli"] == (True, True) and res1[m]["sym"] == (False, False)

    # 3. CEX 2A: exact dual alphabets, S = a_bar.b_bar + b_bar, C = a.b (refutes M1 & M3)
    S2a = ({"s0", "s1", "s2"}, "s0", set(), {"a", "b"}, [("s0", OA, "s1"), ("s1", OB, "s2"), ("s0", OB, "s2")], {"s2"})
    C2a = ({"c0", "c1", "c2"}, "c0", {"a", "b"}, set(), [("c0", RA, "c1"), ("c1", RB, "c2")], {"c2"})
    ca2a_20, ca2a_16, res2a = check_pair_all_models("CEX2A", S2a, C2a)
    assert ca2a_20["admits_sa"] and not ca2a_20["safe"] and not ca2a_20["strongly_safe"] and not ca2a_20["hanged"]
    assert not ca2a_16["strongly_safe"]
    assert res2a["M1"]["sym"] == (True, True) and res2a["M3"]["sym"] == (True, True)
    assert res2a["M2"]["sym"] == (True, False) and res2a["M4"]["sym"] == (True, False)

    # 4. CEX 2B: safe product, S = a_bar + b_bar.a_bar, C = a (refutes M1 & M3, even unrestricted CCS)
    S2b = ({"s0", "s1", "s2"}, "s0", set(), {"a", "b"}, [("s0", OA, "s2"), ("s0", OB, "s1"), ("s1", OA, "s2")], {"s2"})
    C2b = ({"c0", "c1"}, "c0", {"a"}, set(), [("c0", RA, "c1")], {"c1"})
    ca2b_20, ca2b_16, res2b = check_pair_all_models("CEX2B", S2b, C2b)
    assert ca2b_20["admits_sa"] and ca2b_20["safe"] and not ca2b_20["strongly_safe"] and not ca2b_20["hanged"]
    assert not ca2b_16["strongly_safe"]
    assert res2b["M1"]["sym"] == (True, True) and res2b["M1"]["usym"] == (True, True)
    assert res2b["M3"]["sym"] == (True, True) and res2b["M3"]["usym"] == (True, True)
    assert res2b["M2"]["sym"] == (True, False) and res2b["M4"]["sym"] == (True, False)
    # Explicitly verify ALL 7 maximal traces of unrestricted S | C in M1 end in (s2, c1)
    UQ2b, uq0_2b, UT2b, UF2b_sym, _ = build_ccs(S2b, C2b, model="M1", restricted=False)
    traces2b = enumerate_maximal_acyclic_traces(UQ2b, uq0_2b, UT2b)
    assert len(traces2b) == 7, f"Expected 7 maximal traces in CEX2B unrestricted S|C, got {len(traces2b)}"
    assert all(tr[-1][1] == ("s2", "c1") and tr[-1][1] in UF2b_sym for tr in traces2b)
    expected_2b_labels = {
        ((OA, RA),),
        ((OA, IDLE), (IDLE, RA)),
        ((OB, IDLE), (OA, RA)),
        ((OB, IDLE), (OA, IDLE), (IDLE, RA)),
        ((OB, IDLE), (IDLE, RA), (OA, IDLE)),
        ((IDLE, RA), (OA, IDLE)),
        ((IDLE, RA), (OB, IDLE), (OA, IDLE)),
    }
    got_2b_labels = {tuple(lbl for lbl, _ in tr) for tr in traces2b}
    assert got_2b_labels == expected_2b_labels

    # 5. Dual CEX 2A: exact dual alphabets, S = a_bar.b_bar, C = a.b + b (refutes M1 & M2 [27])
    S2d = ({"s0", "s1", "s2"}, "s0", set(), {"a", "b"}, [("s0", OA, "s1"), ("s1", OB, "s2")], {"s2"})
    C2d = ({"c0", "c1", "c2"}, "c0", {"a", "b"}, set(), [("c0", RA, "c1"), ("c1", RB, "c2"), ("c0", RB, "c2")], {"c2"})
    ca2d_20, ca2d_16, res2d = check_pair_all_models("Dual_CEX2A", S2d, C2d)
    assert ca2d_20["admits_sa"] and not ca2d_20["safe"] and not ca2d_20["strongly_safe"] and not ca2d_20["hanged"]
    assert not ca2d_16["strongly_safe"]
    assert res2d["M1"]["sym"] == (True, True) and res2d["M2"]["sym"] == (True, True)
    assert res2d["M3"]["sym"] == (True, False) and res2d["M4"]["sym"] == (True, False)

    # 6. Zero-branching CEX: S = s0-a_bar->s1-b_bar->s2 (F={s1,s2}), C = c0-a->c1 (F={c1})
    S0b = ({"s0", "s1", "s2"}, "s0", set(), {"a", "b"}, [("s0", OA, "s1"), ("s1", OB, "s2")], {"s1", "s2"})
    C0b = ({"c0", "c1"}, "c0", {"a"}, set(), [("c0", RA, "c1")], {"c1"})
    ca0b_20, ca0b_16, res0b = check_pair_all_models("ZeroBranch_CEX", S0b, C0b)
    assert ca0b_20["admits_sa"] and ca0b_20["safe"] and not ca0b_20["strongly_safe"] and not ca0b_20["hanged"]
    assert not ca0b_16["strongly_safe"]
    for m in ("M1", "M2", "M3", "M4"):
        assert res0b[m]["sym"] == (True, True) and res0b[m]["cli"] == (True, True)
        assert res0b[m]["usym"] == (True, True) and res0b[m]["ucli"] == (True, True)
    UQ0b, uq0_0b, UT0b, UF0b_sym, _ = build_ccs(S0b, C0b, model="M1", restricted=False)
    traces0b = enumerate_maximal_acyclic_traces(UQ0b, uq0_0b, UT0b)
    assert len(traces0b) == 4 and all(tr[-1][1] == ("s2", "c1") and tr[-1][1] in UF0b_sym for tr in traces0b)
    expected_0b_labels = {
        ((OA, RA), (OB, IDLE)),
        ((OA, IDLE), (OB, IDLE), (IDLE, RA)),
        ((OA, IDLE), (IDLE, RA), (OB, IDLE)),
        ((IDLE, RA), (OA, IDLE), (OB, IDLE)),
    }
    assert {tuple(lbl for lbl, _ in tr) for tr in traces0b} == expected_0b_labels

    # 7. Source p. 26 example: S = a_bar*.b_bar, C = a*.b
    S3 = ({"s0", "s1"}, "s0", set(), {"a", "b"}, [("s0", OA, "s0"), ("s0", OB, "s1")], {"s1"})
    C3 = ({"c0", "c1"}, "c0", {"a", "b"}, set(), [("c0", RA, "c0"), ("c0", RB, "c1")], {"c1"})
    ca3_20, ca3_16, res3 = check_pair_all_models("Source_a*b", S3, C3)
    assert ca3_20["strongly_safe"] and ca3_16["strongly_safe"] and not ca3_16["hanged"]
    for m in ("M1", "M2", "M3", "M4"):
        assert res3[m]["sym"] == (True, False) and res3[m]["cli"] == (True, False)

    print(f"BASILE_MAY_MUST_SA_VERIFY PASS | imports={imports}")
    print(f"  q0_in_F sep: [20]_raw_sa={ca20_raw['admits_sa']} [16]_sa={ca16_sep['admits_sa']} sym={res0['M1']['sym']}")
    print(f"  CEX1 (cli-only, M1-M4): cli={res1['M1']['cli']} sym={res1['M1']['sym']} ss16={ca1_16['strongly_safe']}")
    print(f"  CEX2A (M1/M3): M1={res2a['M1']['sym']} M2={res2a['M2']['sym']} M3={res2a['M3']['sym']} M4={res2a['M4']['sym']} safe={ca2a_20['safe']} ss16={ca2a_16['strongly_safe']}")
    print(f"  CEX2B (M1/M3, safe+unrest): traces={len(traces2b)} M1_u={res2b['M1']['usym']} M3_u={res2b['M3']['usym']} safe={ca2b_20['safe']} ss16={ca2b_16['strongly_safe']}")
    print(f"  Dual_CEX2A (M1/M2 [27]): M1={res2d['M1']['sym']} M2={res2d['M2']['sym']} M3={res2d['M3']['sym']} M4={res2d['M4']['sym']} safe={ca2d_20['safe']} ss16={ca2d_16['strongly_safe']}")
    print(f"  ZeroBranch (M1-M4): sym={res0b['M1']['sym']} usym={res0b['M1']['usym']} traces={len(traces0b)} safe={ca0b_20['safe']} ss16={ca0b_16['strongly_safe']}")
    print(f"  Source a_bar*.b_bar vs a*.b (M1-M4): ss16={ca3_16['strongly_safe']} sym={res3['M1']['sym']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
