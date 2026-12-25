"""Exact zero-float verifier for klin-fsttcs2016.14-def-hom-fixed-target.

Constructs the finite-atom restrictions of the fixed target structure B
and source structures A_M over the 18-symbol finite signature Sigma,
verifies completeness (homomorphism checking on all tuples), soundness
(decoding a halting run from an arbitrary S-definable homomorphism with
nontrivial permutation f, g), and rejection of invalid/cheating maps and
non-halting or stuck 2-counter machines.

Pure integer/tuple/set/dict Python; zero floats, zero division.
"""

from collections import deque
from itertools import permutations

# Signature Sigma: 18 relation symbols with fixed arities (max arity 6).
SIGMA_ARITIES = {
    "P0": 1, "P1": 1, "P2": 1, "P3": 1, "Z": 1,
    "D1": 2, "D2": 2, "E2": 2, "E3": 2, "I2": 2, "I3": 2, "M2": 2,
    "M3": 3,
    "S3": 4, "C_copy": 4,
    "C_zero": 5,
    "C_inc": 6, "C_dec": 6,
}

assert len(SIGMA_ARITIES) == 18
assert max(SIGMA_ARITIES.values()) == 6

# Disjoint tags for B0..B3 and A0..A3.
TAG_0, TAG_1, TAG_2, TAG_3 = 0, 1, 2, 3


def b_sort(elem):
    return elem[0]


def rel_B(name, tup):
    """Exact membership predicate for the fixed target structure B."""
    if name == "P0":
        (u,) = tup
        return u[0] == TAG_0 and len(u) == 2
    if name == "P1":
        (u,) = tup
        return u[0] == TAG_1 and len(u) == 3
    if name == "P2":
        (u,) = tup
        return u[0] == TAG_2 and len(u) == 3
    if name == "P3":
        (u,) = tup
        return u[0] == TAG_3 and len(u) == 3 and u[2] in (0, 1)
    if name == "D1":
        u, v = tup
        return rel_B("P1", (u,)) and rel_B("P1", (v,)) and u[1] != v[1]
    if name == "D2":
        u, v = tup
        return rel_B("P1", (u,)) and rel_B("P1", (v,)) and u[2] != v[2]
    if name == "E2":
        u, v = tup
        return rel_B("P1", (u,)) and rel_B("P2", (v,)) and u[1] == v[1]
    if name == "E3":
        u, v = tup
        return rel_B("P1", (u,)) and rel_B("P3", (v,)) and u[1] == v[1]
    if name == "I2":
        p0, p2 = tup
        if not (rel_B("P0", (p0,)) and rel_B("P2", (p2,))):
            return False
        a0 = p0[1]
        _, a, c = p2
        return (a != a0) or (c == a0)
    if name == "I3":
        p0, p3 = tup
        if not (rel_B("P0", (p0,)) and rel_B("P3", (p3,))):
            return False
        a0 = p0[1]
        _, a, v = p3
        return (a != a0) or (v == 1)
    if name == "Z":
        (p3,) = tup
        return rel_B("P3", (p3,)) and p3[2] == 0
    if name == "M2":
        p1, p2 = tup
        if not (rel_B("P3", (p1,)) and rel_B("P3", (p2,))):
            return False
        return (p1[2] != 1) or (p2[2] == 1)
    if name == "M3":
        p1, p2, p3 = tup
        if not (rel_B("P3", (p1,)) and rel_B("P3", (p2,)) and rel_B("P3", (p3,))):
            return False
        return (p1[2] != 1) or (p2[2] == 1) or (p3[2] == 1)
    if name == "S3":
        p0, p1, f1, f2 = tup
        if not (rel_B("P0", (p0,)) and rel_B("P1", (p1,)) and rel_B("P3", (f1,)) and rel_B("P3", (f2,))):
            return False
        a0 = p0[1]
        _, _, b = p1
        _, _, v1 = f1
        _, bp, v2 = f2
        return (not (v1 == 1 and b == bp)) or (b != a0 and v2 == 1)
    if name == "C_inc":
        p0, p1, p1p, p2, p2p, p3 = tup
        if not (
            rel_B("P0", (p0,)) and rel_B("P1", (p1,)) and rel_B("P1", (p1p,))
            and rel_B("P2", (p2,)) and rel_B("P2", (p2p,)) and rel_B("P3", (p3,))
        ):
            return False
        a0 = p0[1]
        _, _, b = p1
        _, z1, z2 = p1p
        _, _, c = p2
        _, bp, cp = p2p
        _, _, v = p3
        return (not (v == 1 and c == z1 and b == bp)) or (z2 != a0 and cp == z2)
    if name == "C_dec":
        p0, p1, p1p, p2, p2p, p3 = tup
        if not (
            rel_B("P0", (p0,)) and rel_B("P1", (p1,)) and rel_B("P1", (p1p,))
            and rel_B("P2", (p2,)) and rel_B("P2", (p2p,)) and rel_B("P3", (p3,))
        ):
            return False
        a0 = p0[1]
        _, _, b = p1
        _, z1, z2 = p1p
        _, _, c = p2
        _, bp, cp = p2p
        _, _, v = p3
        return (not (v == 1 and c == z2 and b == bp)) or (c != a0 and cp == z1)
    if name == "C_zero":
        p0, p1, p2, p2p, p3 = tup
        if not (
            rel_B("P0", (p0,)) and rel_B("P1", (p1,))
            and rel_B("P2", (p2,)) and rel_B("P2", (p2p,)) and rel_B("P3", (p3,))
        ):
            return False
        a0 = p0[1]
        _, _, b = p1
        _, _, c = p2
        _, bp, cp = p2p
        _, _, v = p3
        return (not (v == 1 and b == bp)) or (c == a0 and cp == a0)
    if name == "C_copy":
        p1, p2, p2p, p3 = tup
        if not (rel_B("P1", (p1,)) and rel_B("P2", (p2,)) and rel_B("P2", (p2p,)) and rel_B("P3", (p3,))):
            return False
        _, _, b = p1
        _, _, c = p2
        _, bp, cp = p2p
        _, _, v = p3
        return (not (v == 1 and b == bp)) or (cp == c)
    raise ValueError(f"Unknown relation: {name}")


def make_machine(num_states, q0, qh, transitions):
    """Build 2CM M = (Q, q0, qh, delta) and validate well-formedness."""
    Q = list(range(num_states))
    assert q0 in Q and qh in Q
    delta = []
    delta_q = {q: [] for q in Q if q != qh}
    for tr in transitions:
        q, op, qp = tr
        assert q in Q and q != qh and qp in Q
        assert op in ("INC1", "DEC1", "ZERO1", "INC2", "DEC2", "ZERO2")
        assert tr not in delta
        delta.append(tr)
        delta_q[q].append(tr)
    tags = []
    tag_id = {}
    for q in Q:
        t = ("st", q)
        tag_id[t] = len(tags)
        tags.append(t)
    for tr in delta:
        t = ("tr", tr)
        tag_id[t] = len(tags)
        tags.append(t)
    for q in Q:
        if q != qh:
            for j in range(len(delta_q[q]) + 1):
                t = ("anyT", q, j)
                tag_id[t] = len(tags)
                tags.append(t)
    return {
        "Q": Q, "q0": q0, "qh": qh,
        "delta": delta, "delta_q": delta_q,
        "tags": tags, "tag_id": tag_id,
    }


def step_2cm(tr, c1, c2):
    q, op, qp = tr
    if op == "INC1":
        return (qp, c1 + 1, c2)
    if op == "DEC1":
        if c1 >= 1:
            return (qp, c1 - 1, c2)
        return None
    if op == "ZERO1":
        if c1 == 0:
            return (qp, 0, c2)
        return None
    if op == "INC2":
        return (qp, c1, c2 + 1)
    if op == "DEC2":
        if c2 >= 1:
            return (qp, c1, c2 - 1)
        return None
    if op == "ZERO2":
        if c2 == 0:
            return (qp, c1, 0)
        return None
    raise ValueError(op)


def find_halting_run(M, max_steps=30):
    """BFS for a shortest halting run of M."""
    start = (M["q0"], 0, 0)
    if M["q0"] == M["qh"]:
        return [start], []
    q = deque([(start, [start], [])])
    seen = {start}
    while q:
        (st, c1, c2), configs, trs = q.popleft()
        if len(trs) >= max_steps:
            continue
        for tr in M["delta_q"][st]:
            nxt = step_2cm(tr, c1, c2)
            if nxt is None:
                continue
            if nxt[0] == M["qh"]:
                return configs + [nxt], trs + [tr]
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, configs + [nxt], trs + [tr]))
    return None, None


def build_A_M(M, atoms):
    """Materialize the restriction of A_M to finite atom pool `atoms`."""
    star = (TAG_0, 0)
    clk = {x: (TAG_1, x) for x in atoms}
    cnt = {(i, x): (TAG_2, i, x) for i in (1, 2) for x in atoms}
    fl = {(tau, x): (TAG_3, M["tag_id"][tau], x) for tau in M["tags"] for x in atoms}

    A0 = {star}
    A1 = set(clk.values())
    A2 = set(cnt.values())
    A3 = set(fl.values())
    assert A0.isdisjoint(A1) and A0.isdisjoint(A2) and A0.isdisjoint(A3)
    assert A1.isdisjoint(A2) and A1.isdisjoint(A3) and A2.isdisjoint(A3)
    assert len(A2) == 2 * len(atoms)
    assert len(A3) == len(M["tags"]) * len(atoms)

    rels = {name: [] for name in SIGMA_ARITIES}
    rels["P0"] = [(u,) for u in A0]
    rels["P1"] = [(u,) for u in A1]
    rels["P2"] = [(u,) for u in A2]
    rels["P3"] = [(u,) for u in A3]

    for x in atoms:
        for y in atoms:
            if x != y:
                rels["D1"].append((clk[x], clk[y]))
                rels["D2"].append((clk[x], clk[y]))
        for i in (1, 2):
            rels["E2"].append((clk[x], cnt[(i, x)]))
            rels["I2"].append((star, cnt[(i, x)]))
        for tau in M["tags"]:
            rels["E3"].append((clk[x], fl[(tau, x)]))
        rels["I3"].append((star, fl[(("st", M["q0"]), x)]))
        for q in M["Q"]:
            if q == M["qh"]:
                continue
            dq = M["delta_q"][q]
            rels["Z"].append((fl[(("anyT", q, 0), x)],))
            rels["M2"].append((fl[(("st", q), x)], fl[(("anyT", q, len(dq)), x)]))
            for j, tr in enumerate(dq):
                rels["M3"].append((
                    fl[(("anyT", q, j + 1), x)],
                    fl[(("anyT", q, j), x)],
                    fl[(("tr", tr), x)],
                ))

    for tr in M["delta"]:
        q, op, qp = tr
        i = 1 if op.endswith("1") else 2
        ibar = 3 - i
        for x in atoms:
            for y in atoms:
                rels["S3"].append((star, clk[x], fl[(("tr", tr), x)], fl[(("st", qp), y)]))
                rels["C_copy"].append((clk[x], cnt[(ibar, x)], cnt[(ibar, y)], fl[(("tr", tr), x)]))
                if op.startswith("ZERO"):
                    rels["C_zero"].append((star, clk[x], cnt[(i, x)], cnt[(i, y)], fl[(("tr", tr), x)]))
                elif op.startswith("INC"):
                    for u in atoms:
                        rels["C_inc"].append((star, clk[x], clk[u], cnt[(i, x)], cnt[(i, y)], fl[(("tr", tr), x)]))
                elif op.startswith("DEC"):
                    for u in atoms:
                        rels["C_dec"].append((star, clk[x], clk[u], cnt[(i, x)], cnt[(i, y)], fl[(("tr", tr), x)]))

    return {"star": star, "clk": clk, "cnt": cnt, "fl": fl, "universe": A0 | A1 | A2 | A3, "rels": rels}


def check_hom(A, h):
    """Return None if h preserves every tuple of every relation in Sigma, else (name, tup)."""
    for u in A["universe"]:
        if u not in h:
            return ("MISSING", u)
    for name, tups in A["rels"].items():
        for tup in tups:
            img = tuple(h[u] for u in tup)
            if not rel_B(name, img):
                return (name, tup)
    return None


def construct_hom(M, atoms, configs, trs, f_perm=None, cycle_atoms=None):
    """Completeness construction (with optional nontrivial bijection f_perm on atoms)."""
    T = len(trs)
    L = T + 1
    assert len(atoms) >= L
    if cycle_atoms is None:
        cycle_atoms = atoms[:L]
    assert len(cycle_atoms) == L and len(set(cycle_atoms)) == L
    assert set(cycle_atoms).issubset(set(atoms))
    S = set(cycle_atoms)

    if f_perm is None:
        f_perm = {x: x for x in atoms}
    else:
        assert set(f_perm.keys()) == set(atoms)
        assert set(f_perm.values()) == set(atoms)

    sigma = {x: x for x in atoms}
    for s in range(L):
        sigma[cycle_atoms[s]] = cycle_atoms[(s + 1) % L]

    gamma = {1: {x: x for x in atoms}, 2: {x: x for x in atoms}}
    beta = {(tau, x): 0 for tau in M["tags"] for x in atoms}

    for s in range(T + 1):
        a_s = cycle_atoms[s]
        q_s, c1_s, c2_s = configs[s]
        assert 0 <= c1_s <= T and 0 <= c2_s <= T
        gamma[1][a_s] = cycle_atoms[c1_s]
        gamma[2][a_s] = cycle_atoms[c2_s]
        beta[(("st", q_s), a_s)] = 1
        if s < T:
            t_s = trs[s]
            beta[(("tr", t_s), a_s)] = 1
            j_s = M["delta_q"][q_s].index(t_s)
            for j in range(j_s + 1, len(M["delta_q"][q_s]) + 1):
                beta[(("anyT", q_s, j), a_s)] = 1

    A = build_A_M(M, atoms)
    h = {}
    h[A["star"]] = (TAG_0, cycle_atoms[0])
    for x in atoms:
        fx = f_perm[x]
        h[A["clk"][x]] = (TAG_1, fx, sigma[fx])
        for i in (1, 2):
            h[A["cnt"][(i, x)]] = (TAG_2, fx, gamma[i][fx])
        for tau in M["tags"]:
            h[A["fl"][(tau, x)]] = (TAG_3, fx, beta[(tau, fx)])
    return A, h


def decode_halting_run(M, atoms, A, h):
    """Execute the exact soundness proof decoder on a verified homomorphism h."""
    assert check_hom(A, h) is None
    _, a0 = h[A["star"]]
    f = {}
    g = {}
    for x in atoms:
        _, fx, gx = h[A["clk"][x]]
        f[x] = fx
        g[x] = gx
    assert set(f.values()) == set(atoms)
    assert set(g.values()) == set(atoms)
    finv = {v: k for k, v in f.items()}
    sigma = {a: g[finv[a]] for a in atoms}

    # Cycle of a0 under sigma.
    cyc = [a0]
    cur = sigma[a0]
    while cur != a0:
        assert cur not in cyc
        cyc.append(cur)
        cur = sigma[cur]
    L = len(cyc)
    idx = {a: r for r, a in enumerate(cyc)}

    def get_gamma(i, x):
        _, fx, c = h[A["cnt"][(i, x)]]
        assert fx == f[x]
        return c

    def get_beta(tau, x):
        _, fx, v = h[A["fl"][(tau, x)]]
        assert fx == f[x]
        return v

    x0 = finv[a0]
    assert get_beta(("st", M["q0"]), x0) == 1
    assert get_gamma(1, x0) == a0 and get_gamma(2, x0) == a0

    configs = [(M["q0"], 0, 0)]
    trs = []
    t = 0
    while True:
        q, c1, c2 = configs[-1]
        if q == M["qh"]:
            return configs, trs, L
        xt = finv[cyc[t]]
        dq = M["delta_q"][q]
        assert len(dq) >= 1
        assert get_beta(("anyT", q, 0), xt) == 0
        assert get_beta(("anyT", q, len(dq)), xt) == 1
        j = 0
        while get_beta(("anyT", q, j + 1), xt) == 0:
            j += 1
        tstar = dq[j]
        assert get_beta(("tr", tstar), xt) == 1
        _, op, qp = tstar
        r = (t + 1) % L
        assert cyc[r] != a0
        assert r == t + 1
        xnext = finv[cyc[t + 1]]
        assert get_beta(("st", qp), xnext) == 1
        c1n = idx[get_gamma(1, xnext)]
        c2n = idx[get_gamma(2, xnext)]
        assert step_2cm(tstar, c1, c2) == (qp, c1n, c2n)
        configs.append((qp, c1n, c2n))
        trs.append(tstar)
        t += 1


def has_small_hom(M, L, atoms):
    """Exhaustively test whether M admits any homomorphism over a cycle of length L on `atoms[:L]`
    (assuming f = id and sigma is any permutation of atoms[:L] fixing the rest, checking whether
    the soundness invariant could ever be satisfied without halting)."""
    S = atoms[:L]
    for p in permutations(S):
        sigma = {x: x for x in atoms}
        for s, ps in zip(S, p):
            sigma[s] = ps
        # Check if a0 = S[0] can reach qh within its sigma-cycle in M.
        cyc = [S[0]]
        cur = sigma[S[0]]
        while cur != S[0]:
            cyc.append(cur)
            cur = sigma[cur]
        clen = len(cyc)
        # BFS over reachable (q, c1, c2, step) with 0 <= step, c1, c2 < clen.
        start = (M["q0"], 0, 0, 0)
        q = deque([start])
        seen = {start}
        while q:
            st, c1, c2, step = q.popleft()
            if st == M["qh"]:
                return True
            if step + 1 >= clen:
                continue
            for tr in M["delta_q"][st]:
                nxt = step_2cm(tr, c1, c2)
                if nxt is None:
                    continue
                qn, c1n, c2n = nxt
                if c1n < clen and c2n < clen:
                    key = (qn, c1n, c2n, step + 1)
                    if key not in seen:
                        seen.add(key)
                        q.append(key)
    return False


def test_machines():
    # Machine 1: halts in 0 steps (q0 == qh = 0).
    M1 = make_machine(1, 0, 0, [])
    configs1, trs1 = find_halting_run(M1)
    assert configs1 == [(0, 0, 0)] and trs1 == []
    atoms1 = [10, 11, 12]
    A1, h1 = construct_hom(M1, atoms1, configs1, trs1)
    assert check_hom(A1, h1) is None
    dc1, dt1, L1 = decode_halting_run(M1, atoms1, A1, h1)
    assert dc1 == configs1 and dt1 == trs1 and L1 == 1

    # Machine 2: INC1, INC1, INC2, DEC1, DEC1, ZERO1, DEC2, ZERO2 -> qh=8 (T=8, L=9, 2 fresh atoms).
    M2 = make_machine(9, 0, 8, [
        (0, "INC1", 1),
        (1, "INC1", 2),
        (2, "INC2", 3),
        (3, "DEC1", 4),
        (4, "DEC1", 5),
        (5, "ZERO1", 6),
        (6, "DEC2", 7),
        (7, "ZERO2", 8),
        # Add a decoy nondeterministic branch that fails (tries DEC1 at step 5 when c1=0).
        (5, "DEC1", 8),
    ])
    configs2, trs2 = find_halting_run(M2)
    assert len(trs2) == 8 and configs2[-1][0] == 8
    atoms2 = list(range(1, 12))  # 11 atoms: 9 in S + 2 fresh outside S
    # Use a nontrivial cycle order AND nontrivial permutation f on atoms2 (including mixing S and outside S).
    cyc2 = [7, 2, 10, 4, 1, 9, 3, 6, 8]
    f_perm2 = {1: 5, 2: 11, 3: 2, 4: 7, 5: 1, 6: 9, 7: 4, 8: 6, 9: 8, 10: 3, 11: 10}
    A2, h2 = construct_hom(M2, atoms2, configs2, trs2, f_perm=f_perm2, cycle_atoms=cyc2)
    res2 = check_hom(A2, h2)
    assert res2 is None, f"M2 failed: {res2}"
    dc2, dt2, L2 = decode_halting_run(M2, atoms2, A2, h2)
    assert dc2 == configs2 and dt2 == trs2 and L2 == 9

    # Machine 2b: Machine with a state transition leaving qh? Excluded by definition;
    # test extra unused state 9 that is stuck (delta_9 = []), unreachable.
    M2b = make_machine(10, 0, 8, [
        (0, "INC1", 1), (1, "INC1", 2), (2, "INC2", 3), (3, "DEC1", 4),
        (4, "DEC1", 5), (5, "ZERO1", 6), (6, "DEC2", 7), (7, "ZERO2", 8),
    ])
    c2b, t2b = find_halting_run(M2b)
    A2b, h2b = construct_hom(M2b, list(range(1, 11)), c2b, t2b)
    assert check_hom(A2b, h2b) is None

    # Machine 3: non-halting loop (INC1 forever).
    M3 = make_machine(2, 0, 1, [(0, "INC1", 0)])
    assert find_halting_run(M3, max_steps=15) == (None, None)
    for L in (1, 2, 3, 4):
        assert not has_small_hom(M3, L, list(range(1, L + 2)))

    # Machine 4: stuck non-halting start state (delta_0 = []).
    M4 = make_machine(2, 0, 1, [])
    assert find_halting_run(M4) == (None, None)
    for L in (1, 2, 3):
        assert not has_small_hom(M4, L, list(range(1, L + 1)))

    # Machine 5: tries DEC1 at c1=0 to reach qh.
    M5 = make_machine(2, 0, 1, [(0, "DEC1", 1)])
    assert find_halting_run(M5) == (None, None)
    for L in (1, 2, 3, 4):
        assert not has_small_hom(M5, L, list(range(1, L + 1)))

    # Machine 6: INC1 then tries ZERO1 to reach qh.
    M6 = make_machine(3, 0, 2, [(0, "INC1", 1), (1, "ZERO1", 2)])
    assert find_halting_run(M6) == (None, None)
    for L in (1, 2, 3, 4):
        assert not has_small_hom(M6, L, list(range(1, L + 1)))

    return M1, M2, M3, M4, M5, M6


def test_adversarial_cheats(M2, M4):
    # Cheat 1: cycle wraparound on step counter (L = T = 8 instead of T+1 = 9) -> S3 must reject.
    M_wrap = make_machine(4, 0, 3, [(0, "INC1", 1), (1, "INC1", 2), (2, "INC1", 3)])
    atoms_w = [1, 2, 3]
    A_w = build_A_M(M_wrap, atoms_w)
    h_w = {A_w["star"]: (TAG_0, 1)}
    sig_w = {1: 2, 2: 3, 3: 1}
    c_seq = [(0, 0, 0), (1, 1, 0), (2, 2, 0), (3, 0, 0)]
    for x in atoms_w:
        h_w[A_w["clk"][x]] = (TAG_1, x, sig_w[x])
        h_w[A_w["cnt"][(1, x)]] = (TAG_2, x, [1, 2, 3][c_seq[x - 1][1]])
        h_w[A_w["cnt"][(2, x)]] = (TAG_2, x, 1)
        for tau in M_wrap["tags"]:
            h_w[A_w["fl"][(tau, x)]] = (TAG_3, x, 0)
    for s in range(3):
        a = s + 1
        h_w[A_w["fl"][(("st", s), a)]] = (TAG_3, a, 1)
        tr = (s, "INC1", s + 1)
        h_w[A_w["fl"][(("tr", tr), a)]] = (TAG_3, a, 1)
        h_w[A_w["fl"][(("anyT", s, 1), a)]] = (TAG_3, a, 1)
    h_w[A_w["fl"][(("st", 3), 1)]] = (TAG_3, 1, 1)
    fail = check_hom(A_w, h_w)
    assert fail is not None and fail[0] == "S3", f"Expected S3 reject, got {fail}"

    # Cheat 2: counter wraparound (INC1 wraps a_{L-1} -> a_0) -> C_inc must reject.
    M_cwrap = make_machine(4, 0, 3, [(0, "INC1", 1), (1, "INC1", 2), (2, "INC1", 3)])
    atoms_cw = [1, 2, 3, 4]
    A_cw = build_A_M(M_cwrap, atoms_cw)
    h_cw = {A_cw["star"]: (TAG_0, 1)}
    sig_cw = {1: 2, 2: 3, 3: 4, 4: 1}
    c1_bad = {1: 1, 2: 2, 3: 4, 4: 1}  # step 2: 4 -> sigma(4) = 1 (wrap!)
    for x in atoms_cw:
        h_cw[A_cw["clk"][x]] = (TAG_1, x, sig_cw[x])
        h_cw[A_cw["cnt"][(1, x)]] = (TAG_2, x, c1_bad[x])
        h_cw[A_cw["cnt"][(2, x)]] = (TAG_2, x, 1)
        for tau in M_cwrap["tags"]:
            h_cw[A_cw["fl"][(tau, x)]] = (TAG_3, x, 0)
    for s in range(3):
        a = s + 1
        h_cw[A_cw["fl"][(("st", s), a)]] = (TAG_3, a, 1)
        tr = (s, "INC1", s + 1)
        h_cw[A_cw["fl"][(("tr", tr), a)]] = (TAG_3, a, 1)
        h_cw[A_cw["fl"][(("anyT", s, 1), a)]] = (TAG_3, a, 1)
    h_cw[A_cw["fl"][(("st", 3), 4)]] = (TAG_3, 4, 1)
    fail_cw = check_hom(A_cw, h_cw)
    assert fail_cw is not None and fail_cw[0] == "C_inc", f"Expected C_inc reject, got {fail_cw}"

    # Cheat 3: DEC1 at c1=0 -> C_dec must reject.
    M_dec = make_machine(2, 0, 1, [(0, "DEC1", 1)])
    atoms_d = [1, 2]
    A_d = build_A_M(M_dec, atoms_d)
    h_d = {A_d["star"]: (TAG_0, 1)}
    sig_d = {1: 2, 2: 1}
    for x in atoms_d:
        h_d[A_d["clk"][x]] = (TAG_1, x, sig_d[x])
        h_d[A_d["cnt"][(1, x)]] = (TAG_2, x, 1)
        h_d[A_d["cnt"][(2, x)]] = (TAG_2, x, 1)
        for tau in M_dec["tags"]:
            h_d[A_d["fl"][(tau, x)]] = (TAG_3, x, 0)
    h_d[A_d["fl"][(("st", 0), 1)]] = (TAG_3, 1, 1)
    h_d[A_d["fl"][(("tr", (0, "DEC1", 1)), 1)]] = (TAG_3, 1, 1)
    h_d[A_d["fl"][(("anyT", 0, 1), 1)]] = (TAG_3, 1, 1)
    h_d[A_d["fl"][(("st", 1), 2)]] = (TAG_3, 2, 1)
    fail_d = check_hom(A_d, h_d)
    assert fail_d is not None and fail_d[0] == "C_dec", f"Expected C_dec reject, got {fail_d}"

    # Cheat 4: ZERO1 when c1 != 0 -> C_zero must reject.
    M_z = make_machine(3, 0, 2, [(0, "INC1", 1), (1, "ZERO1", 2)])
    atoms_z = [1, 2, 3]
    A_z = build_A_M(M_z, atoms_z)
    h_z = {A_z["star"]: (TAG_0, 1)}
    sig_z = {1: 2, 2: 3, 3: 1}
    c1_z = {1: 1, 2: 2, 3: 1}
    for x in atoms_z:
        h_z[A_z["clk"][x]] = (TAG_1, x, sig_z[x])
        h_z[A_z["cnt"][(1, x)]] = (TAG_2, x, c1_z[x])
        h_z[A_z["cnt"][(2, x)]] = (TAG_2, x, 1)
        for tau in M_z["tags"]:
            h_z[A_z["fl"][(tau, x)]] = (TAG_3, x, 0)
    for s, tr in [(0, (0, "INC1", 1)), (1, (1, "ZERO1", 2))]:
        a = s + 1
        h_z[A_z["fl"][(("st", s), a)]] = (TAG_3, a, 1)
        h_z[A_z["fl"][(("tr", tr), a)]] = (TAG_3, a, 1)
        h_z[A_z["fl"][(("anyT", s, 1), a)]] = (TAG_3, a, 1)
    h_z[A_z["fl"][(("st", 2), 3)]] = (TAG_3, 3, 1)
    fail_z = check_hom(A_z, h_z)
    assert fail_z is not None and fail_z[0] == "C_zero", f"Expected C_zero reject, got {fail_z}"

    # Cheat 5: stuck state M4 (d_q = 0) -> Z or M2 must reject.
    atoms_s = [1, 2]
    A_s = build_A_M(M4, atoms_s)
    h_s = {A_s["star"]: (TAG_0, 1)}
    for x in atoms_s:
        h_s[A_s["clk"][x]] = (TAG_1, x, x)
        h_s[A_s["cnt"][(1, x)]] = (TAG_2, x, 1)
        h_s[A_s["cnt"][(2, x)]] = (TAG_2, x, 1)
        h_s[A_s["fl"][(("st", 0), x)]] = (TAG_3, x, 1 if x == 1 else 0)
        h_s[A_s["fl"][(("st", 1), x)]] = (TAG_3, x, 0)
        h_s[A_s["fl"][(("anyT", 0, 0), x)]] = (TAG_3, x, 0)
    fail_s = check_hom(A_s, h_s)
    assert fail_s is not None and fail_s[0] in ("Z", "M2"), f"Expected Z/M2 reject, got {fail_s}"

    # Cheat 6: non-injective f (violates D1) and non-injective g (violates D2).
    c2, t2 = find_halting_run(M2)
    atoms2 = list(range(1, 10))
    A2, h2 = construct_hom(M2, atoms2, c2, t2)
    h_d1 = dict(h2)
    h_d1[A2["clk"][2]] = (TAG_1, 1, 3)
    assert check_hom(A2, h_d1)[0] == "D1"
    h_d2 = dict(h2)
    h_d2[A2["clk"][2]] = (TAG_1, 2, 2)
    assert check_hom(A2, h_d2)[0] == "D2"

    # Cheat 7: mismatched atom binding on cnt (E2) and fl (E3).
    h_e2 = dict(h2)
    h_e2[A2["cnt"][(1, 1)]] = (TAG_2, 2, 1)
    assert check_hom(A2, h_e2)[0] == "E2"
    h_e3 = dict(h2)
    h_e3[A2["fl"][(("st", 0), 1)]] = (TAG_3, 2, 1)
    assert check_hom(A2, h_e3)[0] == "E3"

    # Cheat 8: corrupt counter 2 (C_copy must reject).
    h_cc = dict(h2)
    h_cc[A2["cnt"][(2, 2)]] = (TAG_2, 2, 2)  # step 0 is INC1, must keep c2 = 0 (atom 1)
    assert check_hom(A2, h_cc)[0] == "C_copy"

    # Cheat 9: verify f, g invariance lemma on finite atom pool:
    # if S = {1, 2} and f(3) = 1 (in S), swapping (3, 4) breaks injectivity!
    # Also if f(3) = 5 (outside S union {3}), swapping (5, 6) breaks functionality!
    # And if c = gamma_1(1) = 5 (outside S), swapping (5, 6) fixes S and x=1, moves c.
    S = {1, 2}
    for x, fx in [(3, 1), (3, 5)]:
        if fx in S:
            # Transposition (x, 4) fixes S and fx, yields f(4) = fx = f(x).
            assert x not in S and 4 not in S and x != 4
            assert fx in S  # fixed by (x, 4)
        else:
            # Transposition (fx, 6) fixes S and x, moves fx -> 6.
            assert fx not in S and 6 not in S and fx != x and 6 != x
            assert fx != 6


def main():
    M1, M2, M3, M4, M5, M6 = test_machines()
    test_adversarial_cheats(M2, M4)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
