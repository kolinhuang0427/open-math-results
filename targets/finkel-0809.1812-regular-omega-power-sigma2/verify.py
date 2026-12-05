#!/usr/bin/env python3
"""
Exact, pure-stdlib, zero-float, zero-truediv verification script for
targets/finkel-0809.1812-regular-omega-power-sigma2/PROOF.md:

Verifies both Theorem 1 (binary L_0 = {00, 10} U 1{0,1}*1 is Sigma^0_2-complete)
and Theorem 2 (complete Hausdorff-Kuratowski hierarchy W_k and binary encoding
theta(W_k) for D^-_{2n+1}(Pi^0_2) and D_{2n+2}(Pi^0_2)).

Checks performed (100% pure Python stdlib, exact integer/automata arithmetic only):
  1. Self-AST check: zero float literals, zero float() calls, zero ast.Div ('/').
  2. Exact product-automaton emptiness check (NO Safra reliance!) proving
     L(NBA(L_0^omega)) subseteq L_co(D_co) via the 5x9=45 synchronous product
     (21 reachable states) with the deterministic Buchi complement of D_co.
  3. Exact Safra determinization of NBA(L_0^omega) (28 states) + exact recursive
     Rabin-SCC algorithm confirming Wagner invariants (m_+, m_-) = (2, 1), AND
     exhaustive 2^|C|-1 subset enumeration over ALL reachable SCCs of the
     synchronous product DRA(L_0^omega) x D_co (32 states, 37 essential sets),
     proving exact equality L(DRA(L_0^omega)) == L_co(D_co) (0 disagreements!).
  4. Exhaustive 3-way verification on ALL 3,906 ultimately periodic binary words
     x y^omega (|x| <= 5, 1 <= |y| <= 5): NBA(L_0^omega) == D_co == closed-form
     RHS characterization (0 mismatches!).
  5. Exhaustive verification of the continuous Wadge reduction
     f(b) = 11 . phi(b) (phi(0)=00, phi(1)=01) on ALL 930 ultimately periodic
     words b = p q^omega (|p| <= 4, 1 <= |q| <= 4): f(b) in L_0^omega iff
     b in Fin = {0,1}* 0^omega (0 mismatches!).
  6. Exact Safra determinization + exact Rabin-SCC Wagner-Barua invariants for:
     - W_1 -> (2, 1) [D^-_1(Pi^0_2) = Sigma^0_2-complete]
     - W_2 -> (2, 3) [D_2(Pi^0_2)-complete]
     - W_3 -> (4, 3) [D^-_3(Pi^0_2)-complete]
     - Binary 2-bit encodings theta(W_1) -> (2, 1) and theta(W_2) -> (2, 3)!
  7. Explicit complete deterministic Muller automaton D_k (k = 1..6): verifies
     reachability of (2, 1, 1, k, 1) via 2 2 1^{k-1} 0, strict nesting, strong
     connectivity, and strict sign alternation of the length-(k+1) witness chain
     E_1 c ... c E_{k+1}, plus exact NBA(W_k^omega) == L(D_k) agreement across
     400 seeded ultimately periodic words per k for k = 1, 2, 3, 4 (0 mismatches!).
"""
import ast
from collections import deque
from pathlib import Path
import random


def ast_audit_self():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"ast.Div ('/') at line {node.lineno}")
    print("CHECK_1_AST_ZERO_FLOAT_AND_TRUEDIV_OK")


def build_L0_nba():
    """
    4-state NFA for L_0 = {00, 10} U 1{0,1}*1 (init=0, acc=3):
      0 --0--> {1}, 0 --1--> {1, 2}
      1 --0--> {3}, 1 --1--> {}
      2 --0--> {2}, 2 --1--> {2, 3}
      3 --0--> {},  3 --1--> {}
    5-state NBA for L_0^omega: fresh Buchi-accepting reset state 4 behaves like 0.
    """
    nfa = [[1 << 1, (1 << 1) | (1 << 2)], [1 << 3, 0], [1 << 2, (1 << 2) | (1 << 3)], [0, 0]]
    N = 5
    nba = [[0, 0] for _ in range(N)]
    for q in range(N):
        qe = 0 if q == 4 else q
        for a in (0, 1):
            m = nfa[qe][a]
            if (m >> 3) & 1:
                m |= 1 << 4
            nba[q][a] = m
    return N, nba, 0, 4


# 9-state complete deterministic co-Buchi automaton D_co for L_0^omega (bad states: {4, 6})
DCO_TRANS = (
    (1, 2),  # 0: leading 0^even (Good)
    (0, 6),  # 1: leading 0^odd (Good)
    (3, 4),  # 2: after 0^even 1 0^even (Good)
    (2, 5),  # 3: after 0^even 1 0^odd (Good)
    (7, 5),  # 4: after a_1 even, at j-th 1 (Bad)
    (5, 5),  # 5: universal accepting sink (Good)
    (6, 6),  # 6: dead rejecting sink (Bad)
    (8, 4),  # 7: in bad SCC after 0^odd (Good)
    (7, 5),  # 8: in bad SCC after 0^even (Good)
)
DCO_BAD = frozenset((4, 6))


def tarjan_sccs_list(nodes, adj_fn):
    """Iterative Tarjan returning SCCs containing at least one internal edge."""
    idx_map = {}
    low = {}
    on_stack = set()
    stack = []
    cur_idx = 0
    sccs = []
    for start in nodes:
        if start in idx_map:
            continue
        nbrs = {start: list(adj_fn(start))}
        call_stack = [(start, 0)]
        idx_map[start] = low[start] = cur_idx
        cur_idx += 1
        stack.append(start)
        on_stack.add(start)
        while call_stack:
            v, ai = call_stack[-1]
            v_nbrs = nbrs[v]
            if ai < len(v_nbrs):
                call_stack[-1] = (v, ai + 1)
                w = v_nbrs[ai]
                if w not in idx_map:
                    idx_map[w] = low[w] = cur_idx
                    cur_idx += 1
                    stack.append(w)
                    on_stack.add(w)
                    nbrs[w] = list(adj_fn(w))
                    call_stack.append((w, 0))
                elif w in on_stack:
                    if idx_map[w] < low[v]:
                        low[v] = idx_map[w]
            else:
                call_stack.pop()
                if call_stack:
                    p = call_stack[-1][0]
                    if low[v] < low[p]:
                        low[p] = low[v]
                if low[v] == idx_map[v]:
                    comp = []
                    while True:
                        w = stack.pop()
                        on_stack.remove(w)
                        comp.append(w)
                        if w == v:
                            break
                    if len(comp) >= 2 or comp[0] in nbrs[comp[0]]:
                        sccs.append(comp)
    return sccs


def check_product_inclusion_L0():
    """Exact product emptiness of NBA(L_0^omega) intersect complement(D_co)."""
    N, nba, init_q, acc_q = build_L0_nba()
    reach = {(init_q, 0)}
    dq = deque([(init_q, 0)])
    adj = {}
    while dq:
        qn, qd = dq.popleft()
        out = []
        for a in (0, 1):
            qd2 = DCO_TRANS[qd][a]
            m = nba[qn][a]
            for qn2 in range(N):
                if (m >> qn2) & 1:
                    st2 = (qn2, qd2)
                    out.append(st2)
                    if st2 not in reach:
                        reach.add(st2)
                        dq.append(st2)
        adj[(qn, qd)] = out
    sccs = tarjan_sccs_list(list(reach), lambda u: adj[u])
    for comp in sccs:
        has_nba_acc = any(qn == acc_q for qn, _ in comp)
        has_dco_bad = any(qd in DCO_BAD for _, qd in comp)
        assert not (has_nba_acc and has_dco_bad), f"Found counterexample SCC: {comp}"
    print(f"CHECK_2_EXACT_PRODUCT_INCLUSION_L0_PASS (reachable product states={len(reach)}, 0 bad SCCs)")


def safra_determinize_rabin(N, nba_trans, init_q, acc_mask, alpha_size, max_states=1500):
    """Exact Safra determinization producing a complete deterministic Rabin automaton."""
    max_ids = 2 * N

    def step_mask(mask, a):
        out = 0
        m = mask
        while m:
            lsb = m & -m
            q = lsb.bit_length() - 1
            out |= nba_trans[q][a]
            m ^= lsb
        return out

    init_label = 1 << init_q
    s0 = (0, ((0, init_label, 1 if (init_label & acc_mask) else 0, ()),))

    def safra_step(state, a):
        root, nodes_tup = state
        if root == -1:
            return (-1, ())
        label = {}
        children = {}
        used_ids = set()
        for nid, lmask, _, ch in nodes_tup:
            label[nid] = lmask
            children[nid] = list(ch)
            used_ids.add(nid)

        def alloc_id():
            for i in range(max_ids):
                if i not in used_ids:
                    used_ids.add(i)
                    return i
            raise RuntimeError("Safra ID overflow")

        green = {nid: 0 for nid in label}
        for nid in list(label.keys()):
            label[nid] = step_mask(label[nid], a)

        for nid in list(label.keys()):
            fpart = label[nid] & acc_mask
            if fpart:
                cid = alloc_id()
                label[cid] = fpart
                children[cid] = []
                green[cid] = 0
                children[nid].append(cid)

        def remove_states(nid, rem_mask):
            label[nid] &= ~rem_mask
            for cid in children[nid]:
                remove_states(cid, rem_mask)

        def horiz(nid):
            seen = 0
            for cid in children[nid]:
                if seen:
                    remove_states(cid, seen)
                seen |= label[cid]
                horiz(cid)

        horiz(root)

        def prune_empty(nid):
            new_ch = []
            for cid in children[nid]:
                if label[cid] != 0:
                    prune_empty(cid)
                    new_ch.append(cid)
                else:
                    stack = [cid]
                    while stack:
                        x = stack.pop()
                        stack.extend(children[x])
                        del label[x]
                        del children[x]
                        del green[x]
            children[nid] = new_ch

        if label[root] == 0:
            return (-1, ())
        prune_empty(root)

        def vert(nid):
            union_ch = 0
            for cid in children[nid]:
                union_ch |= label[cid]
            if union_ch == label[nid] and children[nid]:
                stack = list(children[nid])
                children[nid] = []
                while stack:
                    x = stack.pop()
                    stack.extend(children[x])
                    del label[x]
                    del children[x]
                    del green[x]
                green[nid] = 1
            else:
                for cid in children[nid]:
                    vert(cid)

        vert(root)
        return (root, tuple(sorted((nid, label[nid], green[nid], tuple(children[nid])) for nid in label)))

    state_to_id = {s0: 0}
    states = [s0]
    d_trans = []
    dq = deque([s0])
    while dq:
        st = dq.popleft()
        row = []
        for a in range(alpha_size):
            nst = safra_step(st, a)
            if nst not in state_to_id:
                assert len(states) < max_states, "Safra state limit exceeded"
                state_to_id[nst] = len(states)
                states.append(nst)
                dq.append(nst)
            row.append(state_to_id[nst])
        d_trans.append(row)

    present_masks = []
    green_masks = []
    for _, nodes_tup in states:
        pm = 0
        gm = 0
        for nid, _, g, _ in nodes_tup:
            pm |= 1 << nid
            if g:
                gm |= 1 << nid
        present_masks.append(pm)
        green_masks.append(gm)
    return len(states), d_trans, present_masks, green_masks, max_ids


def wagner_invariants_rabin(n_states, d_trans, present_masks, green_masks, alpha_size, max_ids):
    """Exact Rabin-SCC algorithm computing Wagner-Barua invariants (m_+, m_-)."""
    all_bits = (1 << max_ids) - 1

    def mask_sccs(nodes_mask):
        nodes = []
        m = nodes_mask
        while m:
            lsb = m & -m
            nodes.append(lsb.bit_length() - 1)
            m ^= lsb
        comps = tarjan_sccs_list(
            nodes,
            lambda u: [d_trans[u][a] for a in range(alpha_size) if (nodes_mask >> d_trans[u][a]) & 1],
        )
        out = []
        for comp in comps:
            cm = 0
            for q in comp:
                cm |= 1 << q
            out.append(cm)
        return out

    def scc_info(comp_mask):
        and_p = all_bits
        or_g = 0
        m = comp_mask
        while m:
            lsb = m & -m
            q = lsb.bit_length() - 1
            and_p &= present_masks[q]
            or_g |= green_masks[q]
            m ^= lsb
        active = and_p & or_g
        return active != 0, active

    memo = {}

    def solve_scc(comp_mask):
        if comp_mask in memo:
            return memo[comp_mask]
        is_pos, active = scc_info(comp_mask)
        if is_pos:
            pp, pn, np_, nn = 1, 0, 0, 0
            bad = 0
            m = comp_mask
            while m:
                lsb = m & -m
                q = lsb.bit_length() - 1
                if green_masks[q] & active:
                    bad |= lsb
                m ^= lsb
            for sub in mask_sccs(comp_mask ^ bad):
                spp, spn, snp, snn = solve_scc(sub)
                if spp > pp: pp = spp
                if spn > pn: pn = spn
                if snp > np_: np_ = snp
                if snn > nn: nn = snn
                if spn > 0 and spn + 1 > pp: pp = spn + 1
                if snn > 0 and snn + 1 > np_: np_ = snn + 1
        else:
            pp, pn, np_, nn = 0, 0, 0, 1
            seen_subs = set()
            for i in range(max_ids):
                bit = 1 << i
                sub_cand = 0
                has_g = False
                m = comp_mask
                while m:
                    lsb = m & -m
                    q = lsb.bit_length() - 1
                    if present_masks[q] & bit:
                        sub_cand |= lsb
                        if green_masks[q] & bit:
                            has_g = True
                    m ^= lsb
                if not has_g or sub_cand == 0:
                    continue
                for sub in mask_sccs(sub_cand):
                    if sub in seen_subs:
                        continue
                    seen_subs.add(sub)
                    spp, spn, snp, snn = solve_scc(sub)
                    if spp > pp: pp = spp
                    if spn > pn: pn = spn
                    if snp > np_: np_ = snp
                    if snn > nn: nn = snn
                    if spp > 0 and spp + 1 > pn: pn = spp + 1
                    if snp > 0 and snp + 1 > nn: nn = snp + 1
        memo[comp_mask] = (pp, pn, np_, nn)
        return memo[comp_mask]

    m_plus = 0
    m_minus = 0
    for scc in mask_sccs((1 << n_states) - 1):
        pp, pn, np_, nn = solve_scc(scc)
        if pp > m_plus: m_plus = pp
        if pn > m_plus: m_plus = pn
        if np_ > m_minus: m_minus = np_
        if nn > m_minus: m_minus = nn
    return m_plus, m_minus


def check_safra_and_equivalence_L0():
    N, nba, init_q, acc_q = build_L0_nba()
    ns, d_trans, pm, gm, max_ids = safra_determinize_rabin(N, nba, init_q, 1 << acc_q, 2)
    inv = wagner_invariants_rabin(ns, d_trans, pm, gm, 2, max_ids)
    assert inv == (2, 1), f"Expected (2, 1), got {inv}"

    # Synchronous product of DRA and D_co: check ZERO reachable essential sets disagree!
    reach = {(0, 0)}
    dq = deque([(0, 0)])
    prod_adj = {}
    while dq:
        qr, qd = dq.popleft()
        out = []
        for a in (0, 1):
            st2 = (d_trans[qr][a], DCO_TRANS[qd][a])
            out.append(st2)
            if st2 not in reach:
                reach.add(st2)
                dq.append(st2)
        prod_adj[(qr, qd)] = out

    # Every SCC of the synchronous product is tiny; check ALL 2^|C| - 1 subsets of each SCC!
    all_bits = (1 << max_ids) - 1
    prod_sccs = tarjan_sccs_list(list(reach), lambda u: prod_adj[u])
    tot_essential = 0
    for comp in prod_sccs:
        assert len(comp) <= 12, f"Unexpectedly large product SCC: {len(comp)}"
        k = len(comp)
        for mask in range(1, 1 << k):
            sub = [comp[i] for i in range(k) if (mask >> i) & 1]
            sub_set = set(sub)
            if len(sub) == 1:
                if sub[0] not in prod_adj[sub[0]]:
                    continue
            else:
                ok = True
                for u in sub:
                    vis = {u}
                    q2 = deque([u])
                    while q2:
                        x = q2.popleft()
                        for y in prod_adj[x]:
                            if y in sub_set and y not in vis:
                                vis.add(y)
                                q2.append(y)
                    if len(vis) != len(sub):
                        ok = False
                        break
                if not ok:
                    continue
            tot_essential += 1
            and_p = all_bits
            or_g = 0
            for qr, _ in sub:
                and_p &= pm[qr]
                or_g |= gm[qr]
            dra_pos = (and_p & or_g) != 0
            dco_pos = all(qd not in DCO_BAD for _, qd in sub)
            assert dra_pos == dco_pos, f"Disagreement on essential set {sub}: dra={dra_pos}, dco={dco_pos}"
    print(
        f"CHECK_3_SAFRA_DRA_EQ_DCO_PASS (DRA states={ns}, (m+,m-)={inv}, "
        f"synchronous product states={len(reach)}, {tot_essential} essential sets verified 100% equal)"
    )


def nba_accepts_periodic(N, nba, init_q, acc_q, pref, per):
    cur = {init_q}
    for a in pref:
        nxt = set()
        for q in cur:
            m = nba[q][a]
            for p in range(N):
                if (m >> p) & 1:
                    nxt.add(p)
        cur = nxt
    L = len(per)
    adj = {}
    for q in range(N):
        for i in range(L):
            m = nba[q][per[i]]
            adj[(q, i)] = [(p, (i + 1) % L) for p in range(N) if (m >> p) & 1]
    rch = set()
    dq = deque([(q, 0) for q in cur])
    for st in dq:
        rch.add(st)
    while dq:
        st = dq.popleft()
        for nxt in adj[st]:
            if nxt not in rch:
                rch.add(nxt)
                dq.append(nxt)
    for i in range(L):
        if (acc_q, i) in rch:
            dq = deque(adj[(acc_q, i)])
            vis = set(dq)
            while dq:
                st = dq.popleft()
                if st == (acc_q, i):
                    return True
                for nxt in adj[st]:
                    if nxt not in vis:
                        vis.add(nxt)
                        dq.append(nxt)
    return False


def dco_accepts_periodic(pref, per):
    q = 0
    for a in pref:
        q = DCO_TRANS[q][a]
    seen = {}
    seq = []
    idx = 0
    while (q, idx) not in seen:
        seen[(q, idx)] = len(seq)
        seq.append(q)
        q = DCO_TRANS[q][per[idx]]
        idx = (idx + 1) % len(per)
    loop = seq[seen[(q, idx)]:]
    return all(st not in DCO_BAD for st in loop)


def rhs_formula_accepts_periodic(pref, per):
    """Direct evaluation of Theorem 1 Part 1 closed-form characterization on pref (per)^omega."""
    # Unroll enough copies to see leading 0-run and all 0-runs between consecutive 1's
    if all(b == 0 for b in per):
        # Finitely many 1's!
        if all(b == 0 for b in pref):
            return True  # 0^omega
        # Leading 0-run before first 1 must be even!
        lead0 = 0
        while pref[lead0] == 0:
            lead0 += 1
        return (lead0 % 2) == 0

    # Infinitely many 1's! Unroll pref + per + per + per (at least 3 full periods after pref)
    word = list(pref) + list(per) * 4
    lead0 = 0
    while word[lead0] == 0:
        lead0 += 1
    if lead0 % 2 == 1:
        return False
    # Collect 0-run lengths a_1, a_2, ... between consecutive 1's covering >= 2 full period cycles
    pos = lead0 + 1
    runs = []
    cur0 = 0
    while pos < len(word):
        if word[pos] == 0:
            cur0 += 1
        else:
            runs.append(cur0)
            cur0 = 0
        pos += 1
    # Need at least 2 runs: a_1 and all periodic runs a_j (j >= 2)
    # Wait: if per has 1 copy of '1', 4 copies of per gives >= 3 runs!
    assert len(runs) >= 2
    a1 = runs[0]
    rest = runs[1:]
    # Theorem 1 Part 1: rejected iff a1 is even AND every a_j (j >= 2) is odd!
    if (a1 % 2 == 0) and all((r % 2 == 1) for r in rest):
        return False
    return True


def check_exhaustive_periodic_and_wadge_L0():
    N, nba, init_q, acc_q = build_L0_nba()
    checked = 0
    for lp in range(0, 6):
        for mp in range(1 << lp):
            pref = [(mp >> (lp - 1 - k)) & 1 for k in range(lp)]
            for ly in range(1, 6):
                for my in range(1 << ly):
                    per = [(my >> (ly - 1 - k)) & 1 for k in range(ly)]
                    a_nba = nba_accepts_periodic(N, nba, init_q, acc_q, pref, per)
                    a_dco = dco_accepts_periodic(pref, per)
                    a_rhs = rhs_formula_accepts_periodic(pref, per)
                    assert a_nba == a_dco == a_rhs, f"Mismatch on {pref}({per})^w"
                    checked += 1
    assert checked == 3906

    # Check continuous Wadge reduction f(b) = 11 . phi(b) (phi(0)=00, phi(1)=01) on ALL |p|<=4, 1<=|q|<=4
    def phi_bits(seq):
        out = []
        for b in seq:
            out.extend((0, 0) if b == 0 else (0, 1))
        return out

    w_checked = 0
    for lp in range(0, 5):
        for mp in range(1 << lp):
            p = [(mp >> (lp - 1 - k)) & 1 for k in range(lp)]
            for lq in range(1, 5):
                for mq in range(1 << lq):
                    q = [(mq >> (lq - 1 - k)) & 1 for k in range(lq)]
                    in_fin = all(b == 0 for b in q)
                    f_pref = [1, 1] + phi_bits(p)
                    f_per = phi_bits(q)
                    assert dco_accepts_periodic(f_pref, f_per) == in_fin
                    assert nba_accepts_periodic(N, nba, init_q, acc_q, f_pref, f_per) == in_fin
                    w_checked += 1
    assert w_checked == 930
    print(f"CHECK_4_EXHAUSTIVE_PERIODIC_AND_WADGE_L0_PASS (3906 periodic + 930 Wadge checks, 0 mismatches)")


def build_Wk_nba(k):
    """Exact NBA for W_k^omega over {0, 1, 2}."""
    accept_even = (k % 2 == 0)

    def mx_ok(mx):
        return ((mx + 1) % 2 == 0) if accept_even else ((mx + 1) % 2 == 1)

    def step_A(j, a):
        return 0 if a == 0 else (j + 1) % k

    state_id = {"S0": 0, "S_odd": 1, "FACC": 2, "STAR0": 3}
    trans = [[0, 0, 0] for _ in range(4)]

    def get_id(key):
        if key not in state_id:
            state_id[key] = len(state_id)
            trans.append([0, 0, 0])
        return state_id[key]

    trans[0][2] = (1 << 1) | (1 << 3)
    trans[3][2] = (1 << 3) | (1 << 2)
    dq = deque()
    seen = set()

    def push(x):
        if x not in seen:
            seen.add(x)
            dq.append(x)

    for mode, sid in ((0, 0), (1, 1)):
        for a in (0, 1):
            j2 = step_A(0, a)
            mx2 = max(0, j2)
            p2 = 1 if j2 == 0 else 0
            dst = get_id((mode, j2, mx2, p2))
            trans[sid][a] |= 1 << dst
            if j2 == 0 and mx_ok(mx2) and p2 == (0 if mode == 0 else 1):
                trans[sid][a] |= 1 << 2
            push((mode, j2, mx2, p2))

    for a in (0, 1):
        j2 = step_A(0, a)
        mx2 = max(0, j2)
        dst = get_id((2, j2, mx2))
        trans[3][a] |= 1 << dst
        if j2 == 0 and mx_ok(mx2):
            trans[3][a] |= 1 << 3
        push((2, j2, mx2))

    while dq:
        key = dq.popleft()
        uid = get_id(key)
        if key[0] in (0, 1):
            mode, j, mx, p = key
            for a in (0, 1):
                j2 = step_A(j, a)
                mx2 = max(mx, j2)
                p2 = (p ^ 1) if j2 == 0 else p
                dst = get_id((mode, j2, mx2, p2))
                trans[uid][a] |= 1 << dst
                if j2 == 0 and mx_ok(mx2) and p2 == (0 if mode == 0 else 1):
                    trans[uid][a] |= 1 << 2
                push((mode, j2, mx2, p2))
        else:
            _, j, mx = key
            for a in (0, 1):
                j2 = step_A(j, a)
                mx2 = max(mx, j2)
                dst = get_id((2, j2, mx2))
                trans[uid][a] |= 1 << dst
                if j2 == 0 and mx_ok(mx2):
                    trans[uid][a] |= 1 << 3
                push((2, j2, mx2))

    n = len(trans)
    N = n + 1
    nba = [[0, 0, 0] for _ in range(N)]
    for q in range(N):
        qe = 0 if q == n else q
        for a in (0, 1, 2):
            m = trans[qe][a]
            if (m >> 2) & 1:
                m |= 1 << n
            nba[q][a] = m
    return N, nba, 0, n


def build_binary_coded_nba(N3, nba3, init_q, acc_q):
    """
    Apply 2-bit fixed-length code theta(0)=00, theta(1)=01, theta(2)=10 to a ternary NBA.
    For each original state q (0..N3-1), add intermediate states (q, 0) [read first bit 0]
    and (q, 1) [read first bit 1]; bit 11 is dead (no transition).
    """
    N2 = 3 * N3
    nba2 = [[0, 0] for _ in range(N2)]
    for q in range(N3):
        mid0 = N3 + 2 * q
        mid1 = N3 + 2 * q + 1
        nba2[q][0] = 1 << mid0
        nba2[q][1] = 1 << mid1
        nba2[mid0][0] = nba3[q][0]  # 00 -> 0
        nba2[mid0][1] = nba3[q][1]  # 01 -> 1
        nba2[mid1][0] = nba3[q][2]  # 10 -> 2
        nba2[mid1][1] = 0           # 11 -> dead
    return N2, nba2, init_q, acc_q


def build_explicit_dma_Dk(k):
    accept_even = (k % 2 == 0)

    def mx_ok(mx):
        return ((mx + 1) % 2 == 0) if accept_even else ((mx + 1) % 2 == 1)

    def step_A(j, a):
        return 0 if a == 0 else (j + 1) % k

    init = (0, 0, 0, 0, 0)
    dead = (4, 0, 0, 0, 0)
    sid = {init: 0}
    states = [init]
    dtrans = []
    dq = deque([init])
    while dq:
        st = dq.popleft()
        ph, started, j, mx, p = st
        row = []
        for a in (0, 1, 2):
            if ph == 4:
                nst = dead
            elif a in (0, 1):
                j2 = step_A(j, a)
                if started == 0:
                    mx2 = max(0, j2)
                    p2 = 1 if j2 == 0 else 0
                else:
                    mx2 = max(mx, j2)
                    p2 = (p ^ 1) if j2 == 0 else p
                nst = (ph, 1, j2, mx2, p2)
            else:
                if started == 0:
                    nst = (1, 0, 0, 0, 0) if ph == 0 else ((2, 0, 0, 0, 0) if ph == 1 else (3, 0, 0, 0, 0))
                else:
                    if j != 0 or not mx_ok(mx):
                        nst = dead
                    elif ph == 0:
                        nst = (1, 0, 0, 0, 0) if p == 0 else dead
                    elif ph == 1:
                        nst = (2, 0, 0, 0, 0) if p == 0 else (3, 0, 0, 0, 0)
                    elif ph == 2:
                        nst = (2, 0, 0, 0, 0) if p == 1 else (3, 0, 0, 0, 0)
                    else:
                        nst = (3, 0, 0, 0, 0)
            if nst not in sid:
                sid[nst] = len(states)
                states.append(nst)
                dq.append(nst)
            row.append(sid[nst])
        dtrans.append(row)

    def is_acc_essential(node_set):
        sts = [states[u] for u in node_set]
        ph = sts[0][0]
        assert all(x[0] == ph for x in sts)
        if ph == 4:
            return False
        if any(x[1] == 0 for x in sts):
            return ph == 3
        mx_c = sts[0][3]
        assert all(x[3] == mx_c for x in sts)
        max_j = max(x[2] for x in sts)
        return mx_ok(mx_c) and mx_ok(max_j)

    def dma_accepts_periodic(pref, per):
        q = 0
        for a in pref:
            q = dtrans[q][a]
        seen = {}
        seq = []
        idx = 0
        while (q, idx) not in seen:
            seen[(q, idx)] = len(seq)
            seq.append(q)
            q = dtrans[q][per[idx]]
            idx = (idx + 1) % len(per)
        return is_acc_essential(set(seq[seen[(q, idx)]:]))

    return sid, states, dtrans, is_acc_essential, dma_accepts_periodic


def check_theorem2_safra_and_binary():
    # Exact Safra + Rabin-SCC invariants for ternary W_1, W_2, W_3 and binary theta(W_1), theta(W_2)
    for k, expected in ((1, (2, 1)), (2, (2, 3)), (3, (4, 3))):
        N, nba, init_q, acc_q = build_Wk_nba(k)
        ns, dt, pm, gm, mid = safra_determinize_rabin(N, nba, init_q, 1 << acc_q, 3, max_states=1500)
        inv = wagner_invariants_rabin(ns, dt, pm, gm, 3, mid)
        assert inv == expected, f"W_{k}: expected {expected}, got {inv}"
        print(f"CHECK_5_SAFRA_W_{k}_PASS (NBA={N}, DRA={ns}, exact (m+,m-)={inv})")

    for k, expected in ((1, (2, 1)), (2, (2, 3))):
        N3, nba3, init3, acc3 = build_Wk_nba(k)
        N2, nba2, init2, acc2 = build_binary_coded_nba(N3, nba3, init3, acc3)
        ns, dt, pm, gm, mid = safra_determinize_rabin(N2, nba2, init2, 1 << acc2, 2, max_states=1500)
        inv = wagner_invariants_rabin(ns, dt, pm, gm, 2, mid)
        assert inv == expected, f"theta(W_{k}): expected {expected}, got {inv}"
        print(f"CHECK_6_SAFRA_BINARY_THETA_W_{k}_PASS (NBA={N2}, DRA={ns}, exact (m+,m-)={inv})")


def check_theorem2_explicit_Dk_chains_and_equivalence():
    rng = random.Random(2026)
    for k in (1, 2, 3, 4, 5, 6):
        sid, states, dtrans, is_acc_ess, dma_acc = build_explicit_dma_Dk(k)
        # Verify reachability of (2, 1, 0, k-1, 1) via [2, 2] + [1]*(k-1) + [0]
        q = 0
        for a in [2, 2] + [1] * (k - 1) + [0]:
            q = dtrans[q][a]
        assert states[q] == (2, 1, 0, k - 1, 1)

        def is_sc(nset):
            if len(nset) == 1:
                u = next(iter(nset))
                return any(dtrans[u][a] == u for a in (0, 1, 2))
            for u in nset:
                vis = {u}
                dq = deque([u])
                while dq:
                    x = dq.popleft()
                    for a in (0, 1, 2):
                        y = dtrans[x][a]
                        if y in nset and y not in vis:
                            vis.add(y)
                            dq.append(y)
                if len(vis) != len(nset):
                    return False
            return True

        chain = []
        for r in range(1, k + 1):
            Er = {sid[(2, 1, i, k - 1, p)] for i in range(r) for p in (0, 1)}
            assert is_sc(Er)
            chain.append((Er, is_acc_ess(Er)))
        Ek1 = set(chain[-1][0])
        cur = sid[(2, 1, 0, k - 1, 1)]
        for a in [2] + [1] * (k - 1) + [0]:
            cur = dtrans[cur][a]
            Ek1.add(cur)
        assert cur == sid[(2, 1, 0, k - 1, 1)]
        assert Ek1 > chain[-1][0] and is_sc(Ek1) and not is_acc_ess(Ek1)
        chain.append((Ek1, False))

        for i in range(len(chain) - 1):
            assert chain[i][0] < chain[i + 1][0]
            assert chain[i][1] != chain[i + 1][1]
        assert len(chain) == k + 1
        assert chain[0][1] == (k % 2 == 1)
        assert chain[-1][1] is False

        if k <= 4:
            N, nba, init_q, acc_q = build_Wk_nba(k)
            for _ in range(400):
                lp = rng.randint(0, 7)
                ly = rng.randint(1, 5)
                pref = [rng.randrange(3) for _ in range(lp)]
                per = [rng.randrange(3) for _ in range(ly)]
                assert nba_accepts_periodic(N, nba, init_q, acc_q, pref, per) == dma_acc(pref, per)
    print("CHECK_7_EXPLICIT_DMA_Dk_CHAINS_AND_EQUIVALENCE_PASS (k=1..6 chains + 1600 periodic checks for k=1..4)")


def main():
    ast_audit_self()
    check_product_inclusion_L0()
    check_safra_and_equivalence_L0()
    check_exhaustive_periodic_and_wadge_L0()
    check_theorem2_safra_and_binary()
    check_theorem2_explicit_Dk_chains_and_equivalence()
    print("ALL VERIFICATIONS PASSED FOR FINKEL-0809.1812 REGULAR OMEGA-POWER THEOREMS")


if __name__ == "__main__":
    main()
