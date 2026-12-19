"""Independent exact-arithmetic verifier for targets/bollig-1802.04544-kobdd-vs-u1obdd.

Written solely from arXiv:1802.04544v1 (ms.tex) and PROOF.md,
without reading the author's verify.py or notes/.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/bollig-1802.04544-kobdd-vs-u1obdd/notes/check_c_chk_2.py
"""

import ast
from collections import deque
from fractions import Fraction
import itertools
import random
import sys


def int_bits(val, width):
    return [(val >> s) & 1 for s in range(width)]


def bits_to_int(bits):
    out = 0
    for s, b in enumerate(bits):
        if b:
            out |= 1 << s
    return out


def ceil_log2(x):
    assert x >= 1
    return (x - 1).bit_length()


def eval_pj(t, m, fA, fB):
    v = 0
    for p in range(t):
        v = fA[v] if (p % 2 == 0) else fB[v]
    return v & 1


def eval_g_star(b, t, q, z_vals, y_vals, d_vals):
    m = 1 << b
    N = 2 * m * b
    w = [0] * N
    seen = [False] * N
    for i in range(N):
        a = z_vals[i]
        if a < N and not seen[a]:
            seen[a] = True
            w[a] = y_vals[i]
    fA = [bits_to_int(w[u * b:(u + 1) * b]) for u in range(m)]
    fB = [bits_to_int(w[m * b + u * b:m * b + (u + 1) * b]) for u in range(m)]
    pj = eval_pj(t, m, fA, fB)
    xor_d = 0
    for d in d_vals:
        xor_d ^= d
    return pj ^ xor_d


def build_u1_obdd(b, t, q, negate=False):
    """Build the simple v1^1-OBDD from PROOF.md Lemma 2.

    Variables indexed in natural order pi_n:
      for i in 0..N-1: z_{i,0..l-1}, y_i  (stride l+1)
      then d_0..d_{q-1}
    Nodes: list of dicts:
      {"kind": "sink", "val": 0 or 1}
      {"kind": "or", "children": [nid, ...]}
      {"kind": "dec", "var": v_idx, "c0": nid, "c1": nid}
    """
    m = 1 << b
    N = 2 * m * b
    l = ceil_log2(N)
    total_vars = N * (l + 1) + q

    nodes = []

    def add_node(obj):
        nid = len(nodes)
        nodes.append(obj)
        return nid

    sink0 = add_node({"kind": "sink", "val": 0})
    sink1 = add_node({"kind": "sink", "val": 1})

    # Shared parity chain on d_0..d_{q-1}
    d_start = N * (l + 1)
    p_nodes = {}
    nxt0, nxt1 = sink1, sink0
    for j in range(q - 1, -1, -1):
        n0 = add_node({"kind": "dec", "var": d_start + j, "c0": nxt0, "c1": nxt1})
        n1 = add_node({"kind": "dec", "var": d_start + j, "c0": nxt1, "c1": nxt0})
        p_nodes[(j, 0)] = n0
        p_nodes[(j, 1)] = n1
        nxt0, nxt1 = n0, n1

    # Enumerate valid traces (u, i_map)
    def gen_consistent_u(p, u_list, req):
        if p == t:
            yield tuple(u_list), dict(req)
            return
        u_cur = u_list[-1]
        base_addr = (u_cur * b) if (p % 2 == 0) else (m * b + u_cur * b)
        # Check which bits already prescribed
        fixed_pos = []
        free_pos = []
        for s in range(b):
            a = base_addr + s
            if a in req:
                fixed_pos.append((s, req[a]))
            else:
                free_pos.append(s)
        for bits in itertools.product((0, 1), repeat=len(free_pos)):
            nreq = dict(req)
            u_nxt = 0
            for s, bv in fixed_pos:
                if bv:
                    u_nxt |= 1 << s
            for s, bv in zip(free_pos, bits):
                nreq[base_addr + s] = bv
                if bv:
                    u_nxt |= 1 << s
            yield from gen_consistent_u(p + 1, u_list + [u_nxt], nreq)

    # Reduced depth-l tree rejecting F_set and accepting everything else
    def build_avoid_tree(block_i, F_set, target_nid):
        base_var = block_i * (l + 1)

        def rec(bit_idx, prefix_val):
            # Range of values matching prefix on bits 0..bit_idx-1? Use LSB-first order z_{i,0..l-1}:
            # Actually bits bit_idx..l-1 are free!
            if bit_idx == l:
                return sink0 if (prefix_val in F_set) else target_nid
            c0 = rec(bit_idx + 1, prefix_val)
            c1 = rec(bit_idx + 1, prefix_val | (1 << bit_idx))
            if c0 == c1:
                return c0
            return add_node({"kind": "dec", "var": base_var + bit_idx, "c0": c0, "c1": c1})

        return rec(0, 0)

    root_children = []
    n_traces = 0
    for u_seq, req in gen_consistent_u(0, [0], {}):
        addrs = sorted(req.keys())
        # Assign distinct i_a in {0..N-1} U {None}, with None allowed iff req[a] == 0
        opts_per_a = []
        for a in addrs:
            opts = list(range(N))
            if req[a] == 0:
                opts.append(None)
            opts_per_a.append(opts)

        def gen_i(idx, used, cur):
            if idx == len(addrs):
                yield cur
                return
            a = addrs[idx]
            for choice in opts_per_a[idx]:
                if choice is not None and choice in used:
                    continue
                if choice is not None:
                    used.add(choice)
                cur[a] = choice
                yield from gen_i(idx + 1, used, cur)
                if choice is not None:
                    used.remove(choice)

        for i_map in gen_i(0, set(), {}):
            n_traces += 1
            inv = {pos: a for a, pos in i_map.items() if pos is not None}
            lsb_ut = u_seq[t] & 1
            exit_nid = p_nodes[(0, lsb_ut if negate else (1 - lsb_ut))]
            cur_s = exit_nid
            for i in range(N - 1, -1, -1):
                if i in inv:
                    a = inv[i]
                    beta = req[a]
                    base_var = i * (l + 1)
                    # Test y_i == beta
                    ynode = add_node({
                        "kind": "dec",
                        "var": base_var + l,
                        "c0": cur_s if beta == 0 else sink0,
                        "c1": cur_s if beta == 1 else sink0,
                    })
                    nxt = ynode
                    abits = int_bits(a, l)
                    for s in range(l - 1, -1, -1):
                        nxt = add_node({
                            "kind": "dec",
                            "var": base_var + s,
                            "c0": nxt if abits[s] == 0 else sink0,
                            "c1": nxt if abits[s] == 1 else sink0,
                        })
                    cur_s = nxt
                else:
                    F_i = {a for a in addrs if i_map[a] is None or i < i_map[a]}
                    if F_i:
                        cur_s = build_avoid_tree(i, F_i, cur_s)
            root_children.append(cur_s)

    root = add_node({"kind": "or", "children": root_children})
    return root, nodes, sink0, sink1, n_traces, total_vars


def count_accepting_paths(root, nodes, x_bits):
    nd_r = nodes[root]
    if nd_r["kind"] != "or":
        cur = root
        while nodes[cur]["kind"] == "dec":
            d = nodes[cur]
            cur = d["c1"] if x_bits[d["var"]] else d["c0"]
        return nodes[cur]["val"]
    total = 0
    for ch in nd_r["children"]:
        cur = ch
        while True:
            d = nodes[cur]
            if d["kind"] == "sink":
                total += d["val"]
                break
            cur = d["c1"] if x_bits[d["var"]] else d["c0"]
    return total


def verify_simple_and_ordered(root, nodes, sink0, sink1):
    # Reachability to sink0 and sink1 from every node (reverse BFS)
    rev = [[] for _ in nodes]
    or_nodes = []
    for nid, nd in enumerate(nodes):
        k = nd["kind"]
        if k == "or":
            or_nodes.append(nid)
            for ch in nd["children"]:
                rev[ch].append(nid)
        elif k == "dec":
            rev[nd["c0"]].append(nid)
            rev[nd["c1"]].append(nid)
            # Strict variable ordering along every edge
            for ch in (nd["c0"], nd["c1"]):
                if nodes[ch]["kind"] == "dec":
                    assert nd["var"] < nodes[ch]["var"]
                assert nodes[ch]["kind"] != "or"

    assert or_nodes == [root]
    rn = nodes[root]
    assert len(rn["children"]) >= 2
    assert len(set(rn["children"])) == len(rn["children"])
    for ch in rn["children"]:
        assert nodes[ch]["kind"] == "dec"

    def rev_bfs(start):
        seen = {start}
        q = deque([start])
        while q:
            u = q.popleft()
            for p in rev[u]:
                if p not in seen:
                    seen.add(p)
                    q.append(p)
        return seen

    r0 = rev_bfs(sink0)
    r1 = rev_bfs(sink1)
    for nid, nd in enumerate(nodes):
        if nd["kind"] != "sink":
            assert nid in r0 and nid in r1


def test_obdd_and_essentiality(rng):
    # 1. Exhaustive over all 2^13 = 8,192 inputs for (b=1, t=1, q=1) and (b=1, t=3, q=1), both G and Gbar
    exh_inputs = 0
    for b, t, q in [(1, 1, 1), (1, 3, 1)]:
        m = 1 << b
        N = 2 * m * b
        l = ceil_log2(N)
        for neg in (False, True):
            root, nodes, s0, s1, n_tr, tv = build_u1_obdd(b, t, q, negate=neg)
            verify_simple_and_ordered(root, nodes, s0, s1)
            for bits in itertools.product((0, 1), repeat=tv):
                z_vals = [bits_to_int(bits[i * (l + 1):i * (l + 1) + l]) for i in range(N)]
                y_vals = [bits[i * (l + 1) + l] for i in range(N)]
                d_vals = list(bits[N * (l + 1):])
                exp = eval_g_star(b, t, q, z_vals, y_vals, d_vals)
                if neg:
                    exp = 1 - exp
                cnt = count_accepting_paths(root, nodes, bits)
                assert cnt == exp, f"b={b},t={t},q={q},neg={neg}: cnt={cnt} != exp={exp}"
                exh_inputs += 1

    # 2. Sampled 500 inputs (incl. forced collisions/missing addrs) on (b=2, t=1, q=1)
    b, t, q = 2, 1, 1
    m = 1 << b
    N = 2 * m * b
    l = ceil_log2(N)
    root, nodes, s0, s1, n_tr, tv = build_u1_obdd(b, t, q, negate=False)
    verify_simple_and_ordered(root, nodes, s0, s1)
    assert n_tr == 1025
    samp_ok = 0
    for idx in range(500):
        if idx % 3 == 0:
            # Force collisions on address 0
            z_vals = [0 if rng.randrange(2) == 0 else rng.randrange(1 << l) for _ in range(N)]
        elif idx % 3 == 1:
            # Force missing address 0
            z_vals = [rng.randint(1, (1 << l) - 1) for _ in range(N)]
        else:
            z_vals = [rng.randrange(1 << l) for _ in range(N)]
        y_vals = [rng.randrange(2) for _ in range(N)]
        d_vals = [rng.randrange(2) for _ in range(q)]
        bits = []
        for i in range(N):
            bits.extend(int_bits(z_vals[i], l))
            bits.append(y_vals[i])
        bits.extend(d_vals)
        exp = eval_g_star(b, t, q, z_vals, y_vals, d_vals)
        assert count_accepting_paths(root, nodes, bits) == exp
        samp_ok += 1

    # 3. Essentiality witnesses from PROOF.md L78 for (b,t,q) in {(1,1,1),(1,3,2),(2,1,1),(2,3,2),(3,1,1),(3,5,1)}
    ess_ok = 0
    for b, t, q in [(1, 1, 1), (1, 3, 2), (2, 1, 1), (2, 3, 2), (3, 1, 1), (3, 5, 1)]:
        m = 1 << b
        N = 2 * m * b
        l = ceil_log2(N)
        for i in range(N):
            z_base = [(j - i) % N for j in range(N)]
            assert z_base[i] == 0
            y_base = [1 if j == i else 0 for j in range(N)]
            d_base = [0] * q
            assert eval_g_star(b, t, q, z_base, y_base, d_base) == 1
            # Flip y_i
            y_fl = y_base.copy()
            y_fl[i] = 0
            assert eval_g_star(b, t, q, z_base, y_fl, d_base) == 0
            # Flip each z_{i, s}
            for s in range(l):
                z_fl = z_base.copy()
                z_fl[i] ^= 1 << s
                assert eval_g_star(b, t, q, z_fl, y_base, d_base) == 0
            ess_ok += 1
        # Flip each d_j
        z_0 = [0] * N
        y_0 = [0] * N
        for j in range(q):
            d_fl = [0] * q
            d_fl[j] = 1
            assert eval_g_star(b, t, q, z_0, y_0, d_fl) != eval_g_star(b, t, q, z_0, y_0, [0] * q)
            ess_ok += 1

    # 4. Small-n parity v1^1-OBDDs for n = 2..6
    for n in range(2, 7):
        nodes = [{"kind": "sink", "val": 0}, {"kind": "sink", "val": 1}]
        n0, n1 = 0, 1
        nxt0, nxt1 = 1, 0
        for j in range(n - 1, 0, -1):
            a = len(nodes)
            nodes.append({"kind": "dec", "var": j, "c0": nxt0, "c1": nxt1})
            b_nd = len(nodes)
            nodes.append({"kind": "dec", "var": j, "c0": nxt1, "c1": nxt0})
            nxt0, nxt1 = a, b_nd
        c0 = len(nodes)
        nodes.append({"kind": "dec", "var": 0, "c0": nxt1, "c1": 0})
        c1 = len(nodes)
        nodes.append({"kind": "dec", "var": 0, "c0": 0, "c1": nxt0})
        rt = len(nodes)
        nodes.append({"kind": "or", "children": [c0, c1]})
        assert len(nodes) == 2 * n + 3 <= 3 * n + 3
        verify_simple_and_ordered(rt, nodes, 0, 1)
        for bits in itertools.product((0, 1), repeat=n):
            par = 0
            for bv in bits:
                par ^= bv
            assert count_accepting_paths(rt, nodes, bits) == par

    return exh_inputs, samp_ok, ess_ok


def test_lemma3_restriction_and_simulation(rng):
    # Address-hardwiring restriction across 30 random orderings on (b=1, t=3, q=2)
    b, t, q = 1, 3, 2
    m = 1 << b
    N = 2 * m * b
    l = ceil_log2(N)
    total_vars = N * (l + 1) + q
    rest_ok = 0
    for _ in range(30):
        perm = list(range(total_vars))
        rng.shuffle(perm)
        pos = {v: idx for idx, v in enumerate(perm)}
        y_vars = [i * (l + 1) + l for i in range(N)]
        js = sorted(range(N), key=lambda i: pos[y_vars[i]])
        z_vals = [0] * N
        for a, ja in enumerate(js):
            z_vals[ja] = a
        # Check Y_A strictly precedes Y_B in perm
        assert max(pos[y_vars[js[a]]] for a in range(m * b)) < min(pos[y_vars[js[a]]] for a in range(m * b, N))
        for ab_bits in itertools.product((0, 1), repeat=N):
            y_vals = [0] * N
            for a, ja in enumerate(js):
                y_vals[ja] = ab_bits[a]
            fA = [bits_to_int(ab_bits[u * b:(u + 1) * b]) for u in range(m)]
            fB = [bits_to_int(ab_bits[m * b + u * b:m * b + (u + 1) * b]) for u in range(m)]
            assert eval_g_star(b, t, q, z_vals, y_vals, [0] * q) == eval_pj(t, m, fA, fB)
        rest_ok += 1

    # Random layered k-OBDD simulation by (2k-1)-round protocol (k=1..3, 6 vars: 3 for A, 3 for B)
    sim_ok = 0
    for k in (1, 2, 3):
        for _ in range(10):
            # Build random k-OBDD with 2-4 nodes per layer, sinks 0 and 1
            nodes = [{"layer": k + 1, "val": 0}, {"layer": k + 1, "val": 1}]
            layers = [[] for _ in range(k)]
            for lay in range(k - 1, -1, -1):
                # 6 vars in order 0,1,2 (A) then 3,4,5 (B)
                for v in range(5, -1, -1):
                    # 1 or 2 nodes at (lay, v)
                    nxt_opts = [0, 1] + [nid for l2 in range(lay + 1, k) for nid in layers[l2]]
                    same_later = [nid for nid in layers[lay] if nodes[nid]["var"] > v]
                    all_opts = nxt_opts + same_later
                    nid = len(nodes)
                    nodes.append({
                        "layer": lay + 1,
                        "var": v,
                        "c0": rng.choice(all_opts),
                        "c1": rng.choice(all_opts),
                    })
                    layers[lay].append(nid)
            src = rng.choice(layers[0] + [0, 1])
            for bits in itertools.product((0, 1), repeat=6):
                # Direct evaluation
                u = src
                while nodes[u]["layer"] <= k:
                    u = nodes[u]["c1"] if bits[nodes[u]["var"]] else nodes[u]["c0"]
                direct = nodes[u]["val"]
                # (2k-1)-round Alice/Bob simulation
                u = src
                for p in range(1, k + 1):
                    while nodes[u]["layer"] == p and nodes[u]["var"] < 3:
                        u = nodes[u]["c1"] if bits[nodes[u]["var"]] else nodes[u]["c0"]
                    # Alice sends u
                    while nodes[u]["layer"] == p and nodes[u]["var"] >= 3:
                        u = nodes[u]["c1"] if bits[nodes[u]["var"]] else nodes[u]["c0"]
                    # Bob sends u (or outputs if p==k)
                assert nodes[u]["layer"] == k + 1
                assert nodes[u]["val"] == direct
            sim_ok += 1
    return rest_ok, sim_ok


def test_lemma4_exact_identities(rng):
    # Good-tuple probability counts vs exact formulas for m=2,3 and s=1,2 (odd and even j)
    good_checks = 0
    for m in (2, 3, 4):
        for s in (1, 2):
            if s >= m:
                continue
            # Odd j = 2s + 1: u = (u_1..u_{2s}), u_0 = 0
            odd_good = 0
            for u in itertools.product(range(m), repeat=2 * s):
                evens = (0,) + tuple(u[2 * i - 1] for i in range(1, s))  # u_0, u_2, ..., u_{2s-2}
                odds = tuple(u[2 * i] for i in range(s))  # u_1, u_3, ..., u_{2s-1}
                if len(set(evens)) == s and len(set(odds)) == s:
                    odd_good += 1
            p_not_good_odd = Fraction(m ** (2 * s) - odd_good, m ** (2 * s))
            assert p_not_good_odd <= Fraction(s * (s - 1), m)
            exp_odd = 1
            for a in range(s):
                exp_odd *= (m - a) * (m - a)
            assert odd_good == exp_odd
            # Even j = 2s: u = (u_1..u_{2s-1}), u_0 = 0
            even_good = 0
            for u in itertools.product(range(m), repeat=2 * s - 1):
                evens = (0,) + tuple(u[2 * i - 1] for i in range(1, s))
                odds = tuple(u[2 * i] for i in range(s - 1))
                if len(set(evens)) == s and len(set(odds)) == s - 1:
                    even_good += 1
            p_not_good_even = Fraction(m ** (2 * s - 1) - even_good, m ** (2 * s - 1))
            assert p_not_good_even <= Fraction((s - 1) * (s - 1), m)
            assert (s - 1) * (s - 1) + s <= s * s
            good_checks += 1

    # Exact rectangle decoupling check on 15 random 3-round protocols on m=2, t=5
    dec_checks = 0
    m, t = 2, 5
    all_maps = list(itertools.product(range(m), repeat=m))
    for _ in range(15):
        # Alice: M1(A), M3(A, M1, M2); Bob: M2(B, M1)
        m1_tab = {A: rng.randrange(2) for A in all_maps}
        m2_tab = {(B, m1): rng.randrange(2) for B in all_maps for m1 in (0, 1)}
        m3_tab = {(A, m1, m2): rng.randrange(2) for A in all_maps for m1 in (0, 1) for m2 in (0, 1)}
        # Build all (A, B, M1, M2, M3, V1, V2, V3, V4, V5)
        rows = []
        for A in all_maps:
            for B in all_maps:
                m1 = m1_tab[A]
                m2 = m2_tab[(B, m1)]
                m3 = m3_tab[(A, m1, m2)]
                v1 = A[0]
                v2 = B[v1]
                v3 = A[v2]
                v4 = B[v3]
                rows.append((A, B, m1, m2, m3, v1, v2, v3, v4))
        # Check decoupling at j = 3 (odd, s=1): V4 = B(V3) independent of (A, M3) given (M1, M2, V1, V2, V3)
        by_full = {}
        by_red = {}
        for A, B, m1, m2, m3, v1, v2, v3, v4 in rows:
            kf = (A, m1, m2, m3, v1, v2, v3)
            kr = (m1, m2, v1, v2, v3)
            by_full.setdefault(kf, []).append(v4)
            by_red.setdefault(kr, []).append(v4)
        for kf, vs_f in by_full.items():
            kr = (kf[1], kf[2], kf[4], kf[5], kf[6])
            vs_r = by_red[kr]
            for val in range(m):
                assert Fraction(vs_f.count(val), len(vs_f)) == Fraction(vs_r.count(val), len(vs_r))
        dec_checks += 1
    return good_checks, dec_checks


def test_lemma1_and_sec6_inequalities():
    assert 9 ** 3 < 2 * (8 ** 3)
    assert 17 ** 3 < 2 * (16 ** 3)
    assert 65 ** 10 < 2 * (64 ** 10)
    assert (1 << 32) > 64 ** 5
    for b in range(8, 250):
        t = 2 * (b // 16) + 1
        N = (1 << (b + 1)) * b
        l = ceil_log2(N)
        assert (t % 2) == 1 and 1 <= t <= b // 4
        assert N + 1 <= (1 << (2 * b))
        assert 12 <= l <= 2 * b
        assert l + 1 <= (1 << l) <= (1 << (2 * b))
        assert t * b < N
        assert N * (l + 1) <= (1 << (3 * b)) < (1 << (b * b * b))
        assert 3 * t * b * b + 4 * b <= b * b * b
        if b >= 16:
            assert 4 * t * t * t <= (1 << b)
    for k in range(1, 51):
        assert (1 << (8 * k)) > 128 * k
        assert (1 << k) >= k
    return 242


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    rng = random.Random(180204544)

    exh, samp, ess = test_obdd_and_essentiality(rng)
    print(f"[OK] obdd_and_essentiality: exh={exh}, samp(2,1,1)={samp}, ess={ess}, parity(n=2..6)")

    rest, sim = test_lemma3_restriction_and_simulation(rng)
    print(f"[OK] lemma3_restriction_and_simulation: orderings={rest}, k_obdds={sim}")

    good, dec = test_lemma4_exact_identities(rng)
    print(f"[OK] lemma4_exact_identities: good_tables={good}, decouple_protocols={dec}")

    ni = test_lemma1_and_sec6_inequalities()
    print(f"[OK] lemma1_and_sec6_inequalities (b=8..249, k,c=1..50): {ni} b-values")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
