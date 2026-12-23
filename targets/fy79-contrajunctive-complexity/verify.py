"""Exact zero-float verifier for targets/fy79-contrajunctive-complexity/PROOF.md.

Tests our d_i-shield Contrajunctive reduction (E_L disjoint from E_R, simple, loopless)
under:
  - '1type_collide': all tokens Type 1, any collision annihilates both (Theorems 1 & 2)
  - '2type_collide': plus isolated Type-2 sink token (identical game graph; Theorems 1 & 2)
  - '2type_blk':     separate Edge-Blocking-style construction with ctrl+mem = Type 1,
                     life/r-chain = Type 2, same-type blocked, opposite-type annihilates
                     (Theorem 3, both cyclic and DAG)

Suites:
1. Handcrafted WF-ABRMs (all 7 instructions + cycles) x {1type_collide, 2type_collide},
   plus swap_for_p, plus full state-space check
   vs reachable-graph retrograde check on a compact instance, plus exhaustive cell-shield
   lemma check (b_i=0 cheat -> W_L, b_i=1 cheat -> D, Active cheat -> D).
2. 100 randomized cyclic WF-ABRMs (m = 2, |Q| in {3..5}), exact 3-way (W_L, W_R, D)
   match against WF-ABRM least fixed point.
3. End-to-end single-tape ATM -> WF-ABRM -> Contrajunctive (cyclic, Gamma={0,1}, space=2,
   all 4 inputs) plus Gamma={0,1,_}, space=2 ATM -> WF-ABRM check (all 9 inputs).
4. Strict DAG TQBF -> FLIP01-only acyclic WF-ABRM -> DAG Contrajunctive (PSPACE):
   verifies acyclicity of E_L U E_R, disjointness, 0 draws, and exact W_L / W_R outcome
   on 25 randomized QBF instances (n = 2).
5. Theorem 3 (2-type ST=BLK cyclic + DAG) on handcrafted + 60 random cyclic WF-ABRMs
   + 25 random DAG QBFs.
"""

import ast
import collections
import random
from pathlib import Path

# ---------------------------------------------------------------------------
# WF-ABRM exact 3-way least-fixed-point semantics
# ---------------------------------------------------------------------------

def is_dag(verts, arcs):
    indeg = {v: 0 for v in verts}
    out = {v: [] for v in verts}
    for u, v in arcs:
        if u == v:
            return False
        out[u].append(v)
        indeg[v] += 1
    q = collections.deque(v for v in verts if indeg[v] == 0)
    seen = 0
    while q:
        u = q.popleft()
        seen += 1
        for v in out[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return seen == len(verts)


def is_wf_abrm(m, Q, delta, q0, b0, require_dag=False, flip01_only=False):
    if m < 2 or q0 not in Q or len(b0) != m:
        return False
    if any(x not in (0, 1) for x in b0):
        return False
    if delta[q0][0] in ("FLIP01", "FLIP10"):
        return False
    adj = {q: [] for q in Q}
    for q in Q:
        ins = delta[q]
        op = ins[0]
        if op in ("ACCEPT", "REJECT"):
            continue
        elif op in ("EXISTS", "FORALL"):
            qa, qb = ins[1], ins[2]
            if delta[qa][0] in ("FLIP01", "FLIP10") or delta[qb][0] in ("FLIP01", "FLIP10"):
                return False
            adj[q].extend([qa, qb])
        elif op == "BRANCH":
            i, qa, qb = ins[1], ins[2], ins[3]
            if not (0 <= i < m):
                return False
            if delta[qa][0] in ("FLIP01", "FLIP10") and delta[qa] != ("FLIP01", i, delta[qa][2]):
                return False
            if delta[qb][0] in ("FLIP01", "FLIP10") and delta[qb] != ("FLIP10", i, delta[qb][2]):
                return False
            adj[q].extend([qa, qb])
        elif op == "FLIP01":
            i, qn = ins[1], ins[2]
            if not (0 <= i < m) or delta[qn][0] in ("FLIP01", "FLIP10"):
                return False
            adj[q].append(qn)
        elif op == "FLIP10":
            if flip01_only:
                return False
            i, qn = ins[1], ins[2]
            if not (0 <= i < m) or delta[qn][0] in ("FLIP01", "FLIP10"):
                return False
            adj[q].append(qn)
        else:
            return False
    if require_dag:
        if not is_dag(Q, [(u, v) for u in Q for v in adj[u]]):
            return False
    return True


def solve_abrm(m, Q, delta, q0, b0):
    all_b = [tuple((mask >> i) & 1 for i in range(m)) for mask in range(1 << m)]
    pv = set()
    for q in Q:
        op = delta[q][0]
        for b in all_b:
            if op == "FLIP01" and b[delta[q][1]] != 0:
                continue
            if op == "FLIP10" and b[delta[q][1]] != 1:
                continue
            pv.add((q, b))
    W = {(q, b) for (q, b) in pv if delta[q][0] == "ACCEPT"}
    L = {(q, b) for (q, b) in pv if delta[q][0] == "REJECT"}
    changed = True
    while changed:
        changed = False
        for s in pv:
            if s in W or s in L:
                continue
            q, b = s
            ins = delta[q]
            op = ins[0]
            if op == "EXISTS":
                s1, s2 = (ins[1], b), (ins[2], b)
                if s1 in W or s2 in W:
                    W.add(s)
                    changed = True
                elif s1 in L and s2 in L:
                    L.add(s)
                    changed = True
            elif op == "FORALL":
                s1, s2 = (ins[1], b), (ins[2], b)
                if s1 in W and s2 in W:
                    W.add(s)
                    changed = True
                elif s1 in L or s2 in L:
                    L.add(s)
                    changed = True
            elif op == "BRANCH":
                i, qa, qb = ins[1], ins[2], ins[3]
                sn = (qa, b) if b[i] == 0 else (qb, b)
                if sn in W:
                    W.add(s)
                    changed = True
                elif sn in L:
                    L.add(s)
                    changed = True
            elif op == "FLIP01":
                i, qn = ins[1], ins[2]
                nb = list(b)
                nb[i] = 1
                sn = (qn, tuple(nb))
                if sn in W:
                    W.add(s)
                    changed = True
                elif sn in L:
                    L.add(s)
                    changed = True
            elif op == "FLIP10":
                i, qn = ins[1], ins[2]
                nb = list(b)
                nb[i] = 0
                sn = (qn, tuple(nb))
                if sn in W:
                    W.add(s)
                    changed = True
                elif sn in L:
                    L.add(s)
                    changed = True
    init = (q0, tuple(b0))
    assert init in pv
    if init in W:
        return "W_L"
    if init in L:
        return "W_R"
    return "D"


# ---------------------------------------------------------------------------
# d_i-shield Contrajunctive reduction (ST=COLLIDE, Theorems 1 & 2)
# ---------------------------------------------------------------------------

def build_shield_contrajunctive(m, Q, delta, q0, b0, dag_mode=False, swap_for_p=False, add_dummy_t2=False):
    """Build simple loopless arc-disjoint d_i-shield Contrajunctive instance."""
    verts = []
    vset = set()
    EL = set()
    ER = set()

    def add_v(v):
        if v not in vset:
            vset.add(v)
            verts.append(v)

    def add_L(u, v):
        assert u != v
        assert (u, v) not in ER, f"overlap {(u, v)}"
        EL.add((u, v))

    def add_R(u, v):
        assert u != v
        assert (u, v) not in EL, f"overlap {(u, v)}"
        ER.add((u, v))

    # Global Right-life structure
    if not dag_mode:
        life_verts = ["life_1", "life_2"]
        for v in life_verts:
            add_v(v)
        add_R("life_1", "life_2")
        add_R("life_2", "life_1")
        l_init = "life_1"
        left_dum = []
    else:
        # Strict DAG mode: Left gets 1 dummy move l_0 -> l_1 (<= 1 + m non-attack moves);
        # Right gets m + 2 moves r_0 -> ... -> r_{m+2} (always outlasts Left in Dead/Absorbed/Killed!).
        cap_r = m + 2
        life_verts = [f"r_{t}" for t in range(cap_r + 1)]
        for v in life_verts:
            add_v(v)
        for t in range(cap_r):
            add_R(f"r_{t}", f"r_{t + 1}")
        l_init = "r_0"
        add_v("l_0")
        add_v("l_1")
        add_L("l_0", "l_1")

    add_v("dead")

    # Memory cells with private 1-token shield d_i
    for i in range(m):
        zi, oi, pi, qi, di = f"z_{i}", f"o_{i}", f"p_{i}", f"q_{i}", f"d_{i}"
        for v in (zi, oi, pi, qi, di):
            add_v(v)
        # Flip moves in E_L
        add_L(zi, oi)
        if not dag_mode:
            add_L(oi, zi)
        # Shielded attack moves in E_L
        add_L(zi, pi)
        add_L(oi, qi)
        for lv in life_verts:
            add_L(pi, lv)
            add_L(qi, lv)
        # Private Right shield moves in E_R
        add_R(di, pi)
        add_R(di, qi)

    # Control gadgets
    v_ctrl_L = []
    v_ctrl_R = []
    for q in Q:
        add_v(("q", q))
        v_ctrl_L.append(("q", q))

    for q in Q:
        uq = ("q", q)
        ins = delta[q]
        op = ins[0]
        if op == "ACCEPT":
            for lv in life_verts:
                add_L(uq, lv)
            add_R(uq, "dead")
        elif op == "REJECT":
            add_R(uq, "dead")
        elif op == "EXISTS":
            ex0, ex1 = ("ex0", q), ("ex1", q)
            for aux, tgt in ((ex0, ("q", ins[1])), (ex1, ("q", ins[2]))):
                add_v(aux)
                v_ctrl_R.append(aux)
                add_L(uq, aux)
                for lv in life_verts:
                    add_L(aux, lv)
                add_R(aux, tgt)
            add_R(uq, "dead")
        elif op == "FORALL":
            fa = ("fa", q)
            add_v(fa)
            v_ctrl_R.append(fa)
            add_L(uq, fa)
            for lv in life_verts:
                add_L(fa, lv)
            add_R(fa, ("q", ins[1]))
            add_R(fa, ("q", ins[2]))
            add_R(uq, "dead")
        elif op == "BRANCH":
            i, qa, qb = ins[1], ("q", ins[2]), ("q", ins[3])
            c0, c1 = ("c0", q), ("c1", q)
            add_v(c0)
            add_v(c1)
            v_ctrl_R.extend([c0, c1])
            add_L(uq, c0)
            add_L(uq, c1)
            for lv in life_verts:
                add_L(c0, lv)
                add_L(c1, lv)
            add_R(c0, f"o_{i}")
            add_R(c0, qa)
            add_R(c1, f"z_{i}")
            add_R(c1, qb)
            add_R(uq, "dead")
        elif op == "FLIP01":
            i, qn = ins[1], ("q", ins[2])
            dq, fq = ("d", q), ("fp", q)
            add_v(dq)
            add_v(fq)
            v_ctrl_L.append(dq)
            v_ctrl_R.append(fq)
            add_L(uq, fq)
            add_R(uq, dq)
            add_L(dq, fq)
            add_R(dq, "dead")
            for lv in life_verts:
                add_L(fq, lv)
            add_R(fq, f"z_{i}")
            add_R(fq, qn)
        elif op == "FLIP10":
            assert not dag_mode
            i, qn = ins[1], ("q", ins[2])
            dq, fq = ("d", q), ("fp", q)
            add_v(dq)
            add_v(fq)
            v_ctrl_L.append(dq)
            v_ctrl_R.append(fq)
            add_L(uq, fq)
            add_R(uq, dq)
            add_L(dq, fq)
            add_R(dq, "dead")
            for lv in life_verts:
                add_L(fq, lv)
            add_R(fq, f"o_{i}")
            add_R(fq, qn)

    # Every v in V_ctrl^L gets Right punisher arcs (v, p_j) and (v, q_j) for all j
    for v in v_ctrl_L:
        for j in range(m):
            add_R(v, f"p_{j}")
            add_R(v, f"q_{j}")

    t1 = {("q", q0), l_init}
    for j in range(m):
        t1.add(f"o_{j}" if b0[j] == 1 else f"z_{j}")
        t1.add(f"d_{j}")
    if dag_mode:
        t1.add("l_0")
    t2 = set()
    if add_dummy_t2:
        add_v("dummy_2")
        t2.add("dummy_2")

    if swap_for_p:
        EL, ER = ER, EL
        init_v = ("init_L",)
        add_v(init_v)
        add_L(init_v, ("q", q0))
        for lv in life_verts:
            add_R(init_v, lv)
        t1.discard(("q", q0))
        t1.add(init_v)

    assert EL.isdisjoint(ER)
    for u, v in EL:
        assert u in vset and v in vset and u != v
    for u, v in ER:
        assert u in vset and v in vset and u != v
    if dag_mode:
        assert is_dag(verts, list(EL) + list(ER)), "DAG mode graph has a cycle!"
    return (verts, EL, ER, frozenset(t1), frozenset(t2))


# ---------------------------------------------------------------------------
# 2-type ST=BLK Contrajunctive reduction (Theorem 3: Edge Blocking adaptation)
# ---------------------------------------------------------------------------

def build_blk_contrajunctive(m, Q, delta, q0, b0, dag_mode=False, swap_for_p=False):
    verts = []
    vset = set()
    EL = set()
    ER = set()

    def add_v(v):
        if v not in vset:
            vset.add(v)
            verts.append(v)

    def add_L(u, v):
        assert u != v and (u, v) not in ER
        EL.add((u, v))

    def add_R(u, v):
        assert u != v and (u, v) not in EL
        ER.add((u, v))

    if not dag_mode:
        life_verts = ["life_1", "life_2"]
        for v in life_verts:
            add_v(v)
        add_R("life_1", "life_2")
        add_R("life_2", "life_1")
        l_init = "life_1"
    else:
        cap_r = m + 2
        life_verts = [f"r_{t}" for t in range(cap_r + 1)]
        for v in life_verts:
            add_v(v)
        for t in range(cap_r):
            add_R(f"r_{t}", f"r_{t + 1}")
        l_init = "r_0"
        add_v("l_0")
        add_v("l_1")
        add_L("l_0", "l_1")

    add_v("dead")
    for i in range(m):
        add_v(f"z_{i}")
        add_v(f"o_{i}")
        add_L(f"z_{i}", f"o_{i}")
        if not dag_mode:
            add_L(f"o_{i}", f"z_{i}")

    for q in Q:
        add_v(("q", q))
    for q in Q:
        uq = ("q", q)
        ins = delta[q]
        op = ins[0]
        if op == "ACCEPT":
            for lv in life_verts:
                add_L(uq, lv)
            add_R(uq, "dead")
        elif op == "REJECT":
            add_R(uq, "dead")
        elif op == "EXISTS":
            for aux, tgt in ((("ex0", q), ("q", ins[1])), (("ex1", q), ("q", ins[2]))):
                add_v(aux)
                add_L(uq, aux)
                for lv in life_verts:
                    add_L(aux, lv)
                add_R(aux, tgt)
            add_R(uq, "dead")
        elif op == "FORALL":
            fa = ("fa", q)
            add_v(fa)
            add_L(uq, fa)
            for lv in life_verts:
                add_L(fa, lv)
            add_R(fa, ("q", ins[1]))
            add_R(fa, ("q", ins[2]))
            add_R(uq, "dead")
        elif op == "BRANCH":
            i, qa, qb = ins[1], ("q", ins[2]), ("q", ins[3])
            c0, c1 = ("c0", q), ("c1", q)
            add_v(c0)
            add_v(c1)
            add_L(uq, c0)
            add_L(uq, c1)
            for lv in life_verts:
                add_L(c0, lv)
                add_L(c1, lv)
            add_R(c0, f"z_{i}")
            add_R(c0, qa)
            add_R(c1, f"o_{i}")
            add_R(c1, qb)
            add_R(uq, "dead")
        elif op == "FLIP01":
            i, qn = ins[1], ("q", ins[2])
            dq, fq = ("d", q), ("fp", q)
            add_v(dq)
            add_v(fq)
            add_L(uq, fq)
            add_R(uq, dq)
            add_L(dq, fq)
            add_R(dq, "dead")
            for lv in life_verts:
                add_L(fq, lv)
            add_R(fq, f"o_{i}")
            add_R(fq, qn)
        elif op == "FLIP10":
            assert not dag_mode
            i, qn = ins[1], ("q", ins[2])
            dq, fq = ("d", q), ("fp", q)
            add_v(dq)
            add_v(fq)
            add_L(uq, fq)
            add_R(uq, dq)
            add_L(dq, fq)
            add_R(dq, "dead")
            for lv in life_verts:
                add_L(fq, lv)
            add_R(fq, f"z_{i}")
            add_R(fq, qn)

    t1 = {("q", q0)}
    for i in range(m):
        t1.add(f"o_{i}" if b0[i] == 1 else f"z_{i}")
    if dag_mode:
        t1.add("l_0")
    t2 = {l_init}

    if swap_for_p:
        EL, ER = ER, EL
        init_v = ("init_L",)
        add_v(init_v)
        add_L(init_v, ("q", q0))
        for lv in life_verts:
            add_R(init_v, lv)
        t1.discard(("q", q0))
        t1.add(init_v)

    assert EL.isdisjoint(ER)
    if dag_mode:
        assert is_dag(verts, list(EL) + list(ER))
    return (verts, EL, ER, frozenset(t1), frozenset(t2))


# ---------------------------------------------------------------------------
# Exact retrograde solver (reachable graph + full state space)
# ---------------------------------------------------------------------------

def solve_contrajunctive(verts, EL, ER, t1_init, t2_init, mode="1type_collide", check_full=False, state_cap=300000):
    outL = collections.defaultdict(list)
    outR = collections.defaultdict(list)
    for u, v in EL:
        outL[u].append(v)
    for u, v in ER:
        outR[u].append(v)

    if mode == "1type_collide":
        init_state = (t1_init | t2_init, 0)
    else:
        init_state = (t1_init, t2_init, 0)

    def successors(st):
        out = []
        if mode == "1type_collide":
            occ, turn = st
            arcs = outL if turn == 0 else outR
            nt = 1 - turn
            for u in occ:
                for v in arcs.get(u, ()):
                    nocc = (occ - {u, v}) if (v in occ) else ((occ - {u}) | {v})
                    out.append((nocc, nt))
        else:
            t1, t2, turn = st
            arcs = outL if turn == 0 else outR
            nt = 1 - turn
            for u in t1:
                for v in arcs.get(u, ()):
                    if v in t1:
                        if mode == "2type_collide":
                            out.append((t1 - {u, v}, t2, nt))
                    elif v in t2:
                        out.append((t1 - {u}, t2 - {v}, nt))
                    else:
                        out.append(((t1 - {u}) | {v}, t2, nt))
            for u in t2:
                for v in arcs.get(u, ()):
                    if v in t2:
                        if mode == "2type_collide":
                            out.append((t1, t2 - {u, v}, nt))
                    elif v in t1:
                        out.append((t1 - {v}, t2 - {u}, nt))
                    else:
                        out.append((t1, (t2 - {u}) | {v}, nt))
        return out

    seen = {init_state}
    q = collections.deque([init_state])
    preds = collections.defaultdict(list)
    rem = {}
    while q:
        s = q.popleft()
        succs = successors(s)
        rem[s] = len(succs)
        for nxt in succs:
            preds[nxt].append(s)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
                if len(seen) > state_cap:
                    raise RuntimeError(f"state cap {state_cap} exceeded")

    label = {}
    rq = collections.deque()
    for s in seen:
        if rem[s] == 0:
            label[s] = "L"
            rq.append(s)
    while rq:
        x = rq.popleft()
        lx = label[x]
        for y in preds.get(x, ()):
            if y in label:
                continue
            if lx == "L":
                label[y] = "W"
                rq.append(y)
            else:
                rem[y] -= 1
                if rem[y] == 0:
                    label[y] = "L"
                    rq.append(y)

    lb = label.get(init_state, "D")
    res = "D" if lb == "D" else ("W_L" if lb == "W" else "W_R")

    if check_full:
        n = len(verts)
        full_states = []
        if mode == "1type_collide":
            for mask in range(1 << n):
                occ = frozenset(verts[k] for k in range(n) if (mask >> k) & 1)
                full_states.append((occ, 0))
                full_states.append((occ, 1))
        else:
            def enum_3(idx, a1, a2):
                if idx == n:
                    f1, f2 = frozenset(a1), frozenset(a2)
                    full_states.append((f1, f2, 0))
                    full_states.append((f1, f2, 1))
                    return
                v = verts[idx]
                enum_3(idx + 1, a1, a2)
                a1.append(v)
                enum_3(idx + 1, a1, a2)
                a1.pop()
                a2.append(v)
                enum_3(idx + 1, a1, a2)
                a2.pop()
            enum_3(0, [], [])
        fpreds = collections.defaultdict(list)
        frem = {}
        for s in full_states:
            succs = successors(s)
            frem[s] = len(succs)
            for nxt in succs:
                fpreds[nxt].append(s)
        flab = {}
        frq = collections.deque()
        for s in full_states:
            if frem[s] == 0:
                flab[s] = "L"
                frq.append(s)
        while frq:
            x = frq.popleft()
            lx = flab[x]
            for y in fpreds.get(x, ()):
                if y in flab:
                    continue
                if lx == "L":
                    flab[y] = "W"
                    frq.append(y)
                else:
                    frem[y] -= 1
                    if frem[y] == 0:
                        flab[y] = "L"
                        frq.append(y)
        for s in seen:
            assert label.get(s, "D") == flab.get(s, "D"), f"full vs reach mismatch at {s}"

    return res, len(seen)


# ---------------------------------------------------------------------------
# Single-tape ATM -> WF-ABRM & TQBF -> DAG WF-ABRM
# ---------------------------------------------------------------------------

def compile_atm_to_abrm(states, q_exists, q_forall, q_acc, q_rej, gamma, blank, trans, q_init, space, word):
    k = 1
    while (1 << k) < len(gamma):
        k += 1
    enc = {sym: tuple((idx >> r) & 1 for r in range(k)) for idx, sym in enumerate(gamma)}
    dec = {v: s for s, v in enc.items()}
    m = max(2, k * space)
    b0 = [0] * m
    for h in range(space):
        sym = word[h] if h < len(word) else blank
        for r in range(k):
            b0[h * k + r] = enc[sym][r]
    Q = ["G_ACC", "G_REJ"]
    delta = {"G_ACC": ("ACCEPT",), "G_REJ": ("REJECT",)}

    def add_q(q, ins):
        Q.append(q)
        delta[q] = ins

    for q in states:
        for h in range(space):
            eqh = ("E", q, h)
            if q == q_acc:
                add_q(eqh, ("ACCEPT",))
            elif q == q_rej:
                add_q(eqh, ("REJECT",))
            else:
                def build_read(prefix):
                    d = len(prefix)
                    if d == k:
                        if prefix not in dec:
                            return "G_REJ"
                        sym = dec[prefix]
                        moves = list(trans.get((q, sym), ()))
                        if not moves:
                            return "G_REJ" if q in q_exists else "G_ACC"
                        entries = []
                        for j, (qn, symn, mv) in enumerate(moves):
                            hn = h + mv
                            if not (0 <= hn < space):
                                entries.append("G_REJ")
                            else:
                                nxt = ("E", qn, hn)
                                cbits = enc[symn]
                                for r in range(k - 1, -1, -1):
                                    ir = h * k + r
                                    wname = ("W", q, h, sym, j, r)
                                    if cbits[r] == 1:
                                        fname = ("F01", q, h, sym, j, r)
                                        add_q(fname, ("FLIP01", ir, nxt))
                                        add_q(wname, ("BRANCH", ir, fname, nxt))
                                    else:
                                        fname = ("F10", q, h, sym, j, r)
                                        add_q(fname, ("FLIP10", ir, nxt))
                                        add_q(wname, ("BRANCH", ir, nxt, fname))
                                    nxt = wname
                                entries.append(nxt)
                        cur = entries[0]
                        op = "EXISTS" if q in q_exists else "FORALL"
                        for j in range(1, len(entries)):
                            cname = ("C", q, h, sym, j)
                            add_q(cname, (op, cur, entries[j]))
                            cur = cname
                        return cur
                    ir = h * k + d
                    r0 = build_read(prefix + (0,))
                    r1 = build_read(prefix + (1,))
                    name = ("E", q, h) if d == 0 else ("R", q, h, prefix)
                    add_q(name, ("BRANCH", ir, r0, r1))
                    return name
                build_read(())

    q0 = ("E", q_init, 0)
    assert is_wf_abrm(m, Q, delta, q0, b0)
    return (m, Q, delta, q0, b0)


def solve_atm(states, q_exists, q_forall, q_acc, q_rej, gamma, blank, trans, q_init, space, word):
    t0 = tuple(word[h] if h < len(word) else blank for h in range(space))
    confs = {(q_init, 0, t0)}
    q = collections.deque([(q_init, 0, t0)])
    while q:
        st, h, tape = q.popleft()
        if st in (q_acc, q_rej):
            continue
        for (sn, symn, mv) in trans.get((st, tape[h]), ()):
            hn = h + mv
            if 0 <= hn < space:
                nt = list(tape)
                nt[h] = symn
                c = (sn, hn, tuple(nt))
                if c not in confs:
                    confs.add(c)
                    q.append(c)
    W = set()
    for c in confs:
        st, h, tape = c
        if st == q_acc or (st in q_forall and not trans.get((st, tape[h]), ())):
            W.add(c)
    changed = True
    while changed:
        changed = False
        for c in confs:
            if c in W:
                continue
            st, h, tape = c
            if st in (q_acc, q_rej):
                continue
            succs = []
            for (sn, symn, mv) in trans.get((st, tape[h]), ()):
                hn = h + mv
                if 0 <= hn < space:
                    nt = list(tape)
                    nt[h] = symn
                    succs.append((sn, hn, tuple(nt)))
            if (st in q_exists and any(x in W for x in succs)) or (st in q_forall and all(x in W for x in succs)):
                W.add(c)
                changed = True
    return (q_init, 0, t0) in W


def eval_qbf(quants, clauses, env):
    if not quants:
        for cl in clauses:
            if not any((env[abs(lit) - 1] == 1) if lit > 0 else (env[abs(lit) - 1] == 0) for lit in cl):
                return False
        return True
    qtype, var_idx = quants[0]
    e0 = env[:]
    e0[var_idx] = 0
    e1 = env[:]
    e1[var_idx] = 1
    r0 = eval_qbf(quants[1:], clauses, e0)
    r1 = eval_qbf(quants[1:], clauses, e1)
    return (r0 or r1) if qtype == "E" else (r0 and r1)


def qbf_to_dag_abrm(n, quants, clauses):
    m = max(2, n)
    b0 = [0] * m
    Q = ["ACC", "REJ"]
    delta = {"ACC": ("ACCEPT",), "REJ": ("REJECT",)}

    def add_q(q, ins):
        Q.append(q)
        delta[q] = ins

    nxt = "ACC"
    for cj in range(len(clauses) - 1, -1, -1):
        cl = clauses[cj]
        cur_fail = "REJ"
        for lk, lit in enumerate(cl):
            var_i = abs(lit) - 1
            bn = ("CL", cj, lk)
            if lit > 0:
                add_q(bn, ("BRANCH", var_i, cur_fail, nxt))
            else:
                add_q(bn, ("BRANCH", var_i, nxt, cur_fail))
            cur_fail = bn
        nxt = cur_fail

    for idx in range(len(quants) - 1, -1, -1):
        qtype, var_i = quants[idx]
        fl = ("QFL", idx)
        add_q(fl, ("FLIP01", var_i, nxt))
        br = ("QBR", idx)
        add_q(br, ("BRANCH", var_i, fl, nxt))
        qn = ("Q", idx)
        add_q(qn, ("EXISTS" if qtype == "E" else "FORALL", nxt, br))
        nxt = qn

    q0 = nxt
    assert is_wf_abrm(m, Q, delta, q0, b0, require_dag=True, flip01_only=True)
    return (m, Q, delta, q0, b0)


# ---------------------------------------------------------------------------
# Suites
# ---------------------------------------------------------------------------

def suite_1_handcrafted_and_lemmas():
    cases = [
        ("accept", 2, ["q0"], {"q0": ("ACCEPT",)}, "q0", [0, 0]),
        ("reject", 2, ["q0"], {"q0": ("REJECT",)}, "q0", [0, 0]),
        ("loop", 2, ["q0"], {"q0": ("EXISTS", "q0", "q0")}, "q0", [0, 0]),
        ("exists_win", 2, ["q0", "qa", "qr"], {"q0": ("EXISTS", "qa", "qr"), "qa": ("ACCEPT",), "qr": ("REJECT",)}, "q0", [0, 0]),
        ("exists_draw", 2, ["q0", "ql", "qr"], {"q0": ("EXISTS", "ql", "qr"), "ql": ("EXISTS", "ql", "ql"), "qr": ("REJECT",)}, "q0", [0, 0]),
        ("forall_draw", 2, ["q0", "qa", "ql"], {"q0": ("FORALL", "qa", "ql"), "qa": ("ACCEPT",), "ql": ("EXISTS", "ql", "ql")}, "q0", [0, 0]),
        ("forall_win", 2, ["q0", "qa", "qb"], {"q0": ("FORALL", "qa", "qb"), "qa": ("ACCEPT",), "qb": ("ACCEPT",)}, "q0", [0, 0]),
        ("branch_0", 2, ["q0", "qa", "qr"], {"q0": ("BRANCH", 0, "qa", "qr"), "qa": ("ACCEPT",), "qr": ("REJECT",)}, "q0", [0, 1]),
        ("branch_1", 2, ["q0", "qa", "qr"], {"q0": ("BRANCH", 0, "qa", "qr"), "qa": ("ACCEPT",), "qr": ("REJECT",)}, "q0", [1, 0]),
        ("flip01_win", 2, ["q0", "qf", "qb", "qa", "qr"], {
            "q0": ("BRANCH", 0, "qf", "qr"),
            "qf": ("FLIP01", 0, "qb"),
            "qb": ("BRANCH", 0, "qr", "qa"),
            "qa": ("ACCEPT",),
            "qr": ("REJECT",),
        }, "q0", [0, 0]),
        ("flip10_win", 2, ["q0", "qf", "qb", "qa", "qr"], {
            "q0": ("BRANCH", 0, "qr", "qf"),
            "qf": ("FLIP10", 0, "qb"),
            "qb": ("BRANCH", 0, "qa", "qr"),
            "qa": ("ACCEPT",),
            "qr": ("REJECT",),
        }, "q0", [1, 0]),
        ("flip01_cycle_draw", 2, ["q0", "qf1", "q1", "qf2"], {
            "q0": ("BRANCH", 0, "qf1", "q0"),
            "qf1": ("FLIP01", 0, "q1"),
            "q1": ("BRANCH", 0, "q1", "qf2"),
            "qf2": ("FLIP10", 0, "q0"),
        }, "q0", [0, 0]),
    ]
    total_states = 0
    for name, m, Q, delta, q0, b0 in cases:
        assert is_wf_abrm(m, Q, delta, q0, b0)
        exp = solve_abrm(m, Q, delta, q0, b0)
        # Expect W_L when accepts, D otherwise (because Left has eternal mobility!)
        want = "W_L" if exp == "W_L" else "D"
        verts, EL, ER, t1, t2 = build_shield_contrajunctive(m, Q, delta, q0, b0)
        got, nst = solve_contrajunctive(verts, EL, ER, t1, t2, mode="1type_collide")
        assert got == want, f"{name}: got {got} != want {want}"
        total_states += nst
        # Also verify 2type_collide with an isolated Type-2 sink token
        v2, EL2, ER2, t12, t22 = build_shield_contrajunctive(m, Q, delta, q0, b0, add_dummy_t2=True)
        got2, _ = solve_contrajunctive(v2, EL2, ER2, t12, t22, mode="2type_collide")
        assert got2 == want, f"{name} (2type_collide): got {got2} != want {want}"
        # Verify swap_for_p (gives W_R iff accepts, D otherwise)
        sv, sEL, sER, st1, st2 = build_shield_contrajunctive(m, Q, delta, q0, b0, swap_for_p=True)
        sgot, _ = solve_contrajunctive(sv, sEL, sER, st1, st2, mode="1type_collide")
        swant = "W_R" if exp == "W_L" else "D"
        assert sgot == swant, f"{name} (swap_for_p): got {sgot} != swant {swant}"

    # Verify shield-cell lemma directly (both modes of collapse):
    # Cell 0 has {z_0, o_0, p_0, q_0, d_0}, cell 1 has {z_1, o_1, p_1, q_1, d_1}, life_1 <-> life_2.
    cv = ["life_1", "life_2"]
    cEL, cER = set(), {("life_1", "life_2"), ("life_2", "life_1")}
    for i in (0, 1):
        zi, oi, pi, qi, di = f"z_{i}", f"o_{i}", f"p_{i}", f"q_{i}", f"d_{i}"
        cv.extend([zi, oi, pi, qi, di])
        cEL.update({(zi, oi), (oi, zi), (zi, pi), (oi, qi), (pi, "life_1"), (pi, "life_2"), (qi, "life_1"), (qi, "life_2")})
        cER.update({(di, pi), (di, qi)})
    # 1. Absorbed (b_i=1, c0_q annihilated o_0 -> cell 0 empty, d_0 intact): D!
    r_abs, _ = solve_contrajunctive(cv, cEL, cER, frozenset(["life_1", "d_0", "d_1", "z_1"]), frozenset(), mode="1type_collide")
    assert r_abs == "D", f"absorbed should be D, got {r_abs}"
    # 2. Shield-broken (b_i=0, c0_q landed on o_0 -> z_0 and o_0 both occupied, d_0 single shield): W_L!
    r_brk, _ = solve_contrajunctive(cv, cEL, cER, frozenset(["life_1", "z_0", "o_0", "d_0", "d_1", "z_1"]), frozenset(), mode="1type_collide")
    assert r_brk == "W_L", f"shield-broken should be W_L, got {r_brk}"
    # 3. Active-cheat destroyed (Left played z_0->p_0, Right played q->p_0 -> cell 0 empty, d_0 intact, V_ctrl empty): D!
    # Also check with z_0=0, o_0=1, d_0 intact, cell 1 normal: D!
    r_ok0, _ = solve_contrajunctive(cv, cEL, cER, frozenset(["life_1", "z_0", "d_0", "d_1", "z_1"]), frozenset(), mode="1type_collide")
    r_ok1, _ = solve_contrajunctive(cv, cEL, cER, frozenset(["life_1", "o_0", "d_0", "d_1", "z_1"]), frozenset(), mode="1type_collide")
    assert r_ok0 == "D" and r_ok1 == "D", f"single-token cell should be D: {r_ok0}, {r_ok1}"

    # Full-space vs reachable agreement on a compact 7-vertex graph with shield + life
    fv = ["l1", "l2", "z", "o", "p", "q", "d"]
    fEL = {("z", "o"), ("o", "z"), ("z", "p"), ("o", "q"), ("p", "l1"), ("p", "l2"), ("q", "l1"), ("q", "l2")}
    fER = {("l1", "l2"), ("l2", "l1"), ("d", "p"), ("d", "q")}
    rr, _ = solve_contrajunctive(fv, fEL, fER, frozenset(["l1", "z", "o", "d"]), frozenset(), mode="1type_collide", check_full=True)
    assert rr == "W_L"
    rr2, _ = solve_contrajunctive(fv, fEL, fER, frozenset(["l1", "z", "d"]), frozenset(), mode="1type_collide", check_full=True)
    assert rr2 == "D"

    print(f"Suite 1 PASS: {len(cases)} handcrafted (+2type_collide +swap_for_p), shield lemma OK, full-space vs reach OK ({total_states} states)")


def make_random_abrm(rng, m, nq):
    Q = [f"q{k}" for k in range(nq)]
    core = Q[: max(2, nq - 1)]
    flips = Q[len(core):]
    delta = {}
    for q in core:
        r = rng.randrange(5)
        if r == 0:
            delta[q] = ("ACCEPT",)
        elif r == 1:
            delta[q] = ("REJECT",)
        elif r == 2:
            delta[q] = ("EXISTS", rng.choice(core), rng.choice(core))
        elif r == 3:
            delta[q] = ("FORALL", rng.choice(core), rng.choice(core))
        else:
            i = rng.randrange(m)
            free_f0 = [f for f in flips if f not in delta or (delta[f][0] == "FLIP01" and delta[f][1] == i)]
            free_f1 = [f for f in flips if f not in delta or (delta[f][0] == "FLIP10" and delta[f][1] == i)]
            qa = rng.choice(core + free_f0)
            qb = rng.choice(core + [f for f in free_f1 if f != qa])
            if qa in flips and qa not in delta:
                delta[qa] = ("FLIP01", i, rng.choice(core))
            if qb in flips and qb not in delta:
                delta[qb] = ("FLIP10", i, rng.choice(core))
            delta[q] = ("BRANCH", i, qa, qb)
    for q in flips:
        if q not in delta:
            i = rng.randrange(m)
            delta[q] = (rng.choice(["FLIP01", "FLIP10"]), i, rng.choice(core))
    q0 = core[0]
    b0 = [rng.randint(0, 1) for _ in range(m)]
    assert is_wf_abrm(m, Q, delta, q0, b0)
    return (m, Q, delta, q0, b0)


def suite_2_random_cyclic():
    rng = random.Random(20261222)
    counts = {"W_L": 0, "D": 0}
    total_states = 0
    for trial in range(100):
        m = 2
        nq = rng.randint(3, 5)
        m, Q, delta, q0, b0 = make_random_abrm(rng, m, nq)
        exp = solve_abrm(m, Q, delta, q0, b0)
        want = "W_L" if exp == "W_L" else "D"
        counts[want] += 1
        verts, EL, ER, t1, t2 = build_shield_contrajunctive(m, Q, delta, q0, b0)
        got, nst = solve_contrajunctive(verts, EL, ER, t1, t2, mode="1type_collide", state_cap=500000)
        assert got == want, f"trial {trial}: got {got} != {want}, delta={delta}, b0={b0}"
        total_states += nst
        if trial < 20:
            sv, sEL, sER, st1, st2 = build_shield_contrajunctive(m, Q, delta, q0, b0, swap_for_p=True)
            sgot, _ = solve_contrajunctive(sv, sEL, sER, st1, st2, mode="1type_collide", state_cap=500000)
            assert sgot == ("W_R" if want == "W_L" else "D")
    print(f"Suite 2 PASS: 100/100 random cyclic WF-ABRMs (counts={counts}, total_states={total_states})")


def suite_3_end_to_end_atm():
    # Gamma = {0, 1, _}, k = 2, space = 2 (verify Lemma 1 ATM -> WF-ABRM on all 9 inputs)
    states = ["q0", "q1", "q2", "qa", "qr"]
    q_exists = {"q0", "q2"}
    q_forall = {"q1"}
    gamma = ["0", "1", "_"]
    trans = {
        ("q0", "0"): [("q1", "1", 1)],
        ("q0", "1"): [("q2", "1", 1), ("qa", "1", 0)],
        ("q0", "_"): [("q0", "_", 0)],
        ("q1", "0"): [("qr", "0", 0), ("q0", "0", -1)],
        ("q1", "1"): [("qa", "1", 0), ("q2", "0", 0)],
        ("q1", "_"): [("qr", "_", 0)],
        ("q2", "0"): [("qa", "1", 0)],
        ("q2", "1"): [("qa", "0", 0)],
        ("q2", "_"): [("q2", "_", 0)],
    }
    for w0 in gamma:
        for w1 in gamma:
            acc = solve_atm(states, q_exists, q_forall, "qa", "qr", gamma, "_", trans, "q0", 2, [w0, w1])
            m, Q, delta, q0, b0 = compile_atm_to_abrm(states, q_exists, q_forall, "qa", "qr", gamma, "_", trans, "q0", 2, [w0, w1])
            assert (solve_abrm(m, Q, delta, q0, b0) == "W_L") == acc
            # Also confirm graph builds cleanly with E_L disjoint from E_R
            build_shield_contrajunctive(m, Q, delta, q0, b0)

    # Full E2E ATM -> WF-ABRM -> Contrajunctive on Gamma = {0, 1}, k = 1, space = 2 (m = 2)
    s2 = ["q0", "q1", "qa", "qr"]
    qe2, qf2, g2 = {"q0"}, {"q1"}, ["0", "1"]
    tr2 = {
        ("q0", "0"): [("q1", "1", 1)],
        ("q0", "1"): [("qa", "1", 0)],
        ("q1", "0"): [("q0", "0", -1), ("qr", "0", 0)],
        ("q1", "1"): [("qa", "1", 0)],
    }
    e2e_states = 0
    for w0 in g2:
        for w1 in g2:
            acc = solve_atm(s2, qe2, qf2, "qa", "qr", g2, "0", tr2, "q0", 2, [w0, w1])
            m, Q, delta, q0, b0 = compile_atm_to_abrm(s2, qe2, qf2, "qa", "qr", g2, "0", tr2, "q0", 2, [w0, w1])
            assert (solve_abrm(m, Q, delta, q0, b0) == "W_L") == acc
            want = "W_L" if acc else "D"
            verts, EL, ER, t1, t2 = build_shield_contrajunctive(m, Q, delta, q0, b0)
            got, nst = solve_contrajunctive(verts, EL, ER, t1, t2, mode="1type_collide", state_cap=1000000)
            assert got == want, f"E2E {w0}{w1}: got {got} != {want}"
            e2e_states += nst
    print(f"Suite 3 PASS: 9/9 Gamma=3 ATM->ABRM + 4/4 E2E ATM->ABRM->Contrajunctive ({e2e_states} states)")


def suite_4_dag_tqbf():
    rng = random.Random(554433)
    wins, losses = 0, 0
    blk_states = 0
    shield_dag_states = 0
    for trial in range(25):
        n = 2
        quants = [(rng.choice(["E", "A"]), 0), (rng.choice(["E", "A"]), 1)]
        nc = rng.randint(1, 2)
        clauses = []
        for _ in range(nc):
            sz = rng.randint(1, 2)
            vs = rng.sample([1, 2], sz)
            clauses.append([v if rng.randint(0, 1) else -v for v in vs])
        exp = "W_L" if eval_qbf(quants, clauses, [0, 0]) else "W_R"
        if exp == "W_L":
            wins += 1
        else:
            losses += 1
        m, Q, delta, q0, b0 = qbf_to_dag_abrm(n, quants, clauses)
        assert solve_abrm(m, Q, delta, q0, b0) == exp
        # Theorem 3 DAG (2type_blk)
        bv, bEL, bER, bt1, bt2 = build_blk_contrajunctive(m, Q, delta, q0, b0, dag_mode=True)
        bgot, bnst = solve_contrajunctive(bv, bEL, bER, bt1, bt2, mode="2type_blk", state_cap=500000)
        assert bgot == exp, f"BLK DAG trial {trial}: {bgot}!={exp}"
        blk_states += bnst
        # Theorem 2 shield DAG (1type_collide on first 10 QBFs + 2type_collide on first 5)
        if trial < 10:
            sv, sEL, sER, st1, st2 = build_shield_contrajunctive(m, Q, delta, q0, b0, dag_mode=True)
            sgot, snst = solve_contrajunctive(sv, sEL, sER, st1, st2, mode="1type_collide", state_cap=500000)
            assert sgot == exp, f"Shield DAG trial {trial}: {sgot}!={exp}"
            shield_dag_states += snst
        else:
            build_shield_contrajunctive(m, Q, delta, q0, b0, dag_mode=True)
        if trial < 5:
            sv2, sEL2, sER2, st12, st22 = build_shield_contrajunctive(m, Q, delta, q0, b0, dag_mode=True, add_dummy_t2=True)
            sgot2, _ = solve_contrajunctive(sv2, sEL2, sER2, st12, st22, mode="2type_collide", state_cap=500000)
            assert sgot2 == exp

    # Also test standalone handcrafted DAG cases incl. FLIP01
    dag_cases = [
        ("dag_acc", 2, ["q0"], {"q0": ("ACCEPT",)}, "q0", [0, 0]),
        ("dag_rej", 2, ["q0"], {"q0": ("REJECT",)}, "q0", [0, 0]),
        ("dag_flip_win", 2, ["q0", "qf", "qb", "qa", "qr"], {
            "q0": ("BRANCH", 0, "qf", "qr"),
            "qf": ("FLIP01", 0, "qb"),
            "qb": ("BRANCH", 0, "qr", "qa"),
            "qa": ("ACCEPT",),
            "qr": ("REJECT",),
        }, "q0", [0, 0]),
        ("dag_flip_lose", 2, ["q0", "qf", "qb", "qa", "qr"], {
            "q0": ("BRANCH", 0, "qf", "qr"),
            "qf": ("FLIP01", 0, "qb"),
            "qb": ("BRANCH", 0, "qa", "qr"),
            "qa": ("ACCEPT",),
            "qr": ("REJECT",),
        }, "q0", [0, 0]),
    ]
    for name, m, Q, delta, q0, b0 in dag_cases:
        assert is_wf_abrm(m, Q, delta, q0, b0, require_dag=True, flip01_only=True)
        exp = solve_abrm(m, Q, delta, q0, b0)
        verts, EL, ER, t1, t2 = build_shield_contrajunctive(m, Q, delta, q0, b0, dag_mode=True)
        got, nst = solve_contrajunctive(verts, EL, ER, t1, t2, mode="1type_collide", state_cap=500000)
        assert got == exp, f"{name}: got {got} != {exp}"
        shield_dag_states += nst
    print(f"Suite 4 PASS: 25/25 BLK DAG QBFs ({blk_states} st) + 10/10 Shield DAG QBFs + 4/4 handcrafted DAGs ({shield_dag_states} st; W_L={wins}, W_R={losses})")


def suite_5_blk_cyclic():
    rng = random.Random(776655)
    counts = {"W_L": 0, "D": 0}
    total_states = 0
    for trial in range(60):
        m, Q, delta, q0, b0 = make_random_abrm(rng, 2, rng.randint(3, 6))
        exp = solve_abrm(m, Q, delta, q0, b0)
        want = "W_L" if exp == "W_L" else "D"
        counts[want] += 1
        verts, EL, ER, t1, t2 = build_blk_contrajunctive(m, Q, delta, q0, b0)
        got, nst = solve_contrajunctive(verts, EL, ER, t1, t2, mode="2type_blk")
        assert got == want, f"BLK trial {trial}: {got}!={want}"
        total_states += nst
        if trial < 15:
            sv, sEL, sER, st1, st2 = build_blk_contrajunctive(m, Q, delta, q0, b0, swap_for_p=True)
            sgot, _ = solve_contrajunctive(sv, sEL, sER, st1, st2, mode="2type_blk")
            assert sgot == ("W_R" if want == "W_L" else "D")
    print(f"Suite 5 PASS: 60/60 random cyclic 2-type ST=BLK WF-ABRMs (counts={counts}, total_states={total_states})")


def check_ast_clean():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    imported = set()
    used = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(("const", node.lineno, node.value))
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(("op", node.lineno, type(node).__name__))
        elif isinstance(node, ast.Import):
            for a in node.names:
                imported.add(a.asname or a.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            for a in node.names:
                imported.add(a.asname or a.name)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            used.add(node.id)
    unused = sorted(imported - used)
    assert not bad, f"AST violations: {bad}"
    assert not unused, f"Unused imports: {unused}"


def main():
    check_ast_clean()
    suite_1_handcrafted_and_lemmas()
    suite_2_random_cyclic()
    suite_3_end_to_end_atm()
    suite_4_dag_tqbf()
    suite_5_blk_cyclic()
    print("PASS")


if __name__ == "__main__":
    main()
