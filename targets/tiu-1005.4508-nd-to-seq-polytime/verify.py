"""Exact zero-float verifier for Tiu-Gore-Dawson (arXiv:1005.4508) poly-time N -> S translation (E = empty)."""

import random


# --- Term AST (E = empty => syntactic identity = tuple equality) ---
def name(s):
    return ("name", s)


def pub(k):
    return ("pub", k)


def pair(a, b):
    return ("pair", a, b)


def enc(m, k):
    return ("enc", m, k)


def sign(m, k):
    return ("sign", m, k)


def blind(m, r):
    return ("blind", m, r)


def term_size(t):
    tag = t[0]
    if tag == "name":
        return 1
    if tag == "pub":
        return 1 + term_size(t[1])
    return 1 + term_size(t[1]) + term_size(t[2])


def seq_size(gamma, m):
    return sum(term_size(a) for a in gamma) + term_size(m)


# --- Independent soundness checker for N (E = empty) ---
def check_N(node):
    """Returns (gamma_tuple, conclusion_term, n_rules, height, total_sym_size)."""
    rule = node[0]
    if rule == "id":
        _, gamma, m = node
        assert m in gamma
        return gamma, m, 1, 1, seq_size(gamma, m)
    if rule == "eq":
        _, gamma, m, p1 = node
        g1, m1, r1, h1, s1 = check_N(p1)
        assert g1 == gamma and m1 == m
        return gamma, m, 1 + r1, 1 + h1, seq_size(gamma, m) + s1
    if rule in ("p_I", "e_I", "sign_I", "blind_I"):
        _, gamma, m, p1, p2 = node
        op = {"p_I": "pair", "e_I": "enc", "sign_I": "sign", "blind_I": "blind"}[rule]
        g1, m1, r1, h1, s1 = check_N(p1)
        g2, m2, r2, h2, s2 = check_N(p2)
        assert g1 == gamma and g2 == gamma and m == (op, m1, m2)
        return gamma, m, 1 + r1 + r2, 1 + max(h1, h2), seq_size(gamma, m) + s1 + s2
    if rule == "p_EL":
        _, gamma, m, p1 = node
        g1, m1, r1, h1, s1 = check_N(p1)
        assert g1 == gamma and m1[0] == "pair" and m1[1] == m
        return gamma, m, 1 + r1, 1 + h1, seq_size(gamma, m) + s1
    if rule == "p_ER":
        _, gamma, m, p1 = node
        g1, m1, r1, h1, s1 = check_N(p1)
        assert g1 == gamma and m1[0] == "pair" and m1[2] == m
        return gamma, m, 1 + r1, 1 + h1, seq_size(gamma, m) + s1
    if rule == "e_E":
        _, gamma, m, p1, p2 = node
        g1, m1, r1, h1, s1 = check_N(p1)
        g2, m2, r2, h2, s2 = check_N(p2)
        assert g1 == gamma and g2 == gamma and m1 == ("enc", m, m2)
        return gamma, m, 1 + r1 + r2, 1 + max(h1, h2), seq_size(gamma, m) + s1 + s2
    if rule == "sign_E":
        _, gamma, m, p1, p2 = node
        g1, m1, r1, h1, s1 = check_N(p1)
        g2, m2, r2, h2, s2 = check_N(p2)
        assert g1 == gamma and g2 == gamma and m1[0] == "sign" and m1[1] == m and m2 == ("pub", m1[2])
        return gamma, m, 1 + r1 + r2, 1 + max(h1, h2), seq_size(gamma, m) + s1 + s2
    if rule == "blind_E1":
        _, gamma, m, p1, p2 = node
        g1, m1, r1, h1, s1 = check_N(p1)
        g2, m2, r2, h2, s2 = check_N(p2)
        assert g1 == gamma and g2 == gamma and m1 == ("blind", m, m2)
        return gamma, m, 1 + r1 + r2, 1 + max(h1, h2), seq_size(gamma, m) + s1 + s2
    if rule == "blind_E2":
        _, gamma, m, p1, p2 = node
        g1, m1, r1, h1, s1 = check_N(p1)
        g2, m2, r2, h2, s2 = check_N(p2)
        assert g1 == gamma and g2 == gamma
        assert m1[0] == "sign" and m1[1][0] == "blind" and m1[1][2] == m2
        assert m == ("sign", m1[1][1], m1[2])
        return gamma, m, 1 + r1 + r2, 1 + max(h1, h2), seq_size(gamma, m) + s1 + s2
    raise AssertionError(f"Unknown N rule: {rule}")


# --- Independent soundness checker for S (E = empty, Fig. \ref{fig:msg}) ---
def check_S(node):
    """Returns (gamma_tuple, conclusion_term, n_rules, height, max_seq_size, total_sym_size)."""
    rule = node[0]
    if rule == "id":
        _, gamma, m = node
        assert m in gamma
        sz = seq_size(gamma, m)
        return gamma, m, 1, 1, sz, sz
    if rule == "cut":
        _, gamma, t, p1, p2 = node
        g1, m1, r1, h1, mx1, s1 = check_S(p1)
        g2, m2, r2, h2, mx2, s2 = check_S(p2)
        assert g1 == gamma and g2 == gamma + (m1,) and m2 == t
        sz = seq_size(gamma, t)
        return gamma, t, 1 + r1 + r2, 1 + max(h1, h2), max(sz, mx1, mx2), sz + s1 + s2
    if rule in ("p_R", "e_R", "sign_R", "blind_R"):
        _, gamma, m, p1, p2 = node
        op = {"p_R": "pair", "e_R": "enc", "sign_R": "sign", "blind_R": "blind"}[rule]
        g1, m1, r1, h1, mx1, s1 = check_S(p1)
        g2, m2, r2, h2, mx2, s2 = check_S(p2)
        assert g1 == gamma and g2 == gamma and m == (op, m1, m2)
        sz = seq_size(gamma, m)
        return gamma, m, 1 + r1 + r2, 1 + max(h1, h2), max(sz, mx1, mx2), sz + s1 + s2
    if rule == "p_L":
        _, gamma, t, principal, p1 = node
        assert principal in gamma and principal[0] == "pair"
        _, a, b = principal
        g1, m1, r1, h1, mx1, s1 = check_S(p1)
        assert g1 == gamma + (a, b) and m1 == t
        sz = seq_size(gamma, t)
        return gamma, t, 1 + r1, 1 + h1, max(sz, mx1), sz + s1
    if rule == "e_L":
        _, gamma, t, principal, p1, p2 = node
        assert principal in gamma and principal[0] == "enc"
        _, m, k = principal
        g1, m1, r1, h1, mx1, s1 = check_S(p1)
        g2, m2, r2, h2, mx2, s2 = check_S(p2)
        assert g1 == gamma and m1 == k and g2 == gamma + (m, k) and m2 == t
        sz = seq_size(gamma, t)
        return gamma, t, 1 + r1 + r2, 1 + max(h1, h2), max(sz, mx1, mx2), sz + s1 + s2
    if rule == "sign_L":
        _, gamma, t, principal, pubk, p1 = node
        assert principal in gamma and pubk in gamma
        assert principal[0] == "sign" and pubk[0] == "pub" and principal[2] == pubk[1]
        m = principal[1]
        g1, m1, r1, h1, mx1, s1 = check_S(p1)
        assert g1 == gamma + (m,) and m1 == t
        sz = seq_size(gamma, t)
        return gamma, t, 1 + r1, 1 + h1, max(sz, mx1), sz + s1
    if rule == "blind_L1":
        _, gamma, t, principal, p1, p2 = node
        assert principal in gamma and principal[0] == "blind"
        _, m, k = principal
        g1, m1, r1, h1, mx1, s1 = check_S(p1)
        g2, m2, r2, h2, mx2, s2 = check_S(p2)
        assert g1 == gamma and m1 == k and g2 == gamma + (m, k) and m2 == t
        sz = seq_size(gamma, t)
        return gamma, t, 1 + r1 + r2, 1 + max(h1, h2), max(sz, mx1, mx2), sz + s1 + s2
    if rule == "blind_L2":
        _, gamma, t, principal, p1, p2 = node
        assert principal in gamma and principal[0] == "sign" and principal[1][0] == "blind"
        _, bl, k = principal
        _, m, r = bl
        g1, m1, r1, h1, mx1, s1 = check_S(p1)
        g2, m2, r2, h2, mx2, s2 = check_S(p2)
        assert g1 == gamma and m1 == r and g2 == gamma + (("sign", m, k), r) and m2 == t
        sz = seq_size(gamma, t)
        return gamma, t, 1 + r1 + r2, 1 + max(h1, h2), max(sz, mx1, mx2), sz + s1 + s2
    raise AssertionError(f"Unknown S rule: {rule}")


# --- Theorem 1: Single-pass top-down inductive translation (exact match to lm:nd-to-seq) ---
def translate_inductive(node, extra=()):
    rule = node[0]
    gamma0 = node[1]
    m_u = node[2]
    gamma = gamma0 + extra
    if rule == "id":
        return ("id", gamma, m_u)
    if rule == "eq":
        return translate_inductive(node[3], extra)
    if rule in ("p_I", "e_I", "sign_I", "blind_I"):
        rop = {"p_I": "p_R", "e_I": "e_R", "sign_I": "sign_R", "blind_I": "blind_R"}[rule]
        return (rop, gamma, m_u, translate_inductive(node[3], extra), translate_inductive(node[4], extra))
    if rule in ("p_EL", "p_ER"):
        p1 = translate_inductive(node[3], extra)
        princ = node[3][2]
        _, a, b = princ
        g1 = gamma + (princ,)
        p3 = ("p_L", g1, m_u, princ, ("id", g1 + (a, b), m_u))
        return ("cut", gamma, m_u, p1, p3)
    if rule == "e_E":
        u1, u2 = node[3], node[4]
        princ = u1[2]
        _, m, k = princ
        p1 = translate_inductive(u1, extra)
        p2 = translate_inductive(u2, extra + (princ,))
        g2 = gamma + (princ, k)
        p3 = ("e_L", g2, m, princ, ("id", g2, k), ("id", g2 + (m, k), m))
        return ("cut", gamma, m, p1, ("cut", gamma + (princ,), m, p2, p3))
    if rule == "sign_E":
        u1, u2 = node[3], node[4]
        princ = u1[2]
        pubk = u2[2]
        p1 = translate_inductive(u1, extra)
        p2 = translate_inductive(u2, extra + (princ,))
        g2 = gamma + (princ, pubk)
        p3 = ("sign_L", g2, m_u, princ, pubk, ("id", g2 + (m_u,), m_u))
        return ("cut", gamma, m_u, p1, ("cut", gamma + (princ,), m_u, p2, p3))
    if rule == "blind_E1":
        u1, u2 = node[3], node[4]
        princ = u1[2]
        _, m, k = princ
        p1 = translate_inductive(u1, extra)
        p2 = translate_inductive(u2, extra + (princ,))
        g2 = gamma + (princ, k)
        p3 = ("blind_L1", g2, m, princ, ("id", g2, k), ("id", g2 + (m, k), m))
        return ("cut", gamma, m, p1, ("cut", gamma + (princ,), m, p2, p3))
    if rule == "blind_E2":
        u1, u2 = node[3], node[4]
        princ = u1[2]
        r = u2[2]
        p1 = translate_inductive(u1, extra)
        p2 = translate_inductive(u2, extra + (princ,))
        g1 = gamma + (princ,)
        p3 = ("blind_L2", g1, m_u, princ, p2, ("id", g1 + (m_u, r), m_u))
        return ("cut", gamma, m_u, p1, p3)
    raise AssertionError(rule)


# --- Theorem 2: Topological-cut translation for proof DAGs (handles arbitrary sharing!) ---
def translate_dag_cut(gamma0, nodes):
    """nodes: list of (rule, m_i, *prem_indices) in topological order; last node is root."""
    N = len(nodes)
    assert N >= 1
    sigmas = []
    gamma_i = gamma0
    for i, nd in enumerate(nodes):
        rule = nd[0]
        m_i = nd[1]
        if rule == "id":
            assert m_i in gamma0
            sig = ("id", gamma_i, m_i)
        elif rule == "eq":
            a = nd[2]
            assert a < i and nodes[a][1] == m_i
            sig = ("id", gamma_i, m_i)
        elif rule in ("p_I", "e_I", "sign_I", "blind_I"):
            a, b = nd[2], nd[3]
            assert a < i and b < i
            rop = {"p_I": "p_R", "e_I": "e_R", "sign_I": "sign_R", "blind_I": "blind_R"}[rule]
            sig = (rop, gamma_i, m_i, ("id", gamma_i, nodes[a][1]), ("id", gamma_i, nodes[b][1]))
        elif rule in ("p_EL", "p_ER"):
            a = nd[2]
            assert a < i
            princ = nodes[a][1]
            _, x, y = princ
            sig = ("p_L", gamma_i, m_i, princ, ("id", gamma_i + (x, y), m_i))
        elif rule == "e_E":
            a, b = nd[2], nd[3]
            assert a < i and b < i
            princ = nodes[a][1]
            k = nodes[b][1]
            sig = ("e_L", gamma_i, m_i, princ, ("id", gamma_i, k), ("id", gamma_i + (m_i, k), m_i))
        elif rule == "sign_E":
            a, b = nd[2], nd[3]
            assert a < i and b < i
            princ = nodes[a][1]
            pubk = nodes[b][1]
            sig = ("sign_L", gamma_i, m_i, princ, pubk, ("id", gamma_i + (m_i,), m_i))
        elif rule == "blind_E1":
            a, b = nd[2], nd[3]
            assert a < i and b < i
            princ = nodes[a][1]
            k = nodes[b][1]
            sig = ("blind_L1", gamma_i, m_i, princ, ("id", gamma_i, k), ("id", gamma_i + (m_i, k), m_i))
        elif rule == "blind_E2":
            a, b = nd[2], nd[3]
            assert a < i and b < i
            princ = nodes[a][1]
            r = nodes[b][1]
            sig = ("blind_L2", gamma_i, m_i, princ, ("id", gamma_i, r), ("id", gamma_i + (m_i, r), m_i))
        else:
            raise AssertionError(rule)
        sigmas.append((gamma_i, sig))
        gamma_i = gamma_i + (m_i,)

    target = nodes[-1][1]
    acc = sigmas[-1][1]
    for i in range(N - 2, -1, -1):
        g_i, sig_i = sigmas[i]
        acc = ("cut", g_i, target, sig_i, acc)
    return acc


def tree_to_dag(node):
    """Flatten a proof tree to a deduplicated topological DAG."""
    seen = {}
    nodes = []

    def visit(nd):
        key = nd
        if key in seen:
            return seen[key]
        rule = nd[0]
        m = nd[2]
        if rule == "id":
            idx = len(nodes)
            nodes.append(("id", m))
        elif rule in ("eq", "p_EL", "p_ER"):
            a = visit(nd[3])
            idx = len(nodes)
            nodes.append((rule, m, a))
        else:
            a = visit(nd[3])
            b = visit(nd[4])
            idx = len(nodes)
            nodes.append((rule, m, a, b))
        seen[key] = idx
        return idx

    visit(node)
    return node[1], nodes


def verify_both(pi, label):
    g0, m0, nr, ht, sym = check_N(pi)
    # Theorem 1
    sp = translate_inductive(pi)
    sg, sm, snr, sht, smx, ssym = check_S(sp)
    assert sg == g0 and sm == m0
    assert snr <= 5 * nr, (label, snr, nr)
    assert sht <= 3 * ht, (label, sht, ht)
    assert smx <= 3 * sym, (label, smx, sym)
    assert ssym <= 15 * nr * sym, (label, ssym, nr, sym)
    # Theorem 2
    g_dag, dag_nodes = tree_to_dag(pi)
    sp2 = translate_dag_cut(g_dag, dag_nodes)
    sg2, sm2, snr2, _, _, _ = check_S(sp2)
    assert sg2 == g0 and sm2 == m0
    assert snr2 <= 4 * len(dag_nodes) - 1


def build_all_rules_example():
    a, b, k, r, c = name("a"), name("b"), name("k"), name("r"), name("c")
    p_ab = pair(a, b)
    e_ak = enc(a, k)
    s_bk = sign(b, k)
    bl_cr = blind(c, r)
    sb_crk = sign(bl_cr, k)
    gamma = (p_ab, e_ak, s_bk, pub(k), bl_cr, sb_crk, k, r)

    d_a = ("p_EL", gamma, a, ("id", gamma, p_ab))
    d_b = ("p_ER", gamma, b, ("id", gamma, p_ab))
    d_k = ("id", gamma, k)
    d_r = ("id", gamma, r)
    d_a2 = ("e_E", gamma, a, ("id", gamma, e_ak), d_k)
    d_b2 = ("sign_E", gamma, b, ("id", gamma, s_bk), ("id", gamma, pub(k)))
    d_c = ("blind_E1", gamma, c, ("id", gamma, bl_cr), d_r)
    d_sc = ("blind_E2", gamma, sign(c, k), ("id", gamma, sb_crk), d_r)
    d_eq = ("eq", gamma, sign(c, k), d_sc)
    d_p = ("p_I", gamma, pair(a, b), d_a2, d_b2)
    d_e = ("e_I", gamma, enc(pair(a, b), c), d_p, d_c)
    d_bl = ("blind_I", gamma, blind(enc(pair(a, b), c), r), d_e, d_r)
    d_s = ("sign_I", gamma, sign(blind(enc(pair(a, b), c), r), sign(c, k)), d_bl, d_eq)
    return d_s


def build_nested_elim_ladder(depth):
    # Chain of nested e_E / sign_E / blind_E2 forcing deep weakening
    a, k, r = name("a"), name("k"), name("r")
    cur_m = a
    gamma = [k, r, pub(k)]
    # Build bottom-up: derive cur_m from gamma via a sequence of nested encryptions/signs
    derives = []
    # First build a base proof of k (used repeatedly as keys)
    for i in range(depth):
        tag = i % 3
        if tag == 0:
            nxt = enc(cur_m, k)
            derives.append(("e_E", nxt, k, cur_m))
        elif tag == 1:
            nxt = sign(cur_m, k)
            derives.append(("sign_E", nxt, pub(k), cur_m))
        else:
            nxt = sign(blind(cur_m, r), k)
            derives.append(("blind_E2", nxt, r, sign(cur_m, k)))
            cur_m = sign(cur_m, k)
            continue
        cur_m = nxt
    # Store the outermost term in gamma; unwrap in reverse!
    gamma_t = tuple(gamma + [derives[-1][1]])
    # Build derivation from outermost down
    p = ("id", gamma_t, derives[-1][1])
    for i in range(depth - 1, -1, -1):
        kind, outer, key, inner = derives[i]
        if kind == "e_E":
            p = ("e_E", gamma_t, inner, p, ("id", gamma_t, key))
        elif kind == "sign_E":
            p = ("sign_E", gamma_t, inner, p, ("id", gamma_t, key))
        else:
            p = ("blind_E2", gamma_t, inner, p, ("id", gamma_t, key))
    return p


def random_derivation_test(trials=200):
    rng = random.Random(2026)
    base_names = [name("a"), name("b"), name("c"), name("k"), name("r")]
    for t in range(trials):
        gamma = tuple(base_names + [pub(name("k")), pub(name("r"))])
        pool = [("id", gamma, x) for x in gamma]
        for _ in range(rng.randint(4, 14)):
            choice = rng.choice(["p_I", "e_I", "sign_I", "blind_I", "p_EL", "p_ER", "e_E", "sign_E", "blind_E1", "blind_E2", "eq"])
            p1 = rng.choice(pool)
            p2 = rng.choice(pool)
            m1, m2 = p1[2], p2[2]
            if choice in ("p_I", "e_I", "sign_I", "blind_I"):
                op = {"p_I": "pair", "e_I": "enc", "sign_I": "sign", "blind_I": "blind"}[choice]
                pool.append((choice, gamma, (op, m1, m2), p1, p2))
            elif choice == "eq":
                pool.append(("eq", gamma, m1, p1))
            elif choice == "p_EL":
                cands = [p for p in pool if p[2][0] == "pair"]
                if cands:
                    q = rng.choice(cands)
                    pool.append(("p_EL", gamma, q[2][1], q))
            elif choice == "p_ER":
                cands = [p for p in pool if p[2][0] == "pair"]
                if cands:
                    q = rng.choice(cands)
                    pool.append(("p_ER", gamma, q[2][2], q))
            elif choice == "e_E":
                cands = [(p, q) for p in pool if p[2][0] == "enc" for q in pool if q[2] == p[2][2]]
                if cands:
                    p, q = rng.choice(cands)
                    pool.append(("e_E", gamma, p[2][1], p, q))
            elif choice == "sign_E":
                cands = [(p, q) for p in pool if p[2][0] == "sign" for q in pool if q[2] == ("pub", p[2][2])]
                if cands:
                    p, q = rng.choice(cands)
                    pool.append(("sign_E", gamma, p[2][1], p, q))
            elif choice == "blind_E1":
                cands = [(p, q) for p in pool if p[2][0] == "blind" for q in pool if q[2] == p[2][2]]
                if cands:
                    p, q = rng.choice(cands)
                    pool.append(("blind_E1", gamma, p[2][1], p, q))
            elif choice == "blind_E2":
                cands = [
                    (p, q)
                    for p in pool
                    if p[2][0] == "sign" and p[2][1][0] == "blind"
                    for q in pool
                    if q[2] == p[2][1][2]
                ]
                if cands:
                    p, q = rng.choice(cands)
                    pool.append(("blind_E2", gamma, ("sign", p[2][1][1], p[2][2]), p, q))
        verify_both(pool[-1], f"rand_{t}")
    print(f"PASS: {trials} random N-derivations passed both Theorem 1 and Theorem 2 bounds")


def verify_exponential_dag():
    # Proof DAG with 2^8 tree unfolding, only 9 DAG nodes!
    a = name("a")
    gamma0 = (a,)
    nodes = [("id", a)]
    cur = a
    for i in range(8):
        nxt = pair(cur, cur)
        nodes.append(("p_I", nxt, i, i))
        cur = nxt
    sp = translate_dag_cut(gamma0, nodes)
    sg, sm, snr, _, _, _ = check_S(sp)
    assert sg == gamma0 and sm == cur and snr <= 4 * len(nodes) - 1
    print(f"PASS: exponential-unfolding proof DAG (depth=8, {len(nodes)} DAG nodes -> {snr} S rules <= {4 * len(nodes) - 1})")


def main():
    verify_both(build_all_rules_example(), "all_rules")
    print("PASS: all-rules hand-crafted proof passed Theorem 1 & Theorem 2")
    a, k, r = name("a"), name("k"), name("r")
    t = a
    for i in range(10):
        if i % 2 == 0:
            t = enc(t, k)
        else:
            t = sign(t, k)
    g = (t, k, pub(k), r)
    p = ("id", g, t)
    for i in range(9, -1, -1):
        if i % 2 == 0:
            p = ("e_E", g, p[2][1], p, ("id", g, k))
        else:
            p = ("sign_E", g, p[2][1], p, ("id", g, pub(k)))
    verify_both(p, "ladder_10")
    # Also verify blind_E2 chain of depth 6
    b = sign(blind(blind(a, r), r), k)
    g2 = (b, r, pub(k))
    p2 = ("id", g2, b)
    p2 = ("blind_E2", g2, sign(blind(a, r), k), p2, ("id", g2, r))
    p2 = ("blind_E2", g2, sign(a, k), p2, ("id", g2, r))
    p2 = ("sign_E", g2, a, p2, ("id", g2, pub(k)))
    verify_both(p2, "blind_chain")
    print("PASS: nested elim ladders (e_E/sign_E depth 10 + blind_E2 chain) passed")
    random_derivation_test(200)
    verify_exponential_dag()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
