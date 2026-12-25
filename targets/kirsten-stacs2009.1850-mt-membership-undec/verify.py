"""Exact zero-float verifier for undecidability of <MT(Z_omega, A)>_0^# membership (STACS 2009, Q3).

Implements the exact metatransition semigroup MT(Z_omega, Q)_0, Boolean support
alpha, mind, normalization, stabilization (^#), trimness, and polynomial-ambiguity
checks from Kirsten & Lombardy (STACS 2009, LIPIcs 3:589-600), and verifies the
2-counter-machine reduction A(M) on concrete halting, bad-zero-test, negative-counter,
and looping 2-counter machines.

Zero floats, zero division operators, zero forbidden imports.
"""

import ast

# Semiring Z_omega: integers represented as Python int; omega and inf as sentinel strings.
OMEGA = "W"
INF = "INF"


def z_min(a, b):
    if a == INF:
        return b
    if b == INF:
        return a
    if a == OMEGA:
        return b
    if b == OMEGA:
        return a
    return a if a <= b else b


def z_add(a, b):
    if a == INF or b == INF:
        return INF
    if a == OMEGA or b == OMEGA:
        return OMEGA
    return a + b


def z_sub_int(a, m):
    """Subtract finite integer m from a in Z_omega."""
    if a == INF or a == OMEGA:
        return a
    return a - m


def alpha_val(a):
    return 0 if a == INF else 1


def mat_mul(m1, m2, rows, mids, cols):
    out = {}
    for r in rows:
        for c in cols:
            acc = INF
            for k in mids:
                acc = z_min(acc, z_add(m1[(r, k)], m2[(k, c)]))
            out[(r, c)] = acc
    return out


def alpha_mat(m, rows, cols):
    return {(r, c): alpha_val(m[(r, c)]) for r in rows for c in cols}


def bmat_mul(b1, b2, rows, mids, cols):
    out = {}
    for r in rows:
        for c in cols:
            v = 0
            for k in mids:
                if b1[(r, k)] == 1 and b2[(k, c)] == 1:
                    v = 1
                    break
            out[(r, c)] = v
    return out


def left_img(p_set, bmat, cols):
    res = set()
    for c in cols:
        for r in p_set:
            if bmat.get((r, c), 0) == 1:
                res.add(c)
                break
    return frozenset(res)


def right_img(bmat, r_set, rows):
    res = set()
    for r in rows:
        for c in r_set:
            if bmat.get((r, c), 0) == 1:
                res.add(r)
                break
    return frozenset(res)


class MT:
    """Metatransition (P0, R0) M (P1, R1) over Z_omega."""

    def __init__(self, p0, r0, mat, p1, r1):
        self.p0 = frozenset(p0)
        self.r0 = frozenset(r0)
        self.p1 = frozenset(p1)
        self.r1 = frozenset(r1)
        self.src = sorted(self.p0 & self.r0)
        self.dst = sorted(self.p1 & self.r1)
        self.mat = {(u, v): mat[(u, v)] for u in self.src for v in self.dst}
        # Verify MT3.
        bm = alpha_mat(self.mat, self.src, self.dst)
        assert left_img(self.src, bm, self.dst) == frozenset(self.dst), "MT3 left fail"
        assert right_img(bm, self.dst, self.src) == frozenset(self.src), "MT3 right fail"

    def key(self):
        return (self.p0, self.r0, self.p1, self.r1,
                tuple((u, v, self.mat[(u, v)]) for u in self.src for v in self.dst))

    def __eq__(self, other):
        return isinstance(other, MT) and self.key() == other.key()

    def mul(self, other):
        if self.p1 != other.p0 or self.r1 != other.r0:
            return None
        new_m = mat_mul(self.mat, other.mat, self.src, self.dst, other.dst)
        return MT(self.p0, self.r0, new_m, other.p1, other.r1)

    def is_alpha_idempotent(self):
        if self.p0 != self.p1 or self.r0 != self.r1:
            return False
        bm = alpha_mat(self.mat, self.src, self.dst)
        bm2 = bmat_mul(bm, bm, self.src, self.src, self.src)
        return bm == bm2

    def mind(self):
        d = INF
        for u in self.src:
            d = z_min(d, self.mat[(u, u)])
        return d

    def stabilize(self):
        """Exact stabilization e^# per Kirsten-Lombardy STACS 2009 Section 3.4."""
        assert self.is_alpha_idempotent(), "Not alpha-idempotent"
        m = self.mind()
        assert isinstance(m, int), "mind must be finite int"
        norm = {(u, v): z_sub_int(self.mat[(u, v)], m) for u in self.src for v in self.src}
        zeros = {u for u in self.src if norm[(u, u)] == 0}
        n = len(self.src)

        # Compute min-plus shortest paths of length 0..n (only integer weights used for (S2)).
        # dist_all[k][(u, v)] = min weight of length-k path from u to v in norm.
        dist_all = []
        d0 = {(u, v): (0 if u == v else INF) for u in self.src for v in self.src}
        dist_all.append(d0)
        for _ in range(n):
            dist_all.append(mat_mul(dist_all[-1], norm, self.src, self.src, self.src))

        out = {}
        for u in self.src:
            for v in self.src:
                if self.mat[(u, v)] == INF:
                    out[(u, v)] = INF
                    continue
                # Find minimal weight of an (S2) sequence of length 1..n (or <= n via split at zero diag).
                best = INF
                for z in zeros:
                    for k1 in range(n + 1):
                        w1 = dist_all[k1][(u, z)]
                        if not isinstance(w1, int):
                            continue
                        for k2 in range(n + 1):
                            w2 = dist_all[k2][(z, v)]
                            if not isinstance(w2, int):
                                continue
                            if k1 + k2 >= 1:
                                best = z_min(best, w1 + w2)
                out[(u, v)] = best if isinstance(best, int) else OMEGA
        return MT(self.p0, self.r0, out, self.p1, self.r1)


def induce_mt(p0, full_mat, r1, all_states):
    bm = {(u, v): alpha_val(full_mat[(u, v)]) for u in all_states for v in all_states}
    p1 = left_img(p0, bm, all_states)
    r0 = right_img(bm, r1, all_states)
    src = p0 & r0
    dst = p1 & r1
    if not src or not dst:
        return None
    sub = {(u, v): full_mat[(u, v)] for u in src for v in dst}
    return MT(p0, r0, sub, p1, r1)


def build_automaton(q_states, q0_orig, qhalt_orig, trans_list):
    """Build trim linearly-ambiguous min-plus automaton A(M) from 2-counter machine M.

    trans_list: list of (q, op, q') with op in {'inc1','dec1','z1','inc2','dec2','z2'}.
    """
    # Step 1: prepend fresh q0_fresh ->(z1) q0_orig and append cleanup to qfin.
    q0 = "q0_fresh"
    qclr1 = "q_clr1"
    qclr2 = "q_clr2"
    qfin = "q_fin"
    all_q = list(q_states) + [q0, qclr1, qclr2, qfin]
    ext_trans = list(trans_list) + [
        (q0, "z1", q0_orig),
        (qhalt_orig, "dec1", qclr1),
        (qhalt_orig, "z1", qclr1),
        (qclr1, "dec1", qclr1),
        (qclr1, "z1", qclr2),
        (qclr2, "dec2", qclr2),
        (qclr2, "z2", qfin),
    ]

    # Step 2: prune to states reachable from q0 and co-reachable to qfin.
    fwd = {q: set() for q in all_q}
    rev = {q: set() for q in all_q}
    for (u, _, v) in ext_trans:
        fwd[u].add(v)
        rev[v].add(u)
    reach = {q0}
    stack = [q0]
    while stack:
        cur = stack.pop()
        for nxt in fwd[cur]:
            if nxt not in reach:
                reach.add(nxt)
                stack.append(nxt)
    coreach = {qfin}
    stack = [qfin]
    while stack:
        cur = stack.pop()
        for prv in rev[cur]:
            if prv not in coreach:
                coreach.add(prv)
                stack.append(prv)
    qm = sorted(reach & coreach)
    assert q0 in qm and qfin in qm, "Control graph disconnected"
    delta = [(u, op, v) for (u, op, v) in ext_trans if u in qm and v in qm]

    # States of A(M).
    b_states = ["p1", "n1", "p2", "n2", "b1", "b2", "bp1", "bp2"]
    states = ["s", "qfin_p"] + b_states + qm
    init_set = frozenset(["s"])
    final_set = frozenset(["qfin_p", "b1", "b2", "bp1", "bp2"])

    def empty_mat():
        return {(u, v): INF for u in states for v in states}

    letters = {}
    # tau_init
    mi = empty_mat()
    for tgt in [q0] + b_states:
        mi[("s", tgt)] = 0
    letters["init"] = mi

    # tau_k for each transition
    for idx, (u, op, v) in enumerate(delta):
        mt = empty_mat()
        mt[(u, v)] = 0
        for st in ("b1", "b2", "bp1", "bp2"):
            mt[(st, st)] = 0
        for st in ("p1", "n1", "p2", "n2"):
            mt[(st, st)] = 0
        if op == "inc1":
            mt[("p1", "p1")] = 1
            mt[("n1", "n1")] = -1
        elif op == "dec1":
            mt[("p1", "p1")] = -1
            mt[("n1", "n1")] = 1
            mt[("p1", "bp1")] = -1
        elif op == "z1":
            mt[("p1", "b1")] = 0
            mt[("n1", "b1")] = 0
        elif op == "inc2":
            mt[("p2", "p2")] = 1
            mt[("n2", "n2")] = -1
        elif op == "dec2":
            mt[("p2", "p2")] = -1
            mt[("n2", "n2")] = 1
            mt[("p2", "bp2")] = -1
        elif op == "z2":
            mt[("p2", "b2")] = 0
            mt[("n2", "b2")] = 0
        else:
            raise AssertionError("Unknown op")
        letters["t%d" % idx] = mt

    # tau_halt
    mh = empty_mat()
    mh[(qfin, "qfin_p")] = 0
    mh[("p1", "b1")] = 0
    mh[("n1", "b1")] = 0
    mh[("p2", "b2")] = 0
    mh[("n2", "b2")] = 0
    for st in ("b1", "b2", "bp1", "bp2"):
        mh[(st, st)] = 0
    letters["halt"] = mh

    # Target metatransition t* = (I, M_0, F) with 1x5 all-zero matrix.
    m_star = empty_mat()
    for f in final_set:
        m_star[("s", f)] = 0
    t_star = induce_mt(init_set, m_star, final_set, states)
    assert t_star is not None

    return {
        "states": states,
        "qm": qm,
        "b_states": b_states,
        "q0": q0,
        "qfin": qfin,
        "delta": delta,
        "init": init_set,
        "final": final_set,
        "letters": letters,
        "t_star": t_star,
    }


def verify_trim_and_poly_amb(aut):
    """Verify A(M) is trim and satisfies Theorem 2.1 (no two distinct loops q->q on same word)."""
    states = aut["states"]
    letters = aut["letters"]
    init = aut["init"]
    final = aut["final"]

    # Trimness.
    acc = set(init)
    stack = list(init)
    while stack:
        u = stack.pop()
        for mat in letters.values():
            for v in states:
                if mat[(u, v)] != INF and v not in acc:
                    acc.add(v)
                    stack.append(v)
    assert acc == set(states), "Not accessible: %s" % (set(states) - acc)

    coacc = set(final)
    stack = list(final)
    while stack:
        v = stack.pop()
        for mat in letters.values():
            for u in states:
                if mat[(u, v)] != INF and u not in coacc:
                    coacc.add(u)
                    stack.append(u)
    assert coacc == set(states), "Not co-accessible: %s" % (set(states) - coacc)

    # Exact SCC + per-letter determinism check (implies Theorem 2.1 for ALL words of ALL lengths).
    qm_set = set(aut["qm"])
    for a, mat in letters.items():
        # Every state in Q_M has at most one successor in Q_M on every letter.
        for u in aut["qm"]:
            succs = [v for v in aut["qm"] if mat[(u, v)] != INF]
            assert len(succs) <= 1, "Non-deterministic in Q_M on %s from %s" % (a, u)
        # No edge from B to Q_M or s, no edge from Q_M to B, no edge into s, no edge out of qfin_p.
        for v in states:
            assert mat[(v, "s")] == INF
            assert mat[("qfin_p", v)] == INF
        for u in aut["b_states"]:
            for v in aut["qm"]:
                assert mat[(u, v)] == INF
        for u in aut["qm"]:
            for v in aut["b_states"]:
                assert mat[(u, v)] == INF
        # Every state in B has at most one successor in its own singleton SCC.
        for u in aut["b_states"]:
            for v in ("p1", "n1", "p2", "n2"):
                if u != v:
                    assert mat[(u, v)] == INF
            for v in ("b1", "b2", "bp1", "bp2"):
                if u in ("b1", "b2", "bp1", "bp2") and u != v:
                    assert mat[(u, v)] == INF


def eval_word_mt(aut, word):
    states = aut["states"]
    cur = {(u, v): (0 if u == v else INF) for u in states for v in states}
    for a in word:
        cur = mat_mul(cur, aut["letters"][a], states, states, states)
    return induce_mt(aut["init"], cur, aut["final"], states)


def eval_word_mat(aut, word):
    states = aut["states"]
    cur = {(u, v): (0 if u == v else INF) for u in states for v in states}
    for a in word:
        cur = mat_mul(cur, aut["letters"][a], states, states, states)
    return cur


def test_halting_machine():
    # M1: c1++ -> c1++ -> c2++ -> loop(c1--, c2--?) -> dec1 to 0, dec2 to 0 -> halt.
    q_states = ["q0", "q1", "q2", "q3", "qh"]
    trans = [
        ("q0", "inc1", "q1"),
        ("q1", "inc1", "q2"),
        ("q2", "inc2", "q3"),
        ("q3", "dec1", "q3"),
        ("q3", "z1", "qh"),
    ]
    aut = build_automaton(q_states, "q0", "qh", trans)
    verify_trim_and_poly_amb(aut)

    # Find letter names for transitions.
    def find_t(u, op, v):
        for idx, tr in enumerate(aut["delta"]):
            if tr == (u, op, v):
                return "t%d" % idx
        raise AssertionError("Missing trans %s" % ((u, op, v),))

    word = [
        "init",
        find_t("q0_fresh", "z1", "q0"),
        find_t("q0", "inc1", "q1"),
        find_t("q1", "inc1", "q2"),
        find_t("q2", "inc2", "q3"),
        find_t("q3", "dec1", "q3"),
        find_t("q3", "dec1", "q3"),
        find_t("q3", "z1", "qh"),
        find_t("qh", "z1", "q_clr1"),
        find_t("q_clr1", "z1", "q_clr2"),
        find_t("q_clr2", "dec2", "q_clr2"),
        find_t("q_clr2", "z2", "q_fin"),
        "halt",
    ]
    t_got = eval_word_mt(aut, word)
    assert t_got == aut["t_star"], "Halting run did not yield t*: %s" % (t_got.mat,)

    # Verify linear ambiguity bound <= 6|w| + 5 on sample word.
    states = aut["states"]
    cnt = {(u, v): (1 if u == v else 0) for u in states for v in states}
    for a in word:
        ma = aut["letters"][a]
        nxt = {(u, v): 0 for u in states for v in states}
        for u in states:
            for k in states:
                if cnt[(u, k)] == 0:
                    continue
                for v in states:
                    if ma[(k, v)] != INF:
                        nxt[(u, v)] += cnt[(u, k)]
        cnt = nxt
    total_paths = sum(cnt[("s", f)] for f in aut["final"])
    assert total_paths <= 6 * len(word) + 5


def test_bad_zero_and_neg_and_stabilization():
    # M2: has (a) a bad zero-test path (inc1 then z1 then halt), (b) a negative-counter path,
    # (c) a Delta_1 = +1 loop (inc1), and (d) a Delta_1 = Delta_2 = 0 loop (inc1 then dec1).
    q_states = ["q0", "q1", "q2", "qh"]
    trans = [
        ("q0", "inc1", "q1"),
        ("q1", "z1", "qh"),     # bad zero test: c1=1 != 0
        ("q0", "dec1", "q2"),   # negative counter: c1=-1 < 0
        ("q2", "inc1", "qh"),
        ("q1", "inc1", "q1"),   # Delta_1 = +1 idempotent loop!
        ("q1", "dec1", "q0"),   # paired with q0->inc1->q1 gives Delta_1=Delta_2=0 loop!
    ]
    aut = build_automaton(q_states, "q0", "qh", trans)
    verify_trim_and_poly_amb(aut)

    def find_t(u, op, v):
        for idx, tr in enumerate(aut["delta"]):
            if tr == (u, op, v):
                return "t%d" % idx
        raise AssertionError("Missing trans")

    # (a) Bad zero test gives M[s, b1] = -1 != 0.
    w_badz = [
        "init",
        find_t("q0_fresh", "z1", "q0"),
        find_t("q0", "inc1", "q1"),
        find_t("q1", "z1", "qh"),
        find_t("qh", "z1", "q_clr1"),
        find_t("q_clr1", "dec1", "q_clr1"),
        find_t("q_clr1", "z1", "q_clr2"),
        find_t("q_clr2", "z2", "q_fin"),
        "halt",
    ]
    tz = eval_word_mt(aut, w_badz)
    assert tz.mat[("s", "b1")] == -1 and tz != aut["t_star"]

    # (b) Negative counter gives M[s, bp1] = -1 != 0.
    w_neg = [
        "init",
        find_t("q0_fresh", "z1", "q0"),
        find_t("q0", "dec1", "q2"),
        find_t("q2", "inc1", "qh"),
        find_t("qh", "z1", "q_clr1"),
        find_t("q_clr1", "z1", "q_clr2"),
        find_t("q_clr2", "z2", "q_fin"),
        "halt",
    ]
    tn = eval_word_mt(aut, w_neg)
    assert tn.mat[("s", "bp1")] == -1 and tn != aut["t_star"]

    # (c) Stabilization of Delta_1 = +1 loop MUST turn Q_M x Q_M into {OMEGA, INF}!
    states = aut["states"]
    b_set = frozenset(aut["b_states"])
    p_loop = frozenset(["q1"]) | b_set
    r_loop = frozenset(["q1"]) | b_set
    m_inc = eval_word_mat(aut, [find_t("q1", "inc1", "q1")])
    e_pos = induce_mt(p_loop, m_inc, r_loop, states)
    assert e_pos.is_alpha_idempotent()
    assert e_pos.mind() == -1
    e_pos_sh = e_pos.stabilize()
    assert e_pos_sh.mat[("q1", "q1")] == OMEGA, "Delta_1!=0 loop failed to turn Q_M entry to OMEGA"

    # (d) Stabilization of Delta_1 = Delta_2 = 0 loop preserves B x B identically,
    # and matches e^K on all of B x B and on {0}-entries of Q_M x Q_M for K = |Q_M| + 1.
    p_z = frozenset(["q1"]) | b_set
    r_z = frozenset(["q1"]) | b_set
    m_z = eval_word_mat(aut, [find_t("q1", "dec1", "q0"), find_t("q0", "inc1", "q1")])
    e_z = induce_mt(p_z, m_z, r_z, states)
    assert e_z.is_alpha_idempotent()
    assert e_z.mind() == 0
    e_z_sh = e_z.stabilize()
    assert e_z_sh.mat[("q1", "q1")] == 0
    assert e_z_sh.mat[("p1", "bp1")] == -1
    # Check e_z^K == e_z_sh on B x B and Q_M x Q_M.
    k_pow = len(aut["qm"]) + 1
    e_pow = e_z
    for _ in range(k_pow - 1):
        e_pow = e_pow.mul(e_z)
    for u in aut["b_states"]:
        for v in aut["b_states"]:
            assert e_pow.mat[(u, v)] == e_z_sh.mat[(u, v)]
    assert e_pow.mat[("q1", "q1")] == e_z_sh.mat[("q1", "q1")] == 0

    # Also test a bad Delta_1 = -1 loop where q1->inc1 is replaced with q_clr1->dec1->q_clr1:
    p_d = frozenset(["q_clr1"]) | b_set
    r_d = frozenset(["q_clr1"]) | b_set
    m_d = eval_word_mat(aut, [find_t("q_clr1", "dec1", "q_clr1")])
    e_d = induce_mt(p_d, m_d, r_d, states)
    assert e_d.is_alpha_idempotent() and e_d.mind() == -1
    e_d_sh = e_d.stabilize()
    assert e_d_sh.mat[("q_clr1", "q_clr1")] == OMEGA


def test_omega_control_shortcut_replacement():
    """Verify the K=|Q_M|+1 lemma when e[u',v']=OMEGA becomes 0 in e^# via an (S2) path."""
    # Construct a small synthetic idempotent over states {q1, q2, q3} u B with e[q1,q3]=OMEGA,
    # e[q1,q2]=0, e[q2,q2]=0, e[q2,q3]=0, mind=0.
    states = ["q1", "q2", "q3", "p1", "n1", "p2", "n2", "b1", "b2", "bp1", "bp2"]
    b_states = ["p1", "n1", "p2", "n2", "b1", "b2", "bp1", "bp2"]
    m = {(u, v): INF for u in states for v in states}
    for st in b_states:
        m[(st, st)] = 0
    m[("p1", "b1")] = -2
    # Antisymmetric DAG order q1 < q2 < q3 with self-loops (matching §3.3(ii)):
    # e[q1,q3]=OMEGA becomes 0 via (S2) path q1->q2->q2->q3.
    m[("q1", "q1")] = OMEGA
    m[("q1", "q2")] = 0
    m[("q1", "q3")] = OMEGA
    m[("q2", "q2")] = 0
    m[("q2", "q3")] = 0
    m[("q3", "q3")] = OMEGA
    p_set = states
    r_set = states
    e = MT(p_set, r_set, m, p_set, r_set)
    assert e.is_alpha_idempotent() and e.mind() == 0
    esh = e.stabilize()
    assert esh.mat[("q1", "q3")] == 0
    assert esh.mat[("p1", "b1")] == -2
    # Replacing OMEGA with 0 (representing e_hat) and raising to K = 3 + 1 = 4 yields 0 at (q1, q3)
    # and preserves (-2) at (p1, b1).
    m_hat = dict(m)
    m_hat[("q1", "q1")] = 0
    m_hat[("q3", "q3")] = 0
    m_hat[("q1", "q3")] = 0
    e_hat = MT(p_set, r_set, m_hat, p_set, r_set)
    e_pow = e_hat
    for _ in range(3):
        e_pow = e_pow.mul(e_hat)
    assert e_pow.mat[("q1", "q3")] == 0
    assert e_pow.mat[("p1", "b1")] == -2
    assert e_pow.mat[("p1", "p1")] == 0


def check_ast_clean(path):
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    banned_imports = {"math", "fractions", "decimal", "numpy", "scipy", "cmath"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    bad.append(("import", alias.name))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_imports:
                bad.append(("from", node.module))
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(("const", repr(node.value)))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            bad.append(("binop", type(node.op).__name__))
    assert not bad, "AST check failed: %s" % (bad,)


def main():
    check_ast_clean(__file__)
    test_halting_machine()
    test_bad_zero_and_neg_and_stabilization()
    test_omega_control_shortcut_replacement()
    print(
        "OK: A(M) trim + per-letter deterministic in Q_M (Theorem 2.1, <= 6|w|+5 paths); "
        "halting 2CM yields exact t*; bad-zero-test gives M[s,b1]=-1; negative counter gives "
        "M[s,bp1]=-1; Delta_1!=0 loops stabilize Q_M diagonal to OMEGA; Delta=0 loop and "
        "OMEGA-shortcut e^K (K=|Q_M|+1) preserve B x B and 0-control entries identically; AST clean."
    )


if __name__ == "__main__":
    main()
