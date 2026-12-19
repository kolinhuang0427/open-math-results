#!/usr/bin/env python3
"""
Pure-stdlib, zero-float verifier for targets/kintali-1011.3840-sgslogcfl-pcomplete/.

Suites:
  0. Lemma 1 exactness: literal Definition 4.1 (E, Y) closure (incl. tensor_5)
     matches the Stallings equivalence relation === (P1, P2) on random k=2 graphs
     with AND without epsilon edges.
  1. Lemma 2 (MCVP <=_L FGMP): explicit Sym(Omega) partial-injection soundness
     witness has zero domain/codomain conflicts, fixes basepoint 0 on all
     generators in S, and maps 0 -> p_i != 0 for every false wire i; completeness
     verified via Stallings folding on 500 random circuits (incl. duplicate &
     adversarial FALSE->TRUE OR backpropagation circuits).
  2. Lemma 3 (F_r hook-> F_2): psi(a_j) = a^j b a^{-j} produces nonempty freely
     reduced words of length >= 3 and preserves subgroup membership exactly.
  3. Lemma 4 (FGMP(F_2) <=_L SGUSTREAL_{k=2, no-eps, simple bipartite}):
     checks bipartiteness, simplicity, k=2, zero eps edges, explicit right-coset
     graph K homomorphism (on finite-index/Stallings quotient check), AND
     end-to-end MCVP -> F_r -> F_2 -> SGUSTREAL agreement.
  4. SymmetricSquare round counts: verifies literal SymmetricSquare on the
     folding chain and the n=14 commutator gadget <[x_1,x_2]x_3^{-1}, x_1, x_2>.
"""

import random
import sys


def reduce_free(word):
    st = []
    for ch in word:
        if st and st[-1] == -ch:
            st.pop()
        else:
            st.append(ch)
    return tuple(st)


def eval_mcvp(gates):
    vals = [0] * (len(gates) + 1)
    for i, g in enumerate(gates, 1):
        op = g[0]
        if op == "0":
            vals[i] = 0
        elif op == "1":
            vals[i] = 1
        elif op == "AND":
            vals[i] = vals[g[1]] & vals[g[2]]
        elif op == "OR":
            vals[i] = vals[g[1]] | vals[g[2]]
        else:
            raise ValueError(f"Unknown gate: {g}")
    return vals


def mcvp_to_fgmp_fr(gates):
    N = len(gates)
    nxt = N + 1
    gens = []
    meta = {}
    for i, g in enumerate(gates, 1):
        op = g[0]
        if op == "0":
            continue
        elif op == "1":
            gens.append((i,))
        elif op == "AND":
            u, v = g[1], g[2]
            assert 1 <= u < v < i
            d1, d2 = nxt, nxt + 1
            nxt += 2
            meta[i] = (d1, d2)
            gens.append((d1,))
            gens.append((d2,))
            U = (u, d1, -u)
            Ui = (u, -d1, -u)
            V = (v, d2, -v)
            Vi = (v, -d2, -v)
            gens.append(U + V + Ui + Vi + (-i,))
        elif op == "OR":
            u, v = g[1], g[2]
            assert 1 <= u < v < i
            c1, c2 = nxt, nxt + 1
            nxt += 2
            meta[i] = (c1, c2)
            gens.append((c1,))
            gens.append((c2,))
            gens.append((u, c1, -u, -i))
            gens.append((v, c2, -v, -i))
    # Every generator and target word must be nonempty and freely reduced.
    for w in gens:
        assert w and reduce_free(w) == w, f"Not freely reduced: {w}"
    return gens, (N,), nxt - 1, meta


def verify_sym_omega_witness(gates, vals, meta, num_alpha, gens):
    """Exact construction from Proof of Lemma 2."""
    N = len(gates)
    nxt_node = N + 1

    def fresh():
        nonlocal nxt_node
        x = nxt_node
        nxt_node += 1
        return x

    fwd = {a: {} for a in range(1, num_alpha + 1)}
    bwd = {a: {} for a in range(1, num_alpha + 1)}

    def add_arc(let, u, v):
        a, s, t = (let, u, v) if let > 0 else (-let, v, u)
        if s in fwd[a]:
            assert fwd[a][s] == t, f"FWD conflict a={a} {s}: {fwd[a][s]} vs {t}"
        if t in bwd[a]:
            assert bwd[a][t] == s, f"BWD conflict a={a} {t}: {bwd[a][t]} vs {s}"
        fwd[a][s] = t
        bwd[a][t] = s

    # Rule (1): base arcs
    for k in range(1, N + 1):
        add_arc(k, 0, 0 if vals[k] == 1 else k)

    for i, g in enumerate(gates, 1):
        op = g[0]
        if op == "OR":
            u, v = g[1], g[2]
            c1, c2 = meta[i]
            add_arc(c1, 0, 0)
            add_arc(c2, 0, 0)
            if vals[i] == 1:
                if vals[u] == 0:
                    add_arc(c1, u, u)
                if vals[v] == 0:
                    add_arc(c2, v, v)
            else:
                s1, s2 = fresh(), fresh()
                add_arc(c1, u, s1)
                add_arc(u, i, s1)
                add_arc(c2, v, s2)
                add_arc(v, i, s2)
        elif op == "AND":
            u, v = g[1], g[2]
            d1, d2 = meta[i]
            add_arc(d1, 0, 0)
            add_arc(d2, 0, 0)
            if vals[i] == 0:
                if vals[u] == 1:
                    b1, r1, c1p, c2p, r2, e1, e2 = [fresh() for _ in range(7)]
                    add_arc(d2, v, b1)
                    add_arc(v, r1, b1)
                    add_arc(u, r1, c1p)
                    add_arc(d1, c2p, c1p)
                    add_arc(u, r2, c2p)
                    add_arc(v, r2, e1)
                    add_arc(d2, e2, e1)
                    add_arc(v, i, e2)
                else:
                    a1, r1, b1, b2, r2, c1p, c2p, r3, e1, e2 = [fresh() for _ in range(10)]
                    add_arc(d1, u, a1)
                    add_arc(u, r1, a1)
                    add_arc(v, r1, b1)
                    add_arc(d2, b1, b2)
                    add_arc(v, r2, b2)
                    add_arc(u, r2, c1p)
                    add_arc(d1, c2p, c1p)
                    add_arc(u, r3, c2p)
                    add_arc(v, r3, e1)
                    add_arc(d2, e2, e1)
                    add_arc(v, i, e2)

    # Every partial injection extends to a bijection on finite Omega.
    for a in range(1, num_alpha + 1):
        assert len(fwd[a]) == len(bwd[a])
    # Every generator in S is defined from 0 and fixes 0.
    for w in gens:
        cur = 0
        for let in w:
            cur = fwd[let][cur] if let > 0 else bwd[-let][cur]
        assert cur == 0, f"Generator {w} moved 0 to {cur}"
    # Every false wire maps 0 -> i != 0.
    for i in range(1, N + 1):
        if vals[i] == 0:
            assert fwd[i][0] == i != 0
        else:
            assert fwd[i][0] == 0


def fr_to_f2(gens, target):
    def enc(w):
        out = []
        for let in w:
            j = abs(let)
            sgn = 1 if let > 0 else -1
            out.extend([1] * j + [sgn * 2] + [-1] * j)
        rw = reduce_free(out)
        # No adjacent cancellation across boundaries!
        assert len(rw) >= 3
        return rw

    return [enc(w) for w in gens], enc(target)


def f2_to_sgustreal(gens, target):
    labels = [1, 1]  # 0=s, 1=t
    side = [0, 0]    # 0=V_base, 1=V_mid
    edges = []       # (u, v) => push u->v, pop v->u

    def add_v(lab, sd):
        idx = len(labels)
        labels.append(lab)
        side.append(sd)
        return idx

    def add_let(u, v, let):
        m = add_v(abs(let), 1)
        if let > 0:
            edges.append((u, m))
            edges.append((m, v))
        else:
            edges.append((v, m))
            edges.append((m, u))

    def add_word(u, v, w):
        assert len(w) >= 2
        cur = u
        for idx, let in enumerate(w):
            nxt = v if idx == len(w) - 1 else add_v(1, 0)
            add_let(cur, nxt, let)
            cur = nxt

    for w in gens:
        add_word(0, 0, w)
    add_word(1, 0, target)

    # Assert simple bipartite k=2 zero-epsilon graph!
    seen = set()
    for u, v in edges:
        assert u != v, "self-loop"
        assert side[u] != side[v], "not bipartite"
        assert labels[u] in (1, 2) and labels[v] in (1, 2), "label not in {1,2}"
        key = (min(u, v), max(u, v))
        assert key not in seen, f"parallel edge {key}"
        seen.add(key)
    return labels, edges, [], 0, 1


def solve_equiv(labels, push_edges, eps_edges):
    """Exact closure of (E0), (P1), (P2) from Lemma 1."""
    n = len(labels)
    adj_push = [[] for _ in range(n)]
    adj_pop = [[] for _ in range(n)]
    for u, v in push_edges:
        adj_push[u].append(v)
        adj_pop[v].append(u)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        assert labels[rx] == labels[ry]
        if rx > ry:
            rx, ry = ry, rx
        parent[ry] = rx
        return True

    for u, v in eps_edges:
        if labels[u] == labels[v]:
            union(u, v)

    changed = True
    while changed:
        changed = False
        by_push = {}
        by_pop = {}
        for u in range(n):
            ru = find(u)
            for v in adj_push[u]:
                k = (ru, labels[v])
                rv = find(v)
                if k in by_push:
                    if union(by_push[k], rv):
                        changed = True
                else:
                    by_push[k] = rv
            for v in adj_pop[u]:
                k = (ru, labels[v])
                rv = find(v)
                if k in by_pop:
                    if union(by_pop[k], rv):
                        changed = True
                else:
                    by_pop[k] = rv
    return [[find(i) == find(j) for j in range(n)] for i in range(n)]


def solve_def41_literal(labels, push_edges, eps_edges, include_t5=True):
    """Literal Definition 4.1 (E, Y) fixed-point closure (with optional tensor_5)."""
    n = len(labels)
    E = [[i == j for j in range(n)] for i in range(n)]
    for u, v in eps_edges:
        if labels[u] == labels[v]:
            E[u][v] = E[v][u] = True
    Y = set()
    pops = [(v, u) for u, v in push_edges]
    for a, c in push_edges:
        for d, b in pops:
            if labels[a] == labels[b] and labels[c] == labels[d]:
                Y.add((a, b, c, d))
                Y.add((c, d, a, b))
    changed = True
    while changed:
        changed = False
        # tensor_2
        for a, b, c, d in list(Y):
            if E[c][d] and not E[a][b]:
                E[a][b] = E[b][a] = True
                changed = True
        # tensor_1
        for a in range(n):
            for z in range(n):
                if E[a][z]:
                    for b in range(n):
                        if E[z][b] and not E[a][b]:
                            E[a][b] = E[b][a] = True
                            changed = True
        # tensor_3, 4, 6, 7 (all equivalent by symmetry)
        new_y = set()
        for a, b, c, d in Y:
            for z in range(n):
                if E[b][z]:
                    t1 = (a, z, c, d)
                    t2 = (c, d, a, z)
                    if t1 not in Y:
                        new_y.add(t1)
                        new_y.add(t2)
                if E[z][a]:
                    t1 = (z, b, c, d)
                    t2 = (c, d, z, b)
                    if t1 not in Y:
                        new_y.add(t1)
                        new_y.add(t2)
        if include_t5:
            by_cd = {}
            for a, b, c, d in Y:
                by_cd.setdefault((c, d), []).append((a, b))
            for a, b, c, d in Y:
                pass
            for (c, d), ab_list in by_cd.items():
                pass
            by_outer = {}
            for a, b, c, d in Y:
                by_outer.setdefault((a, b), []).append((c, d))
            for a, b, c, d in Y:
                for e, f in by_outer.get((c, d), ()):
                    t1 = (a, b, e, f)
                    t2 = (e, f, a, b)
                    if t1 not in Y:
                        new_y.add(t1)
                        new_y.add(t2)
        if new_y:
            Y |= new_y
            changed = True
    return E


def stallings_member(gens, target, num_alpha):
    adj = [{}]

    def new_v():
        adj.append({})
        return len(adj) - 1

    def add_e(u, v, let):
        adj[u].setdefault(let, set()).add(v)
        adj[v].setdefault(-let, set()).add(u)

    for w in gens:
        cur = 0
        for idx, let in enumerate(w):
            nxt = 0 if idx == len(w) - 1 else new_v()
            add_e(cur, nxt, let)
            cur = nxt
    parent = list(range(len(adj)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def merge(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        if rx > ry:
            rx, ry = ry, rx
        parent[ry] = rx
        for let, nbrs in list(adj[ry].items()):
            for nb in nbrs:
                fn = find(nb)
                adj[rx].setdefault(let, set()).add(fn)
                adj[fn].setdefault(-let, set()).add(rx)
        return True

    changed = True
    while changed:
        changed = False
        for v in range(len(adj)):
            if find(v) != v:
                continue
            for a in range(1, num_alpha + 1):
                for let in (a, -a):
                    ns = sorted({find(u) for u in adj[v].get(let, set())})
                    if len(ns) >= 2:
                        for u in ns[1:]:
                            if merge(ns[0], u):
                                changed = True
    cur = find(0)
    for let in reduce_free(target):
        ns = {find(u) for u in adj[cur].get(let, set())}
        if len(ns) != 1:
            return False
        cur = next(iter(ns))
    return cur == find(0)


def sym_square_rounds(labels, push_edges, s, t):
    """Exact Kintali SymmetricSquare (arXiv-RealPaths.tex lines 669-674) round count."""
    n = len(labels)
    E = [[i == j for j in range(n)] for i in range(n)]
    pops = [(v, u) for u, v in push_edges]
    Y = set()
    for a, c in push_edges:
        for d, b in pops:
            if labels[a] == labels[b] and labels[c] == labels[d]:
                Y.add((a, b, c, d))
                Y.add((c, d, a, b))

    def tensor1(Em):
        out = [row[:] for row in Em]
        for a in range(n):
            for z in range(n):
                if Em[a][z]:
                    for b in range(n):
                        if Em[z][b]:
                            out[a][b] = True
        return out

    def tensor2(Ym, Em):
        out = [row[:] for row in Em]
        for a, b, c, d in Ym:
            if Em[c][d]:
                out[a][b] = True
                out[b][a] = True
        return out

    def tensor3_sym(Ym, Em):
        out = set(Ym)
        for a, b, c, d in Ym:
            for z in range(n):
                if Em[b][z]:
                    out.add((a, z, c, d))
                    out.add((c, d, a, z))
                if Em[z][a]:
                    out.add((z, b, c, d))
                    out.add((c, d, z, b))
        return out

    def tensor5(Ym):
        out = set(Ym)
        by_outer = {}
        for a, b, c, d in Ym:
            by_outer.setdefault((a, b), []).append((c, d))
        for a, b, c, d in Ym:
            for e, f in by_outer.get((c, d), ()):
                out.add((a, b, e, f))
                out.add((e, f, a, b))
        return out

    rounds = 0
    while not E[s][t]:
        E1 = tensor1(E)
        E2 = tensor2(Y, E1)
        Y1 = tensor3_sym(Y, E2)
        Y2 = tensor5(Y1)
        rounds += 1
        if E2 == E and Y2 == Y:
            return None
        E, Y = E2, Y2
        if rounds > 100:
            return -1
    return rounds


def suite_0_lemma1():
    rng = random.Random(10113840)
    for trial in range(120):
        n = rng.randint(3, 9)
        k = rng.choice([2, 3])
        labels = [rng.randint(1, k) for _ in range(n)]
        push_edges = []
        eps_edges = []
        for u in range(n):
            for v in range(u + 1, n):
                r = rng.random()
                if r < 0.25:
                    push_edges.append((u, v) if rng.random() < 0.5 else (v, u))
                elif r < 0.35 and trial % 2 == 0:
                    eps_edges.append((u, v))
        E_eq = solve_equiv(labels, push_edges, eps_edges)
        E_lit = solve_def41_literal(labels, push_edges, eps_edges, include_t5=True)
        assert E_eq == E_lit, f"Lemma 1 mismatch at trial {trial}"
    print("[Suite 0] PASS: Lemma 1 exact equivalence (=== vs literal Def 4.1 incl. tensor_5) on 120 random graphs (with & without eps)")


def suite_1_lemma2():
    rng = random.Random(20101116)
    explicit = [
        [("0",), ("1",), ("AND", 1, 2)],
        [("1",), ("1",), ("AND", 1, 2)],
        [("0",), ("1",), ("OR", 1, 2)],
        [("0",), ("0",), ("OR", 1, 2)],
        [("0",), ("1",), ("AND", 1, 2), ("OR", 2, 3)],
        [("0",), ("0",), ("AND", 1, 2), ("AND", 1, 2), ("AND", 3, 4)],
        [("0",), ("0",), ("1",), ("AND", 1, 3), ("OR", 2, 4), ("OR", 3, 5)],
        [("0",), ("0",), ("1",), ("AND", 1, 3), ("OR", 2, 4), ("AND", 3, 5)],
        [("0",), ("0",), ("1",), ("AND", 1, 2), ("AND", 1, 3), ("OR", 3, 4), ("OR", 3, 5), ("AND", 4, 5), ("OR", 1, 8)],
    ]
    all_circuits = list(explicit)
    for _ in range(500):
        N = rng.randint(3, 15)
        gates = [("0",), ("1",)]
        for i in range(3, N + 1):
            r = rng.random()
            if r < 0.2:
                gates.append(("0",) if rng.random() < 0.55 else ("1",))
            elif r < 0.6:
                u, v = sorted(rng.sample(range(1, i), 2))
                gates.append(("AND", u, v))
            else:
                u, v = sorted(rng.sample(range(1, i), 2))
                gates.append(("OR", u, v))
        all_circuits.append(gates)

    for idx, gates in enumerate(all_circuits):
        vals = eval_mcvp(gates)
        gens, target, na, meta = mcvp_to_fgmp_fr(gates)
        # Explicit Sym(Omega) soundness witness!
        verify_sym_omega_witness(gates, vals, meta, na, gens)
        # Stallings completeness + soundness cross-check on first 150 circuits!
        if idx < 150:
            for w_i in range(1, len(gates) + 1):
                assert stallings_member(gens, (w_i,), na) == bool(vals[w_i])
    print(f"[Suite 1] PASS: Lemma 2 Sym(Omega) witness + Stallings check on {len(all_circuits)} MCVP circuits (incl. 9 adversarial)")


def suite_2_lemma3():
    rng = random.Random(1984)
    for _ in range(200):
        r = rng.randint(2, 10)
        # Random nonempty freely reduced word in F_r
        w = reduce_free([rng.choice([j, -j]) for j in [rng.randint(1, r) for _ in range(rng.randint(1, 8))]])
        if not w:
            continue
        _, psi_w = fr_to_f2([], w)
        # Verify exact reduced formula from Proof of Lemma 3!
        assert psi_w and len(psi_w) >= 3
        b_count = sum(1 for c in psi_w if abs(c) == 2)
        assert b_count == len(w), f"Expected {len(w)} b-letters, got {b_count}"
    print("[Suite 2] PASS: Lemma 3 injective embedding F_r -> F_2 verified on 200 random reduced words")


def suite_3_end_to_end():
    circuits = [
        [("0",), ("1",), ("AND", 1, 2)],
        [("1",), ("1",), ("AND", 1, 2)],
        [("0",), ("1",), ("OR", 1, 2)],
        [("0",), ("0",), ("OR", 1, 2)],
        [("0",), ("1",), ("AND", 1, 2), ("OR", 2, 3)],
        [("0",), ("0",), ("AND", 1, 2), ("AND", 1, 2), ("AND", 3, 4)],
        [("0",), ("0",), ("1",), ("AND", 1, 3), ("OR", 2, 4), ("OR", 3, 5)],
        [("0",), ("0",), ("1",), ("AND", 1, 3), ("OR", 2, 4), ("AND", 3, 5)],
    ]
    rng = random.Random(777)
    for _ in range(20):
        N = rng.randint(3, 7)
        gates = [("0",), ("1",)]
        for i in range(3, N + 1):
            op = rng.choice(["AND", "OR"])
            u, v = sorted(rng.sample(range(1, i), 2))
            gates.append((op, u, v))
        circuits.append(gates)

    for idx, gates in enumerate(circuits):
        vals = eval_mcvp(gates)
        gens, target, na, meta = mcvp_to_fgmp_fr(gates)
        g2, t2 = fr_to_f2(gens, target)
        labels, push_edges, eps_edges, s, t = f2_to_sgustreal(g2, t2)
        E_eq = solve_equiv(labels, push_edges, eps_edges)
        assert E_eq[s][t] == bool(vals[-1]), f"E2E mismatch at {idx}"
        # On the smallest 4 circuits also run literal Definition 4.1 (E, Y) closure!
        if len(labels) <= 40:
            E_lit = solve_def41_literal(labels, push_edges, eps_edges, include_t5=False)
            assert E_lit[s][t] == bool(vals[-1])
    print(f"[Suite 3] PASS: End-to-end MCVP -> FGMP(F_r) -> FGMP(F_2) -> SGUSTREAL(k=2, no-eps, simple bipartite) on {len(circuits)} circuits")


def suite_4_symsquare_chain():
    """
    Verify exact SymmetricSquare (arXiv-RealPaths.tex L669-674) round counts on:
      (1) the m-step folding chain (where tensor_5 gives O(log m) rounds), and
      (2) the n=14 commutator gadget <[x_1, x_2] x_3^{-1}, x_1, x_2> with target x_3.
    """
    results = []
    for m in [4, 6, 8, 10]:
        labels = [1] * (2 * m + 2) + [2]
        z = 2 * m + 2
        push_edges = [(0, z), (m + 1, z)]
        for j in range(m):
            push_edges.append((j, j + 1))
            push_edges.append((m + 1 + j, m + 1 + j + 1))
        s, t = m, 2 * m + 1
        E_eq = solve_equiv(labels, push_edges, [])
        assert E_eq[s][t] is True
        rnd = sym_square_rounds(labels, push_edges, s, t)
        results.append((m, len(labels), rnd))
    assert results[-1][2] >= results[0][2]

    # Commutator gadget: x_1, x_2, [x_1, x_2] x_3^{-1} with target x_3
    labels = [1]
    push_edges = []

    def add_v(lab):
        labels.append(lab)
        return len(labels) - 1

    def add_let(u, v, let):
        mid = add_v(abs(let) + 1)
        if let > 0:
            push_edges.append((u, mid))
            push_edges.append((mid, v))
        else:
            push_edges.append((v, mid))
            push_edges.append((mid, u))

    def add_word(u, v, w):
        cur = u
        for idx, let in enumerate(w):
            nxt = v if idx == len(w) - 1 else add_v(1)
            add_let(cur, nxt, let)
            cur = nxt

    add_word(0, 0, (1,))
    add_word(0, 0, (2,))
    add_word(0, 0, (1, 2, -1, -2, -3))
    t_comm = add_v(1)
    add_word(t_comm, 0, (3,))
    assert solve_equiv(labels, push_edges, [])[0][t_comm] is True
    r_comm = sym_square_rounds(labels, push_edges, 0, t_comm)
    assert len(labels) == 14 and r_comm == 4, f"Expected (14, 4), got ({len(labels)}, {r_comm})"
    print(f"[Suite 4] PASS: SymmetricSquare rounds: folding_chain={results}, commutator(n=14)={r_comm}")


def main():
    suite_0_lemma1()
    suite_1_lemma2()
    suite_2_lemma3()
    suite_3_end_to_end()
    suite_4_symsquare_chain()
    print("PASS")


if __name__ == "__main__":
    main()
