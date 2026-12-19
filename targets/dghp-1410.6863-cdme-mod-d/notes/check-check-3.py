"""Independent zero-float & raw PySAT verifier for dghp-1410.6863-cdme-mod-d.

Written strictly from primary sources (arXiv:1410.6863, arXiv:2001.06867v2) and PROOF.md
before reading verify.py. Uses pure Python stdlib int + pysat Cadical195 (zero floats, zero /).
"""

from collections import deque
from itertools import combinations
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def build_base_g0(ell: int, k: int, parts: list[list[int]], edges_h: list[tuple[int, int]]):
    assert ell >= 3 and k >= 3 and len(parts) == k
    M = (ell - 1) * (k - 1)
    # ceil((M - 1) / (ell - 2)) in pure int
    t = max(ell - 1, (M - 1 + (ell - 2) - 1) // (ell - 2))
    L = t * (ell - 2) + 1
    assert L >= M and t >= ell - 1 >= 2
    s = L - M
    q, rho = divmod(s, t)
    k_prime = k * (1 + t * (ell - 1)) + (k * (k - 1) // 2) * ell

    nxt = 0
    b = {}
    def nv(bv):
        nonlocal nxt
        v = nxt; nxt += 1
        b[v] = bv % ell
        return v

    edges = set()
    def ae(u, v):
        assert u != v
        e = (u, v) if u < v else (v, u)
        assert e not in edges, f"parallel edge {e}"
        edges.add(e)

    color_of = {}
    for i, vs in enumerate(parts):
        for u in vs:
            color_of[u] = i

    roots = [nv(1) for _ in range(k)]
    Z = []
    for i in range(k):
        zi = []
        for _ in range(q):
            zi.append((nv(t), t))
        if rho > 0:
            zi.append((nv(rho), rho))
        assert sum(m_z for _, m_z in zi) == s
        Z.append(zi)

    ports = {}
    X_u = {}
    S_u = {}
    for i, vs in enumerate(parts):
        for u in vs:
            for j in range(k):
                if j != i:
                    ports[(u, j)] = nv(0)
            xs = [nv(0) for _ in range(t)]
            X_u[u] = xs
            su_e = []
            # Backbone
            ae(roots[i], xs[t - 1]); su_e.append(tuple(sorted((roots[i], xs[t - 1]))))
            for c in range(t - 1, 0, -1):
                ae(xs[c], xs[c - 1]); su_e.append(tuple(sorted((xs[c], xs[c - 1]))))
            # Leaf slots
            idx = 0
            for j in range(k):
                if j != i:
                    for _ in range(ell - 1):
                        e = (xs[idx % t], ports[(u, j)])
                        ae(*e); su_e.append(tuple(sorted(e)))
                        idx += 1
            for zv, m_z in Z[i]:
                for _ in range(m_z):
                    e = (xs[idx % t], zv)
                    ae(*e); su_e.append(tuple(sorted(e)))
                    idx += 1
            assert idx == L and len(su_e) == 1 + t * (ell - 1)
            S_u[u] = set(su_e)

    # Pair-class roots and W(e)
    c_roots = {}
    for i in range(k):
        for j in range(i + 1, k):
            c_roots[(i, j)] = [nv(1) for _ in range(ell - 2)]
    W_e = {}
    for u, v in edges_h:
        cu, cv = color_of[u], color_of[v]
        assert cu != cv
        if cu > cv:
            u, v, cu, cv = v, u, cv, cu
        we = nv(0)
        el = [(ports[(u, cv)], we), (ports[(v, cu)], we)]
        for cr in c_roots[(cu, cv)]:
            el.append((cr, we))
        for e in el:
            ae(*e)
        W_e[(u, v)] = {tuple(sorted(e)) for e in el}

    # Exact degree and disjoint partition checks
    adj = [set() for _ in range(nxt)]
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    for u in X_u:
        for xc in X_u[u]:
            assert len(adj[xc]) == ell
    for el_s in W_e.values():
        assert len(el_s) == ell
    union_e = set()
    for s_s in S_u.values():
        assert union_e.isdisjoint(s_s)
        union_e |= s_s
    for w_s in W_e.values():
        assert union_e.isdisjoint(w_s)
        union_e |= w_s
    assert union_e == edges
    return nxt, edges, b, k_prime, S_u, W_e


def is_connected(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v); adj[v].append(u)
    seen = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w); dq.append(w)
    return len(seen) == n


def encode_mod_ell(model_clauses, top, vars_list, target_mod, ell):
    """Exact pure-Boolean encoding of sum(vars_list) == target_mod (mod ell) via residue DP!"""
    # dp[r] = literal representing (running sum mod ell == r)
    # Build sequentially
    dp = [None] * ell
    t_var = top; top += 1
    model_clauses.append([t_var])  # always True
    dp[0] = t_var
    for v in vars_list:
        ndp = [None] * ell
        for r in range(ell):
            r_prev = (r - 1) % ell
            a = dp[r]       # sum was r and v=0
            b = dp[r_prev]  # sum was r-1 and v=1
            if a is None and b is None:
                continue
            nv = top; top += 1
            ndp[r] = nv
            if a is not None and b is not None:
                # nv <=> (a & ~v) | (b & v)
                model_clauses.append([-a, v, nv])
                model_clauses.append([-b, -v, nv])
                model_clauses.append([-nv, a, b])
                model_clauses.append([-nv, -v, b])
                model_clauses.append([-nv, v, a])
            elif a is not None:
                model_clauses.append([-nv, a])
                model_clauses.append([-nv, -v])
                model_clauses.append([-a, v, nv])
            else:
                model_clauses.append([-nv, b])
                model_clauses.append([-nv, v])
                model_clauses.append([-b, -v, nv])
        dp = ndp
    lit = dp[target_mod % ell]
    if lit is None:
        # Unsatisfiable!
        f_var = top; top += 1
        model_clauses.append([f_var])
        model_clauses.append([-f_var])
    else:
        model_clauses.append([lit])
    return top


def solve_dme_raw_sat(n, edges, delta, k_max, ell, mode):
    """Exact raw PySAT solver (ZERO guard-lemma or Step 1-4 shortcuts!) for mode in ('ed', 'ea')."""
    if mode == "ed":
        cand_edges = sorted(edges)
    else:
        eset = {tuple(sorted(e)) for e in edges}
        cand_edges = [(u, v) for u in range(n) for v in range(u + 1, n) if (u, v) not in eset]

    base_deg = [0] * n
    for u, v in edges:
        base_deg[u] += 1; base_deg[v] += 1

    top = 1
    ev = {}
    inc = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(cand_edges):
        ev[idx] = top; top += 1
        inc[u].append(ev[idx])
        inc[v].append(ev[idx])

    clauses = []
    # Cardinality <= k_max
    enc = CardEnc.atmost(lits=list(ev.values()), bound=k_max, top_id=top - 1, encoding=EncType.seqcounter)
    clauses.extend(enc.clauses)
    if enc.nv >= top:
        top = enc.nv + 1
    # Degree mod ell constraints on EVERY vertex 0..n-1
    for v in range(n):
        want = ((base_deg[v] - delta[v]) if mode == "ed" else (delta[v] - base_deg[v])) % ell
        if not inc[v]:
            if want != 0:
                return False, None
            continue
        top = encode_mod_ell(clauses, top, inc[v], want, ell)

    with Solver(name="cadical195", bootstrap_with=clauses) as sol:
        if not sol.solve():
            return False, None
        model = set(sol.get_model())
        chosen = {cand_edges[idx] for idx, v_id in ev.items() if v_id in model}
        assert len(chosen) <= k_max
        res_e = (edges - chosen) if mode == "ed" else (edges | chosen)
        rdeg = [0] * n
        for u, v in res_e:
            rdeg[u] += 1; rdeg[v] += 1
        assert all(rdeg[v] % ell == delta[v] for v in range(n))
        return True, (chosen, is_connected(n, res_e))


def make_ed_connected_instance(n0, e0, b0, ell):
    h = n0
    b = dict(b0); b[h] = 0
    nxt = n0 + 1
    edges = set(e0)
    for v in range(n0):
        yv = nxt; nxt += 1
        b[yv] = 0
        edges.add((v, yv))
        edges.add((yv, h))
    deg = [0] * nxt
    for u, v in edges:
        deg[u] += 1; deg[v] += 1
    delta = [(deg[v] - b[v]) % ell for v in range(nxt)]
    assert is_connected(nxt, edges)
    return nxt, edges, delta


def make_ea_instance(n0, e0, b0, ell):
    n = n0 + 1  # q = n0
    e_add = {(u, v) for u in range(n) for v in range(u + 1, n) if (u, v) not in e0}
    deg = [0] * n
    for u, v in e_add:
        deg[u] += 1; deg[v] += 1
    delta = [(deg[v] + (b0[v] if v < n0 else 0)) % ell for v in range(n)]
    assert is_connected(n, e_add)
    return n, e_add, delta


def has_mc_clique(parts, edges_h):
    eset = {tuple(sorted(e)) for e in edges_h}
    k = len(parts)
    def bt(i, chosen):
        if i == k:
            return True
        for u in parts[i]:
            if all(tuple(sorted((u, v))) in eset for v in chosen):
                chosen.append(u)
                if bt(i + 1, chosen):
                    return True
                chosen.pop()
        return False
    return bt(0, [])


def main():
    instances = [
        ("K3_YES", [[0], [1], [2]], [(0, 1), (1, 2), (0, 2)]),
        ("K3_NO_missing", [[0], [1], [2]], [(0, 1), (1, 2)]),
        ("k3_n2_YES_decoy", [[0, 1], [2, 3], [4, 5]], [(0, 2), (2, 4), (0, 4), (1, 3), (3, 4), (0, 5)]),
        ("k3_n2_NO_tri", [[0, 1], [2, 3], [4, 5]], [(0, 2), (2, 5), (1, 5), (1, 3), (3, 4), (0, 4)]),
        ("k4_NO_K4me", [[0], [1], [2], [3]], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)]),
    ]
    for ell in (3, 4, 5):
        for name, parts, eh in instances:
            if name == "k4_NO_K4me" and ell == 5:
                continue
            k = len(parts)
            ans = has_mc_clique(parts, eh)
            n0, e0, b0, kp, S_u, W_e = build_base_g0(ell, k, parts, eh)
            # Test ed (connected guard graph — also verifies G - F is connected!)
            n_ed, e_ed, d_ed = make_ed_connected_instance(n0, e0, b0, ell)
            ok_ed, wit_ed = solve_dme_raw_sat(n_ed, e_ed, d_ed, kp, ell, "ed")
            assert ok_ed == ans, f"ed ell={ell} {name}: {ok_ed} != {ans}"
            if ok_ed:
                assert wit_ed[1], f"ed witness disconnected!"
            # Test ea (complement graph — also verifies G + A is connected!)
            n_ea, e_ea, d_ea = make_ea_instance(n0, e0, b0, ell)
            ok_ea, wit_ea = solve_dme_raw_sat(n_ea, e_ea, d_ea, kp, ell, "ea")
            assert ok_ea == ans, f"ea ell={ell} {name}: {ok_ea} != {ans}"
            if ok_ea:
                assert wit_ea[1], f"ea witness disconnected!"
            print(f"  ell={ell} {name:16s} (|V_ed|={n_ed:3d}, |V_ea|={n_ea:3d}, k'={kp:3d}): {'YES' if ans else 'NO '} [ed+ea+conn] PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
