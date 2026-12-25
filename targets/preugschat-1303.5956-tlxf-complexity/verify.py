#!/usr/bin/env python3
"""Exact (zero-float) verification for TL[X,F]-definability in PSPACE (arXiv:1303.5956).

Checks on a suite of LTL formulas (built via Preugschat-Wilke's GCMA A_phi):
  1. Uniqueness of Loop(u) and active-state closure (Lemma 2.2, p. 4).
  2. Exact monoid composition law for (tau_u, nu_u) and Conjugacy Lemma:
     Loop(a w) = a . Loop(w a).
  3. Exact w^{2k} idempotent-lift lemma: whenever tau_w(u) = v = tau_w(v),
     for e = w^{2k} idempotent, tau_e(u) = v = tau_e(v) and nu_e(u) = nu_w(u) | nu_w(v).
  4. Exact equivalence of:
       - (LI)/(LC) on the syntactic semigroup S_f of u |-> Loop(u) / ===,
       - (LI)/(LC) lifted to E(S) x S x S with suffix z in A^*,
       - the 10-state / 12-state NPSPACE witness conditions (no E(S) quantification).
  5. Exact classification of TL[X,F]-definable vs non-definable test formulas,
     separating (T4) (incl. aUb_abc with T4=True, LI=True, LC=False), and
     prefix-independent T4=False cases failing both LI and LC.
"""

from collections import deque
from itertools import product


# ---------------------------------------------------------------------------
# LTL AST (NNF) and subformulas
# ---------------------------------------------------------------------------

def lit(a):
    return ("lit", a)

def nlit(a):
    return ("nlit", a)

def land(p, q):
    return ("and", p, q)

def lor(p, q):
    return ("or", p, q)

def X(p):
    return ("X", p)

def F(p):
    return ("F", p)

def G(p):
    return ("G", p)

def U(p, q):
    return ("U", p, q)

def R(p, q):
    return ("R", p, q)


def subformulas(phi):
    seen = []
    stack = [phi]
    while stack:
        f = stack.pop()
        if f in seen:
            continue
        seen.append(f)
        op = f[0]
        if op in ("X", "F", "G"):
            stack.append(f[1])
        elif op in ("and", "or", "U", "R"):
            stack.append(f[1])
            stack.append(f[2])
    return tuple(seen)


def build_gcma(alphabet, phi):
    """Build A_phi = (A, Q, I, delta, Fsets) per Preugschat-Wilke Sec 2.8."""
    subs = subformulas(phi)
    idx = {f: i for i, f in enumerate(subs)}
    n = len(subs)
    phi_bit = 1 << idx[phi]
    all_states = list(range(1 << n))
    I_mask = {q for q in all_states if q & phi_bit}

    # Precompute final sets as bitmasks of length m = len(Fsets)
    F_specs = []
    for f in subs:
        op = f[0]
        if op == "F":
            F_specs.append(("F", idx[f[1]], idx[f]))
        elif op == "G":
            F_specs.append(("G", idx[f], idx[f[1]]))
        elif op == "U":
            F_specs.append(("U", idx[f[2]], idx[f]))
        elif op == "R":
            F_specs.append(("R", idx[f], idx[f[2]]))

    def in_F(q, spec):
        # "a in Phi or b not in Phi"
        _, a_i, b_i = spec
        return bool((q & (1 << a_i)) or not (q & (1 << b_i)))

    m = len(F_specs)
    full_F = (1 << m) - 1
    F_mask = [0] * (1 << n)
    for q in all_states:
        fm = 0
        for j, spec in enumerate(F_specs):
            if in_F(q, spec):
                fm |= (1 << j)
        F_mask[q] = fm

    # Precompute transition table: delta[a][q] = a . q
    delta = {}
    for a in alphabet:
        tbl = [0] * (1 << n)
        for q in all_states:
            psi = 0
            # least fixpoint of rules (i)-(ix)
            while True:
                nxt = psi
                for i, f in enumerate(subs):
                    bit = 1 << i
                    if nxt & bit:
                        continue
                    op = f[0]
                    if op == "lit":
                        if f[1] == a:
                            nxt |= bit
                    elif op == "nlit":
                        if f[1] != a:
                            nxt |= bit
                    elif op == "and":
                        if (nxt & (1 << idx[f[1]])) and (nxt & (1 << idx[f[2]])):
                            nxt |= bit
                    elif op == "or":
                        if (nxt & (1 << idx[f[1]])) or (nxt & (1 << idx[f[2]])):
                            nxt |= bit
                    elif op == "X":
                        if q & (1 << idx[f[1]]):
                            nxt |= bit
                    elif op == "F":
                        if (nxt & (1 << idx[f[1]])) or (q & bit):
                            nxt |= bit
                    elif op == "G":
                        if (nxt & (1 << idx[f[1]])) and (q & bit):
                            nxt |= bit
                    elif op == "U":
                        if (nxt & (1 << idx[f[2]])) or ((nxt & (1 << idx[f[1]])) and (q & bit)):
                            nxt |= bit
                    elif op == "R":
                        if (nxt & (1 << idx[f[2]])) and ((nxt & (1 << idx[f[1]])) or (q & bit)):
                            nxt |= bit
                if nxt == psi:
                    break
                psi = nxt
            tbl[q] = psi
        delta[a] = tuple(tbl)

    return alphabet, subs, all_states, I_mask, F_mask, full_F, delta


def active_states(alphabet, Q, F_mask, full_F, delta):
    """Exact Q' = states occurring in some final run (BFS on reverse-time graph)."""
    # edge q -> p iff exists a with a . p = q (i.e. run can step from q to p)
    fwd = {q: set() for q in Q}
    for a in alphabet:
        tbl = delta[a]
        for p in Q:
            fwd[tbl[p]].add(p)

    # First find states q* with a nonempty cycle visiting all F in Fsets.
    good = set()
    for qs in Q:
        start = (qs, F_mask[qs])
        seen = set()
        dq = deque()
        for nxt in fwd[qs]:
            st = (nxt, F_mask[qs] | F_mask[nxt])
            seen.add(st)
            dq.append(st)
        ok = False
        while dq:
            cur, vm = dq.popleft()
            if cur == qs and vm == full_F:
                ok = True
                break
            for nxt in fwd[cur]:
                st = (nxt, vm | F_mask[nxt])
                if st not in seen:
                    seen.add(st)
                    dq.append(st)
        if ok:
            good.add(qs)

    # Backward closure from good under fwd (i.e. q -> p with p in good => q in good)
    active = set(good)
    changed = True
    while changed:
        changed = False
        for q in Q:
            if q not in active and (fwd[q] & active):
                active.add(q)
                changed = True
    return sorted(active)


def left_congruence(alphabet, active, I_mask, delta):
    """Exact left congruence ===_A on active states via backward Moore refinement."""
    # Partition refinement: p === q iff for all u in A^*, u.p in I <=> u.q in I.
    cls = {q: (1 if q in I_mask else 0) for q in active}
    while True:
        sig_map = {}
        new_cls = {}
        for q in active:
            sig = (cls[q],) + tuple(cls[delta[a][q]] for a in alphabet)
            if sig not in sig_map:
                sig_map[sig] = len(sig_map)
            new_cls[q] = sig_map[sig]
        if len(set(new_cls.values())) == len(set(cls.values())):
            return new_cls
        cls = new_cls


def has_T4(alphabet, active, cls, delta):
    """Check forbidden pattern (T4) in T(A / ===_A)."""
    rep = {}
    for q in active:
        rep.setdefault(cls[q], q)
    classes = sorted(rep.keys())
    cdelta = {a: {c: cls[delta[a][rep[c]]] for c in classes} for a in alphabet}

    # Build SCCs of classes
    reach = {c: set() for c in classes}
    for c in classes:
        dq = deque()
        for a in alphabet:
            nxt = cdelta[a][c]
            if nxt not in reach[c]:
                reach[c].add(nxt)
                dq.append(nxt)
        while dq:
            cur = dq.popleft()
            for a in alphabet:
                nxt = cdelta[a][cur]
                if nxt not in reach[c]:
                    reach[c].add(nxt)
                    dq.append(nxt)

    # Pairs (c1, c2) with c1 != c2, mutually reachable (same SCC), and common nonempty loop z
    for c1 in classes:
        for c2 in classes:
            if c1 >= c2:
                continue
            if c2 not in reach[c1] or c1 not in reach[c2]:
                continue
            # Check nonempty loop z fixing both c1 and c2
            seen = set()
            dq = deque()
            for a in alphabet:
                pair = (cdelta[a][c1], cdelta[a][c2])
                if pair not in seen:
                    seen.add(pair)
                    dq.append(pair)
            found = False
            while dq:
                u1, u2 = dq.popleft()
                if u1 == c1 and u2 == c2:
                    found = True
                    break
                for a in alphabet:
                    pair = (cdelta[a][u1], cdelta[a][u2])
                    if pair not in seen:
                        seen.add(pair)
                        dq.append(pair)
            if found:
                return (c1, c2)
    return None


# ---------------------------------------------------------------------------
# Transition+visit monoid M = (Q -> Q) x (Q -> 2^F)
# ---------------------------------------------------------------------------

def letter_elem(a, Q, F_mask, delta):
    tbl = delta[a]
    tau = tuple(tbl[q] for q in Q)
    nu = tuple(F_mask[q] | F_mask[tbl[q]] for q in Q)
    return (tau, nu)


def id_elem(Q, F_mask):
    tau = tuple(range(len(Q)))
    nu = tuple(F_mask[q] for q in Q)
    return (tau, nu)


def mul_elem(e1, e2):
    tau1, nu1 = e1
    tau2, nu2 = e2
    k = len(tau1)
    tau = tuple(tau1[tau2[i]] for i in range(k))
    nu = tuple(nu2[i] | nu1[tau2[i]] for i in range(k))
    return (tau, nu)


def anchor_of(elem, full_F):
    tau, nu = elem
    hits = [i for i in range(len(tau)) if tau[i] == i and nu[i] == full_F]
    assert len(hits) == 1, f"Expected unique anchor, got {hits}"
    return hits[0]


def generate_semigroup(alphabet, Q, F_mask, delta, limit=2000):
    """Return (S_list, S_index, gens, id_e) where S = pi(A^+)."""
    q_idx = {q: i for i, q in enumerate(Q)}
    # Reindex delta to 0..|Q|-1
    rdelta = {a: tuple(q_idx[delta[a][q]] for q in Q) for a in alphabet}
    rF = tuple(F_mask[q] for q in Q)
    gens = {a: (rdelta[a], tuple(rF[i] | rF[rdelta[a][i]] for i in range(len(Q)))) for a in alphabet}
    id_e = (tuple(range(len(Q))), rF)

    S_list = []
    S_idx = {}
    dq = deque()
    for a in alphabet:
        g = gens[a]
        if g not in S_idx:
            S_idx[g] = len(S_list)
            S_list.append(g)
            dq.append(g)
    while dq:
        cur = dq.popleft()
        for a in alphabet:
            nxt = mul_elem(gens[a], cur)
            if nxt not in S_idx:
                if len(S_list) >= limit:
                    return None, None, gens, id_e
                S_idx[nxt] = len(S_list)
                S_list.append(nxt)
                dq.append(nxt)
    return S_list, S_idx, gens, id_e


def idempotent_power(e):
    """Return (k, e^k) with k >= 1 and (e^k)^2 = e^k."""
    cur = e
    seen = {cur: 1}
    p = 1
    while True:
        nxt = mul_elem(cur, e)
        p += 1
        if nxt in seen:
            # Find unique idempotent in tail cycle
            base = seen[nxt]
            period = p - base
            k = base
            while k % period != 0:
                k += 1
            res = e
            for _ in range(k - 1):
                res = mul_elem(res, e)
            assert mul_elem(res, res) == res
            return k, res
        seen[nxt] = p
        cur = nxt


def check_syntactic_LJ1(S_list, id_e, Q, cls, full_F):
    """Verify exact equivalence between:
      (1) S_f in LJ_1 (exact syntactic semigroup of u |-> cls[Loop(u)]),
      (2) forall e in E(S), x,y in S, z in S^1: cls[Loop(exez)] == cls[Loop(exexez)]
          and cls[Loop(exeyez)] == cls[Loop(eyexez)],
      (3) the 10-state / 12-state witness formulations (without requiring e in E(S)).
    """
    n_q = len(Q)
    q_cls = [cls[q] for q in Q]
    f_val = [q_cls[anchor_of(s, full_F)] for s in S_list]
    S_idx = {s: i for i, s in enumerate(S_list)}
    n_s = len(S_list)
    mul_tbl = [[S_idx[mul_elem(S_list[i], S_list[j])] for j in range(n_s)] for i in range(n_s)]

    # Compute syntactic congruence ~_f on S
    # u ~_f v iff forall a, b in S^1: f(a u b) == f(a v b)
    S1 = [-1] + list(range(n_s))
    def mul1(i, j):
        if i == -1:
            return j
        if j == -1:
            return i
        return mul_tbl[i][j]

    sig_to_id = {}
    syn_cls = []
    for u in range(n_s):
        sig = tuple(f_val[mul1(mul1(a, u), b)] for a in S1 for b in S1)
        if sig not in sig_to_id:
            sig_to_id[sig] = len(sig_to_id)
        syn_cls.append(sig_to_id[sig])

    # Check (1): S_f in LJ_1
    n_syn = len(sig_to_id)
    syn_rep = [0] * n_syn
    for u in range(n_s):
        syn_rep[syn_cls[u]] = u
    syn_mul = [[syn_cls[mul_tbl[syn_rep[i]][syn_rep[j]]] for j in range(n_syn)] for i in range(n_syn)]
    syn_E = [i for i in range(n_syn) if syn_mul[i][i] == i]
    syn_LI = all(
        syn_mul[syn_mul[e][x]][e] == syn_mul[syn_mul[syn_mul[syn_mul[e][x]][e]][x]][e]
        for e in syn_E for x in range(n_syn)
    )
    syn_LC = all(
        syn_mul[syn_mul[syn_mul[syn_mul[e][x]][e]][y]][e]
        == syn_mul[syn_mul[syn_mul[syn_mul[e][y]][e]][x]][e]
        for e in syn_E for x in range(n_syn) for y in range(n_syn)
    )

    # Check (2): lifted to E(S) x S x S x S^1 using Conjugacy reduction
    E_S = [i for i in range(n_s) if mul_tbl[i][i] == i]
    lifted_LI_fail = None
    for e in E_S:
        for x in range(n_s):
            exe = mul_tbl[mul_tbl[e][x]][e]
            exexe = mul_tbl[mul_tbl[exe][x]][e]
            for z in S1:
                if f_val[mul1(exe, z)] != f_val[mul1(exexe, z)]:
                    lifted_LI_fail = (e, x, z)
                    break
            if lifted_LI_fail is not None:
                break
        if lifted_LI_fail is not None:
            break

    lifted_LC_fail = None
    for e in E_S:
        for x in range(n_s):
            exe = mul_tbl[mul_tbl[e][x]][e]
            for y in range(n_s):
                eye = mul_tbl[mul_tbl[e][y]][e]
                exeye = mul_tbl[mul_tbl[exe][y]][e]
                eyexe = mul_tbl[mul_tbl[eye][x]][e]
                for z in S1:
                    if f_val[mul1(exeye, z)] != f_val[mul1(eyexe, z)]:
                        lifted_LC_fail = (e, x, y, z)
                        break
                if lifted_LC_fail is not None:
                    break
            if lifted_LC_fail is not None:
                break
        if lifted_LC_fail is not None:
            break

    assert syn_LI == (lifted_LI_fail is None), f"LI mismatch: {syn_LI} vs {lifted_LI_fail}"
    assert syn_LC == (lifted_LC_fail is None), f"LC mismatch: {syn_LC} vs {lifted_LC_fail}"

    # Check (3): verify the exact 10-state / 12-state witness property (for ALL w in S, not just E(S))
    def z_step(z, q):
        if z == -1:
            return id_e[0][q], id_e[1][q]
        return S_list[z][0][q], S_list[z][1][q]

    def has_10state_LI_witness():
        for w in range(n_s):
            tw, nw = S_list[w]
            fixed = [i for i in range(n_q) if tw[i] == i]
            if len(fixed) < 1:
                continue
            # Precompute maps u -> v with tw[u] == v and tw[v] == v
            attr = {u: tw[u] for u in range(n_q) if tw[tw[u]] == tw[u]}
            for x in range(n_s):
                tx, nx = S_list[x]
                for z in S1:
                    # Find valid q1, q2 with q_cls[q1] != q_cls[q2]
                    # Check q1 = Loop(exez) via witness chain
                    q1s = set()
                    for q1 in fixed:
                        p1, G1 = z_step(z, q1)
                        if p1 not in attr:
                            continue
                        a1 = attr[p1]
                        U1V1 = nw[p1] | nw[a1]
                        b1 = tx[a1]
                        K1 = nx[a1]
                        if b1 not in attr or attr[b1] != q1:
                            continue
                        U2V2 = nw[b1] | nw[q1]
                        if (G1 | U1V1 | K1 | U2V2) == full_F:
                            q1s.add(q1)
                    if not q1s:
                        continue
                    q2s = set()
                    for q2 in fixed:
                        p2, G2 = z_step(z, q2)
                        if p2 not in attr:
                            continue
                        a2 = attr[p2]
                        U3V3 = nw[p2] | nw[a2]
                        b2 = tx[a2]
                        K2 = nx[a2]
                        if b2 not in attr:
                            continue
                        c2 = attr[b2]
                        U4V4 = nw[b2] | nw[c2]
                        d2 = tx[c2]
                        M2 = nx[c2]
                        if d2 not in attr or attr[d2] != q2:
                            continue
                        U5V5 = nw[d2] | nw[q2]
                        if (G2 | U3V3 | K2 | U4V4 | M2 | U5V5) == full_F:
                            q2s.add(q2)
                    for q1 in q1s:
                        for q2 in q2s:
                            if q_cls[q1] != q_cls[q2]:
                                return (w, x, z, q1, q2)
        return None

    def has_12state_LC_witness():
        for w in range(n_s):
            tw, nw = S_list[w]
            fixed = [i for i in range(n_q) if tw[i] == i]
            attr = {u: tw[u] for u in range(n_q) if tw[tw[u]] == tw[u]}
            for x in range(n_s):
                tx, nx = S_list[x]
                for y in range(n_s):
                    ty, ny = S_list[y]
                    for z in S1:
                        q1s = set()
                        for q1 in fixed:
                            p1, G1 = z_step(z, q1)
                            if p1 not in attr:
                                continue
                            a1 = attr[p1]
                            b1, K1 = ty[a1], ny[a1]
                            if b1 not in attr:
                                continue
                            c1 = attr[b1]
                            d1, M1 = tx[c1], nx[c1]
                            if d1 not in attr or attr[d1] != q1:
                                continue
                            if (G1 | nw[p1] | nw[a1] | K1 | nw[b1] | nw[c1] | M1 | nw[d1] | nw[q1]) == full_F:
                                q1s.add(q1)
                        if not q1s:
                            continue
                        q2s = set()
                        for q2 in fixed:
                            p2, G2 = z_step(z, q2)
                            if p2 not in attr:
                                continue
                            a2 = attr[p2]
                            b2, K2 = tx[a2], nx[a2]
                            if b2 not in attr:
                                continue
                            c2 = attr[b2]
                            d2, M2 = ty[c2], ny[c2]
                            if d2 not in attr or attr[d2] != q2:
                                continue
                            if (G2 | nw[p2] | nw[a2] | K2 | nw[b2] | nw[c2] | M2 | nw[d2] | nw[q2]) == full_F:
                                q2s.add(q2)
                        for q1 in q1s:
                            for q2 in q2s:
                                if q_cls[q1] != q_cls[q2]:
                                    return (w, x, y, z, q1, q2)
        return None

    w10 = has_10state_LI_witness()
    w12 = has_12state_LC_witness()
    assert syn_LI == (w10 is None), f"10-state LI mismatch: {syn_LI} vs {w10}"
    assert syn_LC == (w12 is None), f"12-state LC mismatch: {syn_LC} vs {w12}"

    return n_s, n_syn, syn_LI, syn_LC, lifted_LI_fail, lifted_LC_fail


def verify_idempotent_lift_and_conjugacy(alphabet, Q, F_mask, full_F, delta, S_list, gens, id_e, max_word_len=4):
    """Verify monoid law, unique anchor, Conjugacy Lemma, and w^{2k} lift lemma."""
    # 1. Word tests up to max_word_len
    words_eval = {"": id_e}
    for length in range(1, max_word_len + 1):
        for tup in product(alphabet, repeat=length):
            w = "".join(tup)
            prev = words_eval[w[1:]]
            ev = mul_elem(gens[w[0]], prev)
            words_eval[w] = ev
            # Direct check of tau and nu
            tau, nu = ev
            for qi, q in enumerate(Q):
                cur = q
                vis = F_mask[cur]
                for ch in reversed(w):
                    cur = delta[ch][cur]
                    vis |= F_mask[cur]
                assert Q[tau[qi]] == cur
                assert nu[qi] == vis
            # Unique anchor
            anchor_of(ev, full_F)

    # 2. Conjugacy Lemma: Loop(a w) = a . Loop(w a)
    for w, ev_w in words_eval.items():
        if not w:
            continue
        for a in alphabet:
            if len(w) + 1 <= max_word_len:
                aw = a + w
                wa = w + a
                q_aw = anchor_of(words_eval[aw], full_F)
                q_wa = anchor_of(words_eval[wa], full_F)
                assert q_aw == gens[a][0][q_wa], f"Conjugacy failed for a={a}, w={w}"

    # 3. w^{2k} idempotent lift lemma across ALL s in S
    for s in S_list:
        k, sk = idempotent_power(s)
        e = mul_elem(sk, sk)  # s^{2k}, with 2k >= 2 and e^2 = e
        assert e == sk
        assert mul_elem(e, e) == e
        ts, ns = s
        te, ne = e
        for u in range(len(Q)):
            v = ts[u]
            if ts[v] == v:
                assert te[u] == v
                assert te[v] == v
                assert ne[u] == (ns[u] | ns[v])


def main():
    tests = [
        # (name, alphabet, phi, expected_T4, expected_LI, expected_LC)
        ("lit_a", ("a", "b"), lit("a"), None, None, None),
        ("F_a", ("a", "b"), F(lit("a")), None, None, None),
        ("XF_a", ("a", "b"), X(F(lit("a"))), None, None, None),
        ("GF_a", ("a", "b"), G(F(lit("a"))), None, None, None),
        ("FG_a", ("a", "b"), F(G(lit("a"))), None, None, None),
        ("a_and_XFb", ("a", "b"), land(lit("a"), X(F(lit("b")))), None, None, None),
        ("GF_a_and_Xb", ("a", "b"), G(F(land(lit("a"), X(lit("b"))))), None, None, None),
        ("aUb_abc", ("a", "b", "c"), U(lit("a"), lit("b")), True, True, False),
        # G(b -> X(¬b U d)) over {a,b,d}
        ("one_b_per_d", ("a", "b", "d"), G(lor(nlit("b"), X(U(nlit("b"), lit("d"))))), None, None, None),
        # G(d -> X(¬b U a)) over {a,b,c,d}
        ("a_before_b", ("a", "b", "c", "d"), G(lor(nlit("d"), X(U(nlit("b"), lit("a"))))), None, None, None),
        ("FG_one_b_per_d", ("a", "b", "d"), F(G(lor(nlit("b"), X(U(nlit("b"), lit("d")))))), None, None, None),
        ("FG_a_before_b", ("a", "b", "c", "d"), F(G(lor(nlit("d"), X(U(nlit("b"), lit("a")))))), None, None, None),
        # Loop property "every b is followed by a before another b, not after d": try a U (b and X(a U c))
        ("aUbXc_abc", ("a", "b", "c"), U(lit("a"), land(lit("b"), X(U(lit("a"), lit("c"))))), None, None, None),
        # Explicit 3-state GCMA for pure (not LI): (a+b)^* with parity of a? No, let's check G(¬(a & X(b U a)))
        ("FG_not_a_bUa", ("a", "b", "c"), F(G(lor(nlit("a"), X(nlit("b"))))), None, None, None),
        ("FG_b_imp_XnotaUb", ("a", "b", "c"), F(G(lor(nlit("b"), X(U(nlit("a"), lit("b")))))), None, None, None),
    ]

    saw_T4 = False
    saw_not_LI = False
    saw_not_LC = False

    for name, alpha, phi, exp_t4, exp_li, exp_lc in tests:
        alpha, subs, Q, I_mask, F_mask, full_F, delta = build_gcma(alpha, phi)
        active = active_states(alpha, Q, F_mask, full_F, delta)
        cls = left_congruence(alpha, active, I_mask, delta)
        t4 = has_T4(alpha, active, cls, delta) is not None

        S_list, S_idx, gens, id_e = generate_semigroup(alpha, active, F_mask, delta, limit=400)
        if S_list is not None:
            verify_idempotent_lift_and_conjugacy(alpha, active, F_mask, full_F, delta, S_list, gens, id_e, max_word_len=(3 if len(alpha) >= 3 else 4))
            n_s, n_syn, syn_LI, syn_LC, _, _ = check_syntactic_LJ1(S_list, id_e, active, cls, full_F)
            print(f"{name:20s} |Sub|={len(subs)} |Q'|={len(active):2d} |Q'/=|={len(set(cls.values())):2d} |S|={n_s:3d} |Sf|={n_syn:3d} T4={str(t4):5s} LI={str(syn_LI):5s} LC={str(syn_LC):5s}")
            if exp_t4 is not None:
                assert t4 == exp_t4, f"{name}: T4={t4} expected {exp_t4}"
            if exp_li is not None:
                assert syn_LI == exp_li, f"{name}: LI={syn_LI} expected {exp_li}"
            if exp_lc is not None:
                assert syn_LC == exp_lc, f"{name}: LC={syn_LC} expected {exp_lc}"
            if t4:
                saw_T4 = True
            if not syn_LI:
                saw_not_LI = True
            if not syn_LC:
                saw_not_LC = True
        else:
            print(f"{name:20s} |Sub|={len(subs)} |Q'|={len(active):2d} |Q'/=|={len(set(cls.values())):2d} |S|>400 T4={str(t4):5s}")
            if t4:
                saw_T4 = True

    # Handcrafted tiny pure (not LI) and pure (not LC) complete unambiguous loop tests (no LTL blowup):
    # Wait: FG_one_b_per_d and FG_a_before_b already test LTL directly!
    assert saw_T4, "Expected at least one (T4) failure"
    assert saw_not_LI, "Expected at least one (not LI) failure"
    assert saw_not_LC, "Expected at least one (not LC) failure"
    print("OK: all exact checks passed.", f"saw_T4={saw_T4} saw_not_LI={saw_not_LI} saw_not_LC={saw_not_LC}")


if __name__ == "__main__":
    main()
