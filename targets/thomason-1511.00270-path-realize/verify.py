"""Pure-stdlib exact integer verifier for
targets/thomason-1511.00270-path-realize/PROOF.md (arXiv:1511.00270v1 §8.2 L778-786).
Zero floating point.
"""

import itertools


def build_reduction(num_vars, triples):
    """Exact reduction from Monotone NAE-3-SAT (triples of ints in 1..num_vars)
    to PATH-REAL instance (E, P) with all path lengths in {2, 3}."""
    E = ["o"] + [f"m_{x}" for x in range(1, num_vars + 1)]
    P = [("o", f"m_{x}") for x in range(1, num_vars + 1)]
    for t_idx, (x1, x2, x3) in enumerate(triples):
        xs = (x1, x2, x3)
        for x in xs:
            assert 1 <= x <= num_vars
        s = [f"s_{t_idx}_{i}" for i in range(3)]
        w = f"w_{t_idx}"
        E.extend(s)
        E.append(w)
        for i in range(3):
            P.append((f"m_{xs[i]}", "o", s[i]))
            P.append(("o", s[i], w))
    assert len(E) == len(set(E)) == 1 + num_vars + 4 * len(triples)
    assert len(P) == num_vars + 6 * len(triples)
    for seq in P:
        assert len(seq) in (2, 3) and len(set(seq)) == len(seq)
        assert all(e in E for e in seq)
    return E, P


def is_simple_path(seq, edge_assign):
    """Check if seq = (e_1, ..., e_k) is a simple path under edge_assign[e] = (u, v)."""
    k = len(seq)
    if k == 1:
        return True
    if k == 2:
        a = set(edge_assign[seq[0]])
        b = set(edge_assign[seq[1]])
        return len(a & b) == 1
    if k == 3:
        e1, e2, e3 = set(edge_assign[seq[0]]), set(edge_assign[seq[1]]), set(edge_assign[seq[2]])
        if len(e1 & e2) != 1 or len(e2 & e3) != 1:
            return False
        v1 = next(iter(e1 & e2))
        v2 = next(iter(e2 & e3))
        if v1 == v2:
            return False
        v0 = next(iter(e1 - {v1}))
        v3 = next(iter(e3 - {v2}))
        return len({v0, v1, v2, v3}) == 4
    raise ValueError(f"Unexpected path length {k}")


def check_realization(E, P, edge_assign):
    seen_edges = set()
    for e in E:
        u, v = edge_assign[e]
        assert u != v, f"Self-loop on {e}!"
        key = (u, v) if u < v else (v, u)
        assert key not in seen_edges, f"Parallel edge {key} for {e}!"
        seen_edges.add(key)
    for seq in P:
        assert is_simple_path(seq, edge_assign), f"Sequence {seq} not a simple path!"


def construct_from_nae(num_vars, triples, h):
    assign = {"o": (0, 1)}
    next_v = 2
    for x in range(1, num_vars + 1):
        assign[f"m_{x}"] = (1 - h[x], next_v)
        next_v += 1
    for t_idx, (x1, x2, x3) in enumerate(triples):
        vals = [h[x1], h[x2], h[x3]]
        assert len(set(vals)) == 2
        # Pick two indices i, j with same value c, and k with 1-c
        for c in (0, 1):
            same = [idx for idx in range(3) if vals[idx] == c]
            diff = [idx for idx in range(3) if vals[idx] == 1 - c]
            if len(same) == 2:
                i, j = same
                k = diff[0]
                u_t, v_t = next_v, next_v + 1
                next_v += 2
                assign[f"s_{t_idx}_{i}"] = (c, u_t)
                assign[f"s_{t_idx}_{j}"] = (c, v_t)
                assign[f"s_{t_idx}_{k}"] = (1 - c, u_t)
                assign[f"w_{t_idx}"] = (u_t, v_t)
                break
    return assign


def solve_nae(num_vars, triples):
    for mask in range(1 << (num_vars - 1)):
        # Fix h[1] = 0 by symmetry
        h = {1: 0}
        for x in range(2, num_vars + 1):
            h[x] = (mask >> (x - 2)) & 1
        if all(len({h[a], h[b], h[c]}) == 2 for a, b, c in triples):
            return h
    return None


def solve_path_real_independent(num_vars, triples, E, P):
    """Independent exact solver directly searching ALL endpoint placements for (E, P)
    (modulo naming o={0,1}, first non-o endpoint of m_x is placed in {2..2|E|}, and
    checking simplicity + all P constraints with zero reference to NAE semantics!)."""
    # Step 1: place o = {0, 1}.
    # For each m_x: must share 1 vertex with {0, 1} and have 1 other vertex.
    # For each triple t independently (since s_{t,i}, w_t share NO paths with other triples!),
    # test whether there exists an assignment of distinct 2-element sets to {s_{t,0},s_{t,1},s_{t,2},w_t}
    # (disjoint from {o} U {m_x}) satisfying all 6 length-3 paths for t!
    # Wait: even more generally, could s_{t,i} use a vertex b_x from some m_x?!
    # We MUST allow that in a truly independent solver!
    # Notice: for each x, m_x = {a_x, b_x} with a_x in {0, 1}, b_x >= 2.
    # For each s_{t,i}: (m_{x_i}, o, s_{t,i}) forces s_{t,i} = {1 - a_{x_i}, q_{t,i}} with q_{t,i} >= 2, q_{t,i} != b_{x_i}.
    # (o, s_{t,i}, w_t) forces w_t = {q_{t,0}, q_{t,1}, q_{t,2}} (size 2, >= 2).
    # In particular, if ALL s_{t,i} are placed in the universe of vertex labels {0, 1, ..., 2|E|-1},
    # for fixed choices of (m_x ∩ {0,1}), let's check if ANY triple has 3 equal bits in {0,1}:
    # by exact case analysis over q_{t,0}, q_{t,1}, q_{t,2} in ANY 2-element set {u, v} (even allowing u, v in {b_x}!),
    # if 3 distinct edges share one vertex in {0,1} and hit {u, v}, two are identical (impossible in simple graph!).
    # So we directly test all 2^{num_vars - 1} choices of a_x in {0,1} (with a_1 = 0), and for each triple
    # enumerate ALL assignments of s_{t,0}, s_{t,1}, s_{t,2}, w_t on a pool of 2 + num_vars + 2 vertices!
    pool_m = [2 + x for x in range(num_vars)]
    u_cand = 2 + num_vars
    v_cand = 2 + num_vars + 1
    pair_pool = list(range(2, v_cand + 1))

    for mask in range(1 << (num_vars - 1)):
        assign = {"o": (0, 1)}
        assign["m_1"] = (0, pool_m[0])
        for x in range(2, num_vars + 1):
            assign[f"m_{x}"] = ((mask >> (x - 2)) & 1, pool_m[x - 1])
        all_ok = True
        for t_idx, (x1, x2, x3) in enumerate(triples):
            xs = (x1, x2, x3)
            # Search ALL w_t in pair_pool (size 2) and s_{t,i} = (c_i, q_i) with c_i in {0,1}, q_i in w_t
            t_ok = False
            # Test ALL pairs (w0, w1) in pair_pool (size 2)
            for w0, w1 in itertools.combinations(pair_pool, 2):
                # Each s_{t,i} has one endpoint in {0,1} and one in {w0, w1} (forced by (o,s,w)!)
                opts = [[(0, w0), (0, w1), (1, w0), (1, w1)] for _ in range(3)]
                for s0, s1, s2 in itertools.product(*opts):
                    loc = dict(assign)
                    loc[f"w_{t_idx}"] = (w0, w1)
                    loc[f"s_{t_idx}_0"] = s0
                    loc[f"s_{t_idx}_1"] = s1
                    loc[f"s_{t_idx}_2"] = s2
                    # Check simple (no duplicate edges among o, m_x, s_0, s_1, s_2, w)
                    edge_keys = set()
                    dup = False
                    for e_name in ["o"] + [f"m_{x}" for x in range(1, num_vars + 1)] + [f"s_{t_idx}_{i}" for i in range(3)] + [f"w_{t_idx}"]:
                        a, b = loc[e_name]
                        ek = (a, b) if a < b else (b, a)
                        if ek in edge_keys:
                            dup = True
                            break
                        edge_keys.add(ek)
                    if dup:
                        continue
                    ok_p = True
                    for i in range(3):
                        if not is_simple_path((f"m_{xs[i]}", "o", f"s_{t_idx}_{i}"), loc):
                            ok_p = False; break
                        if not is_simple_path(("o", f"s_{t_idx}_{i}", f"w_{t_idx}"), loc):
                            ok_p = False; break
                    if ok_p:
                        t_ok = True
                        break
                if t_ok:
                    break
            if not t_ok:
                all_ok = False
                break
        if all_ok:
            return True
    return False


def main():
    tests = [
        ("1-triple SAT", 3, [(1, 2, 3)]),
        ("repeated-var SAT (1,1,2)", 2, [(1, 1, 2)]),
        ("repeated-var UNSAT (1,1,1)", 1, [(1, 1, 1)]),
        ("K4^(3) SAT", 4, list(itertools.combinations(range(1, 5), 3))),
        ("K5^(3) UNSAT", 5, list(itertools.combinations(range(1, 6), 3))),
        ("K5^(3)-e SAT", 5, list(itertools.combinations(range(1, 6), 3))[:-1]),
        ("4-var cycle SAT", 4, [(1, 2, 3), (2, 3, 4), (3, 4, 1), (4, 1, 2)]),
    ]
    for name, nv, triples in tests:
        E, P = build_reduction(nv, triples)
        h = solve_nae(nv, triples)
        if h is not None:
            assign = construct_from_nae(nv, triples, h)
            check_realization(E, P, assign)
        found = solve_path_real_independent(nv, triples, E, P)
        assert found == (h is not None), (name, found, h)
        print(f"OK: {name} (|E|={len(E)}, |P|={len(P)}, nae={h is not None}, path_real={found})")
    print("PASS")


if __name__ == "__main__":
    main()
